# Run Set 30-11-2026: Defect Sheet (Credit Union 24-FID PINless, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/credit_union_24_fid_pinless_debit/test_cases/test_cases.jsonl>) (279 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/credit_union_24_fid_pinless_debit/test_data>) (383 files)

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

**Main:** `atl105-full-generated-b814389a25`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `credit_union_24_fid_pinless_debit:main:20261130-222223-9eeb0a` (status `finalized`)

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

**Main:** [Credit_Union_24-FID_PINless_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/credit_union_24_fid_pinless_debit/Credit_Union_24-FID_PINless_Defect_Demo_Sheet.md>) · easy-read: [Credit_Union_24-FID_PINless_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/credit_union_24_fid_pinless_debit/Credit_Union_24-FID_PINless_Defect_Sheet_Easy_Read.md>)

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

Generated from the finalized batch(es) `credit_union_24_fid_pinless_debit@20261130-222223-9eeb0a`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**64 TCs** (Main)<br>TC-042794 → TD-TC-042794.step1.purchase.json, TD-TC-042794.step2.timeout-reversal.json<br>TC-042795 → TD-TC-042795.step1.purchase.json, TD-TC-042795.step2.timeout-reversal.json<br>TC-042799 → TD-TC-042799.step1.purchase.json, TD-TC-042799.step2.timeout-reversal.json<br>TC-042800 → TD-TC-042800.step1.purchase.json, TD-TC-042800.step2.timeout-reversal.json, TD-TC-042800.step3.timeout-reversal.json<br>TC-042801 → TD-TC-042801.step1.purchase.json, TD-TC-042801.step2.timeout-reversal.json<br>TC-042802 → TD-TC-042802.step1.purchase.json, TD-TC-042802.step2.timeout-reversal.json<br>TC-042803 → TD-TC-042803.step1.purchase.json, TD-TC-042803.step2.timeout-reversal.json<br>TC-042804 → TD-TC-042804.step1.purchase.json, TD-TC-042804.step2.timeout-reversal.json, TD-TC-042804.step3.timeout-reversal.json, TD-TC-042804.step4.timeout-reversal.json<br>TC-042826 → TD-TC-042826.step1.purchase.json, TD-TC-042826.step2.timeout-reversal.json<br>TC-042827 → TD-TC-042827.step1.purchase.json, TD-TC-042827.step2.timeout-reversal.json<br>TC-042832 → TD-TC-042832.step1.purchase.json, TD-TC-042832.step2.timeout-reversal.json<br>TC-042833 → TD-TC-042833.step1.purchase.json, TD-TC-042833.step2.timeout-reversal.json, TD-TC-042833.step3.timeout-reversal.json<br>TC-042834 → TD-TC-042834.step1.purchase.json, TD-TC-042834.step2.timeout-reversal.json<br>TC-042835 → TD-TC-042835.step1.purchase.json, TD-TC-042835.step2.timeout-reversal.json<br>TC-042836 → TD-TC-042836.step1.purchase.json, TD-TC-042836.step2.timeout-reversal.json<br>TC-042837 → TD-TC-042837.step1.purchase.json, TD-TC-042837.step2.timeout-reversal.json, TD-TC-042837.step3.timeout-reversal.json, TD-TC-042837.step4.timeout-reversal.json<br>TC-042856 → TD-TC-042856.step1.purchase.json, TD-TC-042856.step2.timeout-reversal.json<br>TC-042857 → TD-TC-042857.step1.purchase.json, TD-TC-042857.step2.timeout-reversal.json<br>TC-042861 → TD-TC-042861.step1.purchase.json, TD-TC-042861.step2.timeout-reversal.json<br>TC-042862 → TD-TC-042862.step1.purchase.json, TD-TC-042862.step2.timeout-reversal.json, TD-TC-042862.step3.timeout-reversal.json<br>TC-042863 → TD-TC-042863.step1.purchase.json, TD-TC-042863.step2.timeout-reversal.json<br>TC-042864 → TD-TC-042864.step1.purchase.json, TD-TC-042864.step2.timeout-reversal.json<br>TC-042865 → TD-TC-042865.step1.purchase.json, TD-TC-042865.step2.timeout-reversal.json<br>TC-042866 → TD-TC-042866.step1.purchase.json, TD-TC-042866.step2.timeout-reversal.json, TD-TC-042866.step3.timeout-reversal.json, TD-TC-042866.step4.timeout-reversal.json<br>TC-042893 → TD-TC-042893.step1.purchase.json, TD-TC-042893.step2.timeout-reversal.json<br>TC-042894 → TD-TC-042894.step1.purchase.json, TD-TC-042894.step2.timeout-reversal.json<br>TC-042898 → TD-TC-042898.step1.purchase.json, TD-TC-042898.step2.timeout-reversal.json<br>TC-042899 → TD-TC-042899.step1.purchase.json, TD-TC-042899.step2.timeout-reversal.json, TD-TC-042899.step3.timeout-reversal.json<br>TC-042900 → TD-TC-042900.step1.purchase.json, TD-TC-042900.step2.timeout-reversal.json<br>TC-042901 → TD-TC-042901.step1.purchase.json, TD-TC-042901.step2.timeout-reversal.json<br>TC-042902 → TD-TC-042902.step1.purchase.json, TD-TC-042902.step2.timeout-reversal.json<br>TC-042903 → TD-TC-042903.step1.purchase.json, TD-TC-042903.step2.timeout-reversal.json, TD-TC-042903.step3.timeout-reversal.json, TD-TC-042903.step4.timeout-reversal.json<br>TC-042921 → TD-TC-042921.step1.purchase.json, TD-TC-042921.step2.timeout-reversal.json<br>TC-042922 → TD-TC-042922.step1.purchase.json, TD-TC-042922.step2.timeout-reversal.json<br>TC-042926 → TD-TC-042926.step1.purchase.json, TD-TC-042926.step2.timeout-reversal.json<br>TC-042927 → TD-TC-042927.step1.purchase.json, TD-TC-042927.step2.timeout-reversal.json, TD-TC-042927.step3.timeout-reversal.json<br>TC-042928 → TD-TC-042928.step1.purchase.json, TD-TC-042928.step2.timeout-reversal.json<br>TC-042929 → TD-TC-042929.step1.purchase.json, TD-TC-042929.step2.timeout-reversal.json<br>TC-042930 → TD-TC-042930.step1.purchase.json, TD-TC-042930.step2.timeout-reversal.json<br>TC-042931 → TD-TC-042931.step1.purchase.json, TD-TC-042931.step2.timeout-reversal.json, TD-TC-042931.step3.timeout-reversal.json, TD-TC-042931.step4.timeout-reversal.json<br>TC-042949 → TD-TC-042949.step1.purchase.json, TD-TC-042949.step2.timeout-reversal.json<br>TC-042950 → TD-TC-042950.step1.purchase.json, TD-TC-042950.step2.timeout-reversal.json<br>TC-042954 → TD-TC-042954.step1.purchase.json, TD-TC-042954.step2.timeout-reversal.json<br>TC-042955 → TD-TC-042955.step1.purchase.json, TD-TC-042955.step2.timeout-reversal.json, TD-TC-042955.step3.timeout-reversal.json<br>TC-042956 → TD-TC-042956.step1.purchase.json, TD-TC-042956.step2.timeout-reversal.json<br>TC-042957 → TD-TC-042957.step1.purchase.json, TD-TC-042957.step2.timeout-reversal.json<br>TC-042958 → TD-TC-042958.step1.purchase.json, TD-TC-042958.step2.timeout-reversal.json<br>TC-042959 → TD-TC-042959.step1.purchase.json, TD-TC-042959.step2.timeout-reversal.json, TD-TC-042959.step3.timeout-reversal.json, TD-TC-042959.step4.timeout-reversal.json<br>TC-042977 → TD-TC-042977.step1.purchase.json, TD-TC-042977.step2.timeout-reversal.json<br>TC-042978 → TD-TC-042978.step1.purchase.json, TD-TC-042978.step2.timeout-reversal.json<br>TC-042981 → TD-TC-042981.step1.purchase.json, TD-TC-042981.step2.timeout-reversal.json<br>TC-042982 → TD-TC-042982.step1.purchase.json, TD-TC-042982.step2.timeout-reversal.json, TD-TC-042982.step3.timeout-reversal.json<br>TC-042983 → TD-TC-042983.step1.purchase.json, TD-TC-042983.step2.timeout-reversal.json<br>TC-042984 → TD-TC-042984.step1.purchase.json, TD-TC-042984.step2.timeout-reversal.json<br>TC-042985 → TD-TC-042985.step1.purchase.json, TD-TC-042985.step2.timeout-reversal.json<br>TC-042986 → TD-TC-042986.step1.purchase.json, TD-TC-042986.step2.timeout-reversal.json, TD-TC-042986.step3.timeout-reversal.json, TD-TC-042986.step4.timeout-reversal.json<br>TC-043005 → TD-TC-043005.step1.purchase.json, TD-TC-043005.step2.timeout-reversal.json<br>TC-043006 → TD-TC-043006.step1.purchase.json, TD-TC-043006.step2.timeout-reversal.json<br>TC-043010 → TD-TC-043010.step1.purchase.json, TD-TC-043010.step2.timeout-reversal.json<br>TC-043011 → TD-TC-043011.step1.purchase.json, TD-TC-043011.step2.timeout-reversal.json, TD-TC-043011.step3.timeout-reversal.json<br>TC-043012 → TD-TC-043012.step1.purchase.json, TD-TC-043012.step2.timeout-reversal.json<br>TC-043013 → TD-TC-043013.step1.purchase.json, TD-TC-043013.step2.timeout-reversal.json<br>TC-043014 → TD-TC-043014.step1.purchase.json, TD-TC-043014.step2.timeout-reversal.json<br>TC-043015 → TD-TC-043015.step1.purchase.json, TD-TC-043015.step2.timeout-reversal.json, TD-TC-043015.step3.timeout-reversal.json, TD-TC-043015.step4.timeout-reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '0629' (June 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2906'; the file repeats '0629', which read as YYMM is month '29' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** Expiry as YYMM (2906)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/credit_union_24_fid_pinless_debit/Credit_Union_24-FID_PINless_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042794** (BR76_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-042794.step1.purchase.json`, `TD-TC-042794.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-042794.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5532738221904205`**<br>• **Card Discretionary Block Data** = **`0629`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`427941`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-042794.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5532738221904205`**<br>• **Card Discretionary Block Data** = **`0629`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '0629' (June 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2906'; the file repeats '0629', which read as YYMM is month '29' - not a valid month. ❌<br>• **Actual** = `0629` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `2906` - the expiry as YYMM (the original's MMYY `0629` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** Expiry as YYMM (2906)<br><br>**Check by hand:** step 2, [TD-TC-042794.step2.timeout-reversal.json line 15](<../../../../30_11_11_full_run/credit_union_24_fid_pinless_debit/test_data/TD-TC-042794.step2.timeout-reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**20 TCs** (Main)<br>TC-042812 → TD-TC-042812.json<br>TC-042843 → TD-TC-042843.json<br>TC-042871 → TD-TC-042871.json<br>TC-042876 → TD-TC-042876.json<br>TC-042878 → TD-TC-042878.json<br>TC-042880 → TD-TC-042880.json<br>TC-042908 → TD-TC-042908.json<br>TC-042936 → TD-TC-042936.json<br>TC-042964 → TD-TC-042964.json<br>TC-042991 → TD-TC-042991.json<br>TC-043020 → TD-TC-043020.json<br>TC-043025 → TD-TC-043025.json<br>TC-043029 → TD-TC-043029.json<br>TC-043032 → TD-TC-043032.json<br>TC-043035 → TD-TC-043035.json<br>TC-043038 → TD-TC-043038.json<br>TC-043041 → TD-TC-043041.json<br>TC-043044 → TD-TC-043044.json<br>TC-043047 → TD-TC-043047.json<br>TC-043087 → TD-TC-043087.json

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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/credit_union_24_fid_pinless_debit/Credit_Union_24-FID_PINless_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042812** (BR76_TS1_TC33)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** Response / oracle check: Purchase/Capture → declined (issuer decline)<br>**File:** `TD-TC-042812.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ❌<br>• **Account Number** = **`5154020146687190`**<br>• **Card Discretionary Block Data** = **`290920190384041`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`428121`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** '0001' has Card Type '001', not 020 (Credit). ❌<br>• **Actual** = `0001` ❌<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A Card Type that fits a PINless POS Debit card (debit 011 or credit-presented 020 - to confirm)<br><br>**Check by hand:** step 1, [TD-TC-042812.json line 10](<../../../../30_11_11_full_run/credit_union_24_fid_pinless_debit/test_data/TD-TC-042812.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**173 TCs** (Main)<br>TC-042782 → TD-TC-042782.json<br>TC-042783 → TD-TC-042783.json<br>TC-042784 → TD-TC-042784.json<br>TC-042785 → TD-TC-042785.json<br>TC-042786 → TD-TC-042786.json<br>TC-042787 → TD-TC-042787.json<br>TC-042788 → TD-TC-042788.json<br>TC-042789 → TD-TC-042789.json<br>TC-042790 → TD-TC-042790.json<br>TC-042791 → TD-TC-042791.json<br>TC-042792 → TD-TC-042792.json<br>TC-042793 → TD-TC-042793.json<br>TC-042796 → TD-TC-042796.json<br>TC-042797 → TD-TC-042797.json<br>TC-042798 → TD-TC-042798.json<br>TC-042806 → TD-TC-042806.json<br>TC-042807 → TD-TC-042807.json<br>TC-042808 → TD-TC-042808.json<br>TC-042809 → TD-TC-042809.json<br>TC-042810 → TD-TC-042810.json<br>TC-042811 → TD-TC-042811.json<br>TC-042813 → TD-TC-042813.json<br>TC-042814 → TD-TC-042814.json<br>TC-042815 → TD-TC-042815.json<br>TC-042816 → TD-TC-042816.json<br>TC-042817 → TD-TC-042817.json<br>TC-042818 → TD-TC-042818.json<br>TC-042819 → TD-TC-042819.json<br>TC-042820 → TD-TC-042820.json<br>TC-042821 → TD-TC-042821.json<br>TC-042822 → TD-TC-042822.json<br>TC-042823 → TD-TC-042823.json<br>TC-042824 → TD-TC-042824.json<br>TC-042825 → TD-TC-042825.json<br>TC-042828 → TD-TC-042828.json<br>TC-042829 → TD-TC-042829.json<br>TC-042830 → TD-TC-042830.json<br>TC-042831 → TD-TC-042831.json<br>TC-042839 → TD-TC-042839.json<br>TC-042840 → TD-TC-042840.json<br>TC-042841 → TD-TC-042841.json<br>TC-042842 → TD-TC-042842.json<br>TC-042844 → TD-TC-042844.json<br>TC-042845 → TD-TC-042845.json<br>TC-042847 → TD-TC-042847.json<br>TC-042848 → TD-TC-042848.json<br>TC-042849 → TD-TC-042849.json<br>TC-042850 → TD-TC-042850.json<br>TC-042852 → TD-TC-042852.json<br>TC-042853 → TD-TC-042853.json<br>TC-042854 → TD-TC-042854.json<br>TC-042855 → TD-TC-042855.json<br>TC-042858 → TD-TC-042858.json<br>TC-042860 → TD-TC-042860.json<br>TC-042868 → TD-TC-042868.json<br>TC-042869 → TD-TC-042869.json<br>TC-042870 → TD-TC-042870.json<br>TC-042873 → TD-TC-042873.json<br>TC-042874 → TD-TC-042874.json<br>TC-042875 → TD-TC-042875.json<br>TC-042877 → TD-TC-042877.json<br>TC-042879 → TD-TC-042879.json<br>TC-042881 → TD-TC-042881.json<br>TC-042882 → TD-TC-042882.json<br>TC-042884 → TD-TC-042884.json<br>TC-042885 → TD-TC-042885.json<br>TC-042886 → TD-TC-042886.json<br>TC-042887 → TD-TC-042887.json<br>TC-042889 → TD-TC-042889.json<br>TC-042890 → TD-TC-042890.json<br>TC-042891 → TD-TC-042891.json<br>TC-042892 → TD-TC-042892.json<br>TC-042895 → TD-TC-042895.json<br>TC-042897 → TD-TC-042897.json<br>TC-042905 → TD-TC-042905.json<br>TC-042906 → TD-TC-042906.json<br>TC-042907 → TD-TC-042907.json<br>TC-042910 → TD-TC-042910.json<br>TC-042912 → TD-TC-042912.json<br>TC-042913 → TD-TC-042913.json<br>TC-042914 → TD-TC-042914.json<br>TC-042915 → TD-TC-042915.json<br>TC-042917 → TD-TC-042917.json<br>TC-042918 → TD-TC-042918.json<br>TC-042919 → TD-TC-042919.json<br>TC-042920 → TD-TC-042920.json<br>TC-042923 → TD-TC-042923.json<br>TC-042925 → TD-TC-042925.json<br>TC-042933 → TD-TC-042933.json<br>TC-042934 → TD-TC-042934.json<br>TC-042935 → TD-TC-042935.json<br>TC-042938 → TD-TC-042938.json<br>TC-042940 → TD-TC-042940.json<br>TC-042941 → TD-TC-042941.json<br>TC-042942 → TD-TC-042942.json<br>TC-042943 → TD-TC-042943.json<br>TC-042945 → TD-TC-042945.json<br>TC-042946 → TD-TC-042946.json<br>TC-042947 → TD-TC-042947.json<br>TC-042948 → TD-TC-042948.json<br>TC-042951 → TD-TC-042951.json<br>TC-042953 → TD-TC-042953.json<br>TC-042961 → TD-TC-042961.json<br>TC-042962 → TD-TC-042962.json<br>TC-042963 → TD-TC-042963.json<br>TC-042966 → TD-TC-042966.json<br>TC-042968 → TD-TC-042968.json<br>TC-042969 → TD-TC-042969.json<br>TC-042970 → TD-TC-042970.json<br>TC-042971 → TD-TC-042971.json<br>TC-042973 → TD-TC-042973.json<br>TC-042974 → TD-TC-042974.json<br>TC-042975 → TD-TC-042975.json<br>TC-042976 → TD-TC-042976.json<br>TC-042979 → TD-TC-042979.json<br>TC-042980 → TD-TC-042980.json<br>TC-042988 → TD-TC-042988.json<br>TC-042989 → TD-TC-042989.json<br>TC-042993 → TD-TC-042993.json<br>TC-042994 → TD-TC-042994.json<br>TC-042996 → TD-TC-042996.json<br>TC-042997 → TD-TC-042997.json<br>TC-042998 → TD-TC-042998.json<br>TC-042999 → TD-TC-042999.json<br>TC-043001 → TD-TC-043001.json<br>TC-043002 → TD-TC-043002.json<br>TC-043003 → TD-TC-043003.json<br>TC-043004 → TD-TC-043004.json<br>TC-043007 → TD-TC-043007.json<br>TC-043009 → TD-TC-043009.json<br>TC-043017 → TD-TC-043017.json<br>TC-043018 → TD-TC-043018.json<br>TC-043019 → TD-TC-043019.json<br>TC-043022 → TD-TC-043022.json<br>TC-043024 → TD-TC-043024.json<br>TC-043026 → TD-TC-043026.json<br>TC-043028 → TD-TC-043028.json<br>TC-043030 → TD-TC-043030.json<br>TC-043033 → TD-TC-043033.json<br>TC-043036 → TD-TC-043036.json<br>TC-043039 → TD-TC-043039.json<br>TC-043042 → TD-TC-043042.json<br>TC-043045 → TD-TC-043045.json<br>TC-043048 → TD-TC-043048.json<br>TC-043049 → TD-TC-043049.json<br>TC-043050 → TD-TC-043050.json<br>TC-043051 → TD-TC-043051.json<br>TC-043052 → TD-TC-043052.json<br>TC-043053 → TD-TC-043053.json<br>TC-043054 → TD-TC-043054.json<br>TC-043055 → TD-TC-043055.json<br>TC-043056 → TD-TC-043056.json<br>TC-043057 → TD-TC-043057.json<br>TC-043058 → TD-TC-043058.json<br>TC-043059 → TD-TC-043059.json<br>TC-043060 → TD-TC-043060.json<br>TC-043061 → TD-TC-043061.json<br>TC-043062 → TD-TC-043062.json<br>TC-043063 → TD-TC-043063.json<br>TC-043064 → TD-TC-043064.json<br>TC-043065 → TD-TC-043065.json<br>TC-043066 → TD-TC-043066.json<br>TC-043067 → TD-TC-043067.json<br>TC-043068 → TD-TC-043068.json<br>TC-043069 → TD-TC-043069.json<br>TC-043070 → TD-TC-043070.json<br>TC-043071 → TD-TC-043071.json<br>TC-043072 → TD-TC-043072.json<br>TC-043073 → TD-TC-043073.json<br>TC-043074 → TD-TC-043074.json<br>TC-043075 → TD-TC-043075.json<br>TC-043076 → TD-TC-043076.json<br>TC-043077 → TD-TC-043077.json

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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/credit_union_24_fid_pinless_debit/Credit_Union_24-FID_PINless_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042782** (BR76_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-042782.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ❌<br>• **Account Number** = **`5568016757018675`**<br>• **Card Discretionary Block Data** = **`28112016664722283112`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`427821`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** '0001' has Card Type '001', not 020 (Credit). ❌<br>• **Actual** = `0001` ❌<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A Card Type that fits a PINless POS Debit card (debit 011 or credit-presented 020 - to confirm)<br><br>**Check by hand:** step 1, [TD-TC-042782.json line 10](<../../../../30_11_11_full_run/credit_union_24_fid_pinless_debit/test_data/TD-TC-042782.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**6 TCs** (Main)<br>TC-042977 → TD-TC-042977.step1.purchase.json, TD-TC-042977.step2.timeout-reversal.json<br>TC-042978 → TD-TC-042978.step1.purchase.json, TD-TC-042978.step2.timeout-reversal.json<br>TC-042982 → TD-TC-042982.step1.purchase.json, TD-TC-042982.step2.timeout-reversal.json, TD-TC-042982.step3.timeout-reversal.json<br>TC-042983 → TD-TC-042983.step1.purchase.json, TD-TC-042983.step2.timeout-reversal.json<br>TC-042991 → TD-TC-042991.json<br>TC-043044 → TD-TC-043044.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/credit_union_24_fid_pinless_debit/Credit_Union_24-FID_PINless_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042977** (BR76_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-042977.step1.purchase.json`, `TD-TC-042977.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-042977.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5565480261893622`**<br>• **Card Discretionary Block Data** = **`0627`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`429771`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-042977.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5565480261893622`**<br>• **Card Discretionary Block Data** = **`0627`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-042977.step1.purchase.json line 27](<../../../../30_11_11_full_run/credit_union_24_fid_pinless_debit/test_data/TD-TC-042977.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**54 TCs** (Main)<br>TC-042795 → TD-TC-042795.step1.purchase.json, TD-TC-042795.step2.timeout-reversal.json<br>TC-042799 → TD-TC-042799.step1.purchase.json, TD-TC-042799.step2.timeout-reversal.json<br>TC-042800 → TD-TC-042800.step1.purchase.json, TD-TC-042800.step2.timeout-reversal.json, TD-TC-042800.step3.timeout-reversal.json<br>TC-042801 → TD-TC-042801.step1.purchase.json, TD-TC-042801.step2.timeout-reversal.json<br>TC-042802 → TD-TC-042802.step1.purchase.json, TD-TC-042802.step2.timeout-reversal.json<br>TC-042803 → TD-TC-042803.step1.purchase.json, TD-TC-042803.step2.timeout-reversal.json<br>TC-042804 → TD-TC-042804.step1.purchase.json, TD-TC-042804.step2.timeout-reversal.json, TD-TC-042804.step3.timeout-reversal.json, TD-TC-042804.step4.timeout-reversal.json<br>TC-042805 → TD-TC-042805.step1.purchase.json, TD-TC-042805.step2.totals.json<br>TC-042826 → TD-TC-042826.step1.purchase.json, TD-TC-042826.step2.timeout-reversal.json<br>TC-042827 → TD-TC-042827.step1.purchase.json, TD-TC-042827.step2.timeout-reversal.json<br>TC-042832 → TD-TC-042832.step1.purchase.json, TD-TC-042832.step2.timeout-reversal.json<br>TC-042833 → TD-TC-042833.step1.purchase.json, TD-TC-042833.step2.timeout-reversal.json, TD-TC-042833.step3.timeout-reversal.json<br>TC-042834 → TD-TC-042834.step1.purchase.json, TD-TC-042834.step2.timeout-reversal.json<br>TC-042835 → TD-TC-042835.step1.purchase.json, TD-TC-042835.step2.timeout-reversal.json<br>TC-042836 → TD-TC-042836.step1.purchase.json, TD-TC-042836.step2.timeout-reversal.json<br>TC-042837 → TD-TC-042837.step1.purchase.json, TD-TC-042837.step2.timeout-reversal.json, TD-TC-042837.step3.timeout-reversal.json, TD-TC-042837.step4.timeout-reversal.json<br>TC-042838 → TD-TC-042838.step1.purchase.json, TD-TC-042838.step2.totals.json<br>TC-042856 → TD-TC-042856.step1.purchase.json, TD-TC-042856.step2.timeout-reversal.json<br>TC-042857 → TD-TC-042857.step1.purchase.json, TD-TC-042857.step2.timeout-reversal.json<br>TC-042861 → TD-TC-042861.step1.purchase.json, TD-TC-042861.step2.timeout-reversal.json<br>TC-042862 → TD-TC-042862.step1.purchase.json, TD-TC-042862.step2.timeout-reversal.json, TD-TC-042862.step3.timeout-reversal.json<br>TC-042863 → TD-TC-042863.step1.purchase.json, TD-TC-042863.step2.timeout-reversal.json<br>TC-042864 → TD-TC-042864.step1.purchase.json, TD-TC-042864.step2.timeout-reversal.json<br>TC-042865 → TD-TC-042865.step1.purchase.json, TD-TC-042865.step2.timeout-reversal.json<br>TC-042866 → TD-TC-042866.step1.purchase.json, TD-TC-042866.step2.timeout-reversal.json, TD-TC-042866.step3.timeout-reversal.json, TD-TC-042866.step4.timeout-reversal.json<br>TC-042867 → TD-TC-042867.step1.purchase.json, TD-TC-042867.step2.totals.json<br>TC-042893 → TD-TC-042893.step1.purchase.json, TD-TC-042893.step2.timeout-reversal.json<br>TC-042894 → TD-TC-042894.step1.purchase.json, TD-TC-042894.step2.timeout-reversal.json<br>TC-042898 → TD-TC-042898.step1.purchase.json, TD-TC-042898.step2.timeout-reversal.json<br>TC-042899 → TD-TC-042899.step1.purchase.json, TD-TC-042899.step2.timeout-reversal.json, TD-TC-042899.step3.timeout-reversal.json<br>TC-042900 → TD-TC-042900.step1.purchase.json, TD-TC-042900.step2.timeout-reversal.json<br>TC-042901 → TD-TC-042901.step1.purchase.json, TD-TC-042901.step2.timeout-reversal.json<br>TC-042902 → TD-TC-042902.step1.purchase.json, TD-TC-042902.step2.timeout-reversal.json<br>TC-042903 → TD-TC-042903.step1.purchase.json, TD-TC-042903.step2.timeout-reversal.json, TD-TC-042903.step3.timeout-reversal.json, TD-TC-042903.step4.timeout-reversal.json<br>TC-042904 → TD-TC-042904.step1.purchase.json, TD-TC-042904.step2.totals.json<br>TC-043005 → TD-TC-043005.step1.purchase.json, TD-TC-043005.step2.timeout-reversal.json<br>TC-043006 → TD-TC-043006.step1.purchase.json, TD-TC-043006.step2.timeout-reversal.json<br>TC-043010 → TD-TC-043010.step1.purchase.json, TD-TC-043010.step2.timeout-reversal.json<br>TC-043011 → TD-TC-043011.step1.purchase.json, TD-TC-043011.step2.timeout-reversal.json, TD-TC-043011.step3.timeout-reversal.json<br>TC-043012 → TD-TC-043012.step1.purchase.json, TD-TC-043012.step2.timeout-reversal.json<br>TC-043013 → TD-TC-043013.step1.purchase.json, TD-TC-043013.step2.timeout-reversal.json<br>TC-043014 → TD-TC-043014.step1.purchase.json, TD-TC-043014.step2.timeout-reversal.json<br>TC-043015 → TD-TC-043015.step1.purchase.json, TD-TC-043015.step2.timeout-reversal.json, TD-TC-043015.step3.timeout-reversal.json, TD-TC-043015.step4.timeout-reversal.json<br>TC-043016 → TD-TC-043016.step1.purchase.json, TD-TC-043016.step2.totals.json<br>TC-043023 → TD-TC-043023.step1.return.json, TD-TC-043023.step2.totals.json<br>TC-043027 → TD-TC-043027.step1.return.json, TD-TC-043027.step2.totals.json<br>TC-043031 → TD-TC-043031.step1.return.json, TD-TC-043031.step2.totals.json<br>TC-043034 → TD-TC-043034.step1.return.json, TD-TC-043034.step2.totals.json<br>TC-043046 → TD-TC-043046.step1.return.json, TD-TC-043046.step2.totals.json<br>TC-043078 → TD-TC-043078.json<br>TC-043079 → TD-TC-043079.json<br>TC-043080 → TD-TC-043080.json<br>TC-043083 → TD-TC-043083.json<br>TC-043084 → TD-TC-043084.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card read from the chip or stripe, but the card data is only an MMYY expiry)<br>`D-13`

</td>
<td align="left" valign="top">

**Card read from the chip or stripe, but the card data is only an MMYY expiry.**<br><br>**What the checker reports:** '1230' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-042794.<br><br>**Fix:** A value that meets: AN, variable length 51.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=79>)<br>
**ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=80>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/credit_union_24_fid_pinless_debit/Credit_Union_24-FID_PINless_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042795** (BR76_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-042795.step1.purchase.json`, `TD-TC-042795.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-042795.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5564971177391025`**<br>• **Card Discretionary Block Data** = **`1230`** ⚠️<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`427951`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-042795.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5564971177391025`**<br>• **Card Discretionary Block Data** = **`1230`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`427951`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '1230' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. ⚠️<br>• **Actual** = `1230` ⚠️<br>• **Expected** = `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.<br><br>**Corrected version.** A value that meets: AN, variable length 51.<br><br>**Check by hand:** step 1, [TD-TC-042795.step1.purchase.json line 15](<../../../../30_11_11_full_run/credit_union_24_fid_pinless_debit/test_data/TD-TC-042795.step1.purchase.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**21 TCs** (Main)<br>TC-042966 → TD-TC-042966.json<br>TC-042968 → TD-TC-042968.json<br>TC-042969 → TD-TC-042969.json<br>TC-042970 → TD-TC-042970.json<br>TC-042971 → TD-TC-042971.json<br>TC-042973 → TD-TC-042973.json<br>TC-042974 → TD-TC-042974.json<br>TC-042975 → TD-TC-042975.json<br>TC-042976 → TD-TC-042976.json<br>TC-042979 → TD-TC-042979.json<br>TC-042980 → TD-TC-042980.json<br>TC-042981 → TD-TC-042981.step1.purchase.json, TD-TC-042981.step2.timeout-reversal.json<br>TC-042984 → TD-TC-042984.step1.purchase.json, TD-TC-042984.step2.timeout-reversal.json<br>TC-042985 → TD-TC-042985.step1.purchase.json, TD-TC-042985.step2.timeout-reversal.json<br>TC-042986 → TD-TC-042986.step1.purchase.json, TD-TC-042986.step2.timeout-reversal.json, TD-TC-042986.step3.timeout-reversal.json, TD-TC-042986.step4.timeout-reversal.json<br>TC-042987 → TD-TC-042987.step1.purchase.json, TD-TC-042987.step2.totals.json<br>TC-042988 → TD-TC-042988.json<br>TC-042989 → TD-TC-042989.json<br>TC-042993 → TD-TC-042993.json<br>TC-043042 → TD-TC-043042.json<br>TC-043043 → TD-TC-043043.step1.return.json, TD-TC-043043.step2.totals.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/credit_union_24_fid_pinless_debit/Credit_Union_24-FID_PINless_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042966** (BR76_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-042966.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5532567861697625`**<br>• **Card Discretionary Block Data** = **`0128`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`429661`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-042966.json line 58](<../../../../30_11_11_full_run/credit_union_24_fid_pinless_debit/test_data/TD-TC-042966.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-042877 → TD-TC-042877.json<br>TC-042879 → TD-TC-042879.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/credit_union_24_fid_pinless_debit/Credit_Union_24-FID_PINless_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042877** (BR76_TS3_TC29)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-042877.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5532543762615743`**<br>• **Card Discretionary Block Data** = **`3107`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`428771`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a reversal. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-042877.json line 23](<../../../../30_11_11_full_run/credit_union_24_fid_pinless_debit/test_data/TD-TC-042877.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-042795 → TD-TC-042795.step1.purchase.json, TD-TC-042795.step2.timeout-reversal.json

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
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/credit_union_24_fid_pinless_debit/Credit_Union_24-FID_PINless_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042795** (BR76_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-042795.step1.purchase.json`, `TD-TC-042795.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-042795.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5564971177391025`**<br>• **Card Discretionary Block Data** = **`1230`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`427951`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-042795.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`** ❌<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5564971177391025`**<br>• **Card Discretionary Block Data** = **`1230`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`427951`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ❌<br>• **Actual** = `JX41894821002` ❌<br>• **Expected** = Use a second real terminal of the same merchant.<br><br>**Corrected version.** A second real terminal of the same merchant assigned by BUYPASS<br><br>**Check by hand:** step 2, [TD-TC-042795.step2.timeout-reversal.json line 9](<../../../../30_11_11_full_run/credit_union_24_fid_pinless_debit/test_data/TD-TC-042795.step2.timeout-reversal.json#L9>) → Standard Message Data Segment (Segment 100) → `TerminalIdentifier` - this is Element 102 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**67 TCs** (Main)<br>TC-042799 → TD-TC-042799.step1.purchase.json, TD-TC-042799.step2.timeout-reversal.json<br>TC-042800 → TD-TC-042800.step1.purchase.json, TD-TC-042800.step2.timeout-reversal.json, TD-TC-042800.step3.timeout-reversal.json<br>TC-042802 → TD-TC-042802.step1.purchase.json, TD-TC-042802.step2.timeout-reversal.json<br>TC-042803 → TD-TC-042803.step1.purchase.json, TD-TC-042803.step2.timeout-reversal.json<br>TC-042804 → TD-TC-042804.step1.purchase.json, TD-TC-042804.step2.timeout-reversal.json, TD-TC-042804.step3.timeout-reversal.json, TD-TC-042804.step4.timeout-reversal.json<br>TC-042832 → TD-TC-042832.step1.purchase.json, TD-TC-042832.step2.timeout-reversal.json<br>TC-042833 → TD-TC-042833.step1.purchase.json, TD-TC-042833.step2.timeout-reversal.json, TD-TC-042833.step3.timeout-reversal.json<br>TC-042835 → TD-TC-042835.step1.purchase.json, TD-TC-042835.step2.timeout-reversal.json<br>TC-042836 → TD-TC-042836.step1.purchase.json, TD-TC-042836.step2.timeout-reversal.json<br>TC-042837 → TD-TC-042837.step1.purchase.json, TD-TC-042837.step2.timeout-reversal.json, TD-TC-042837.step3.timeout-reversal.json, TD-TC-042837.step4.timeout-reversal.json<br>TC-042861 → TD-TC-042861.step1.purchase.json, TD-TC-042861.step2.timeout-reversal.json<br>TC-042862 → TD-TC-042862.step1.purchase.json, TD-TC-042862.step2.timeout-reversal.json, TD-TC-042862.step3.timeout-reversal.json<br>TC-042864 → TD-TC-042864.step1.purchase.json, TD-TC-042864.step2.timeout-reversal.json<br>TC-042865 → TD-TC-042865.step1.purchase.json, TD-TC-042865.step2.timeout-reversal.json<br>TC-042866 → TD-TC-042866.step1.purchase.json, TD-TC-042866.step2.timeout-reversal.json, TD-TC-042866.step3.timeout-reversal.json, TD-TC-042866.step4.timeout-reversal.json<br>TC-042879 → TD-TC-042879.json<br>TC-042881 → TD-TC-042881.json<br>TC-042898 → TD-TC-042898.step1.purchase.json, TD-TC-042898.step2.timeout-reversal.json<br>TC-042899 → TD-TC-042899.step1.purchase.json, TD-TC-042899.step2.timeout-reversal.json, TD-TC-042899.step3.timeout-reversal.json<br>TC-042901 → TD-TC-042901.step1.purchase.json, TD-TC-042901.step2.timeout-reversal.json<br>TC-042902 → TD-TC-042902.step1.purchase.json, TD-TC-042902.step2.timeout-reversal.json<br>TC-042903 → TD-TC-042903.step1.purchase.json, TD-TC-042903.step2.timeout-reversal.json, TD-TC-042903.step3.timeout-reversal.json, TD-TC-042903.step4.timeout-reversal.json<br>TC-042926 → TD-TC-042926.step1.purchase.json, TD-TC-042926.step2.timeout-reversal.json<br>TC-042927 → TD-TC-042927.step1.purchase.json, TD-TC-042927.step2.timeout-reversal.json, TD-TC-042927.step3.timeout-reversal.json<br>TC-042929 → TD-TC-042929.step1.purchase.json, TD-TC-042929.step2.timeout-reversal.json<br>TC-042930 → TD-TC-042930.step1.purchase.json, TD-TC-042930.step2.timeout-reversal.json<br>TC-042931 → TD-TC-042931.step1.purchase.json, TD-TC-042931.step2.timeout-reversal.json, TD-TC-042931.step3.timeout-reversal.json, TD-TC-042931.step4.timeout-reversal.json<br>TC-042954 → TD-TC-042954.step1.purchase.json, TD-TC-042954.step2.timeout-reversal.json<br>TC-042955 → TD-TC-042955.step1.purchase.json, TD-TC-042955.step2.timeout-reversal.json, TD-TC-042955.step3.timeout-reversal.json<br>TC-042957 → TD-TC-042957.step1.purchase.json, TD-TC-042957.step2.timeout-reversal.json<br>TC-042958 → TD-TC-042958.step1.purchase.json, TD-TC-042958.step2.timeout-reversal.json<br>TC-042959 → TD-TC-042959.step1.purchase.json, TD-TC-042959.step2.timeout-reversal.json, TD-TC-042959.step3.timeout-reversal.json, TD-TC-042959.step4.timeout-reversal.json<br>TC-042981 → TD-TC-042981.step1.purchase.json, TD-TC-042981.step2.timeout-reversal.json<br>TC-042982 → TD-TC-042982.step1.purchase.json, TD-TC-042982.step2.timeout-reversal.json, TD-TC-042982.step3.timeout-reversal.json<br>TC-042984 → TD-TC-042984.step1.purchase.json, TD-TC-042984.step2.timeout-reversal.json<br>TC-042985 → TD-TC-042985.step1.purchase.json, TD-TC-042985.step2.timeout-reversal.json<br>TC-042986 → TD-TC-042986.step1.purchase.json, TD-TC-042986.step2.timeout-reversal.json, TD-TC-042986.step3.timeout-reversal.json, TD-TC-042986.step4.timeout-reversal.json<br>TC-043010 → TD-TC-043010.step1.purchase.json, TD-TC-043010.step2.timeout-reversal.json<br>TC-043011 → TD-TC-043011.step1.purchase.json, TD-TC-043011.step2.timeout-reversal.json, TD-TC-043011.step3.timeout-reversal.json<br>TC-043013 → TD-TC-043013.step1.purchase.json, TD-TC-043013.step2.timeout-reversal.json<br>TC-043014 → TD-TC-043014.step1.purchase.json, TD-TC-043014.step2.timeout-reversal.json<br>TC-043015 → TD-TC-043015.step1.purchase.json, TD-TC-043015.step2.timeout-reversal.json, TD-TC-043015.step3.timeout-reversal.json, TD-TC-043015.step4.timeout-reversal.json<br>TC-043022 → TD-TC-043022.json<br>TC-043023 → TD-TC-043023.step1.return.json, TD-TC-043023.step2.totals.json<br>TC-043024 → TD-TC-043024.json<br>TC-043026 → TD-TC-043026.json<br>TC-043027 → TD-TC-043027.step1.return.json, TD-TC-043027.step2.totals.json<br>TC-043028 → TD-TC-043028.json<br>TC-043030 → TD-TC-043030.json<br>TC-043031 → TD-TC-043031.step1.return.json, TD-TC-043031.step2.totals.json<br>TC-043033 → TD-TC-043033.json<br>TC-043034 → TD-TC-043034.step1.return.json, TD-TC-043034.step2.totals.json<br>TC-043036 → TD-TC-043036.json<br>TC-043037 → TD-TC-043037.step1.return.json, TD-TC-043037.step2.totals.json<br>TC-043039 → TD-TC-043039.json<br>TC-043040 → TD-TC-043040.step1.return.json, TD-TC-043040.step2.totals.json<br>TC-043042 → TD-TC-043042.json<br>TC-043043 → TD-TC-043043.step1.return.json, TD-TC-043043.step2.totals.json<br>TC-043045 → TD-TC-043045.json<br>TC-043046 → TD-TC-043046.step1.return.json, TD-TC-043046.step2.totals.json<br>TC-043064 → TD-TC-043064.json<br>TC-043065 → TD-TC-043065.json<br>TC-043066 → TD-TC-043066.json<br>TC-043067 → TD-TC-043067.json<br>TC-043068 → TD-TC-043068.json<br>TC-043069 → TD-TC-043069.json<br>TC-043070 → TD-TC-043070.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-042877.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/credit_union_24_fid_pinless_debit/Credit_Union_24-FID_PINless_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042799** (BR76_TS1_TC20)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]"*<br>**Goal:** Valid flow: Purchase/Capture → Time-out Reversal<br>**File:** `TD-TC-042799.step1.purchase.json`, `TD-TC-042799.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-042799.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5564767441419745`**<br>• **Card Discretionary Block Data** = **`1227`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`427991`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-042799.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5564767441419745`**<br>• **Card Discretionary Block Data** = **`1227`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`427991`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 18](<../../../../30_11_11_full_run/credit_union_24_fid_pinless_debit/test_cases/test_cases.jsonl#L18>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**31 TCs** (Main)<br>TC-042783 → TD-TC-042783.json<br>TC-042789 → TD-TC-042789.json<br>TC-042790 → TD-TC-042790.json<br>TC-042796 → TD-TC-042796.json<br>TC-042815 → TD-TC-042815.json<br>TC-042821 → TD-TC-042821.json<br>TC-042822 → TD-TC-042822.json<br>TC-042828 → TD-TC-042828.json<br>TC-042845 → TD-TC-042845.json<br>TC-042852 → TD-TC-042852.json<br>TC-042858 → TD-TC-042858.json<br>TC-042882 → TD-TC-042882.json<br>TC-042889 → TD-TC-042889.json<br>TC-042895 → TD-TC-042895.json<br>TC-042910 → TD-TC-042910.json<br>TC-042917 → TD-TC-042917.json<br>TC-042923 → TD-TC-042923.json<br>TC-042938 → TD-TC-042938.json<br>TC-042945 → TD-TC-042945.json<br>TC-042951 → TD-TC-042951.json<br>TC-042966 → TD-TC-042966.json<br>TC-042973 → TD-TC-042973.json<br>TC-042979 → TD-TC-042979.json<br>TC-042994 → TD-TC-042994.json<br>TC-043001 → TD-TC-043001.json<br>TC-043007 → TD-TC-043007.json<br>TC-043078 → TD-TC-043078.json<br>TC-043079 → TD-TC-043079.json<br>TC-043080 → TD-TC-043080.json<br>TC-043083 → TD-TC-043083.json<br>TC-043084 → TD-TC-043084.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/credit_union_24_fid_pinless_debit/Credit_Union_24-FID_PINless_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042783** (BR76_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-042783.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5568016757018675`**<br>• **Card Discretionary Block Data** = **`28112016664722283112`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`427831`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/credit_union_24_fid_pinless_debit/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-043087 → TD-TC-043087.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/credit_union_24_fid_pinless_debit/Credit_Union_24-FID_PINless_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043087** (BR76_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-043087.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5533324000998046`**<br>• **Card Discretionary Block Data** = **`32042019076286396212`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`430871`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 279](<../../../../30_11_11_full_run/credit_union_24_fid_pinless_debit/test_cases/test_cases.jsonl#L279>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-042782`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 102 → Product Code / Segment 111 → Table 078 sub-table 14.**<br><br>Worklist main A1 (30-11): Opened the examples: a Non-Fuel product is sent in DS 102 without Table 078, but the rule targets MasterCard Enhanced Fleet EMV and the card is a PINless debit card; whether it applies is for the SME.<br><br>**Action:** Non-Fuel measurement code in Table 078 sub-table 14 (MasterCard Enhanced Fleet EMV)<br><br>**Recorded review:** `e7cb6e20`; **NEEDS_SME**; confidence `low`; rules read: ELEM-B-RULE-140<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/credit_union_24_fid_pinless_debit/Credit_Union_24-FID_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042782** (BR76_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-042782.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 102 → Product Code / Segment 111 → Table 078 sub-table 14`<br><br>**Step 2: What the test data sends / setup.** `Segment 102 Product Code 400 (General merchandise, a Non-Fuel product); no Table 078 sent` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A1 (30-11): Opened the examples: a Non-Fuel product is sent in DS 102 without Table 078, but the rule targets MasterCard Enhanced Fleet EMV and the card is a PINless debit card; whether it applies is for the SME. ⚠️<br><br>**Step 4: Action.** Non-Fuel measurement code in Table 078 sub-table 14 (MasterCard Enhanced Fleet EMV)

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-042966`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 response → Table 034 (K-034); request Segment 111 → Table 049.**<br><br>Worklist main A8 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** Table 034 (K-034) returned per the rule's request condition<br><br>**Recorded review:** `557f0524`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/credit_union_24_fid_pinless_debit/Credit_Union_24-FID_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042966** (BR76_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-042966.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 response → Table 034 (K-034); request Segment 111 → Table 049`<br><br>**Step 2: What the test data sends / setup.** `Request Table 049 = 021C (sub-table 02 only); the response is not part of the test data` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 034 (K-034) returned per the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-042966`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 response → Table 038 (K-038); request Segment 111 → Table 049.**<br><br>Worklist main A9 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** Table 038 (K-038) returned per the rule's request condition<br><br>**Recorded review:** `fb5c202f`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/credit_union_24_fid_pinless_debit/Credit_Union_24-FID_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042966** (BR76_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-042966.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 response → Table 038 (K-038); request Segment 111 → Table 049`<br><br>**Step 2: What the test data sends / setup.** `Request Table 049 = 021C (sub-table 02 only); the response is not part of the test data` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 038 (K-038) returned per the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-042966`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 response → Table 039 (K-039); request Segment 111 → Table 049.**<br><br>Worklist main A10 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** Table 039 (K-039) returned per the rule's request condition<br><br>**Recorded review:** `c5a93c5d`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/credit_union_24_fid_pinless_debit/Credit_Union_24-FID_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042966** (BR76_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-042966.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 response → Table 039 (K-039); request Segment 111 → Table 049`<br><br>**Step 2: What the test data sends / setup.** `Request Table 049 = 021C (sub-table 02 only); the response is not part of the test data` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 039 (K-039) returned per the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-042966`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 response → Table 044 (K-044); request Segment 111 → Table 049.**<br><br>Worklist main A11 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** Table 044 (K-044) returned per the rule's request condition<br><br>**Recorded review:** `a9bfa72c`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/credit_union_24_fid_pinless_debit/Credit_Union_24-FID_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042966** (BR76_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-042966.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 response → Table 044 (K-044); request Segment 111 → Table 049`<br><br>**Step 2: What the test data sends / setup.** `Request Table 049 = 021C (sub-table 02 only); the response is not part of the test data` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 044 (K-044) returned per the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-042966`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 response → Table 045 (K-045); request Segment 111 → Table 049.**<br><br>Worklist main A12 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** Table 045 (K-045) returned per the rule's request condition<br><br>**Recorded review:** `54359121`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/credit_union_24_fid_pinless_debit/Credit_Union_24-FID_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042966** (BR76_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-042966.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 response → Table 045 (K-045); request Segment 111 → Table 049`<br><br>**Step 2: What the test data sends / setup.** `Request Table 049 = 021C (sub-table 02 only); the response is not part of the test data` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 045 (K-045) returned per the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-042966`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 response → Table 046 (K-046); request Segment 111 → Table 049.**<br><br>Worklist main A13 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** Table 046 (K-046) returned per the rule's request condition<br><br>**Recorded review:** `a7f509eb`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/credit_union_24_fid_pinless_debit/Credit_Union_24-FID_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042966** (BR76_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-042966.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 response → Table 046 (K-046); request Segment 111 → Table 049`<br><br>**Step 2: What the test data sends / setup.** `Request Table 049 = 021C (sub-table 02 only); the response is not part of the test data` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 046 (K-046) returned per the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-042966`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 response → Table 047 (K-047); request Segment 111 → Table 049.**<br><br>Worklist main A14 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** Table 047 (K-047) returned per the rule's request condition<br><br>**Recorded review:** `4d358c04`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/credit_union_24_fid_pinless_debit/Credit_Union_24-FID_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042966** (BR76_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-042966.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 response → Table 047 (K-047); request Segment 111 → Table 049`<br><br>**Step 2: What the test data sends / setup.** `Request Table 049 = 021C (sub-table 02 only); the response is not part of the test data` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A14 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 047 (K-047) returned per the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-042794`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '='.**<br><br>Worklist main C3 (30-11): Opened step 1: EMV chip read (Table 005 = 051) with only a 4-digit expiry; precedent G-14 - expiry-only card data on chip/stripe tests is for the SME.<br><br>**Action:** Track 2 data after '=' for a chip-read card<br><br>**Recorded review:** `12979b6d`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-A-RULE-036<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/credit_union_24_fid_pinless_debit/Credit_Union_24-FID_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042794** (BR76_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-042794.step1.purchase.json`, `TD-TC-042794.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 1 → Segment 100 → Card Discretionary Block Data`<br><br>**Step 2: What the test data sends / setup.** `0629` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): Opened step 1: EMV chip read (Table 005 = 051) with only a 4-digit expiry; precedent G-14 - expiry-only card data on chip/stripe tests is for the SME. ⚠️<br><br>**Step 4: Action.** Track 2 data after '=' for a chip-read card

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-042877`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): Opened the test case: it accepts 0 or 2 with no stated host setup; precedent G-14 - several acceptable codes without a host setup is for the SME.<br><br>**Action:** One expected Response Code<br><br>**Recorded review:** `ee94b482`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/credit_union_24_fid_pinless_debit/Credit_Union_24-FID_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042877** (BR76_TS3_TC29)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-042877.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case → expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `acceptable_values 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): Opened the test case: it accepts 0 or 2 with no stated host setup; precedent G-14 - several acceptable codes without a host setup is for the SME. ⚠️<br><br>**Step 4: Action.** One expected Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-042966`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): Opened the Credential on File test data (Table 005 = 101): only a 4-digit expiry is sent and the compendium states no expiry format for entry mode 10.<br><br>**Action:** Expiry format for stored credentials (entry mode 10) to confirm with BUYPASS<br><br>**Recorded review:** `e9422d82`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/credit_union_24_fid_pinless_debit/Credit_Union_24-FID_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042966** (BR76_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-042966.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Card Discretionary Block Data (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `0128` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): Opened the Credential on File test data (Table 005 = 101): only a 4-digit expiry is sent and the compendium states no expiry format for entry mode 10. ⚠️<br><br>**Step 4: Action.** Expiry format for stored credentials (entry mode 10) to confirm with BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-043023`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C9 (30-11): Opened the return and totals files: a Merchandise Return counts +count/-amount but ATL105 defines no sign for the totals amounts; the sidecar declares the totals as awaited client values.<br><br>**Action:** Sign of a negative net amount in the Totals Request (not stated by ATL105)<br><br>**Recorded review:** `49ab6124`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/credit_union_24_fid_pinless_debit/Credit_Union_24-FID_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043023** (BR76_TS9_TC3)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-043023.step1.return.json`, `TD-TC-043023.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Totals Request → Segment 105 card bucket`<br><br>**Step 2: What the test data sends / setup.** `Merchandise Return 1500, then totals CC count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): Opened the return and totals files: a Merchandise Return counts +count/-amount but ATL105 defines no sign for the totals amounts; the sidecar declares the totals as awaited client values. ⚠️<br><br>**Step 4: Action.** Sign of a negative net amount in the Totals Request (not stated by ATL105)

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-042827 → TD-TC-042827.step1.purchase.json, TD-TC-042827.step2.timeout-reversal.json<br>TC-042857 → TD-TC-042857.step1.purchase.json, TD-TC-042857.step2.timeout-reversal.json<br>TC-042894 → TD-TC-042894.step1.purchase.json, TD-TC-042894.step2.timeout-reversal.json<br>TC-042922 → TD-TC-042922.step1.purchase.json, TD-TC-042922.step2.timeout-reversal.json<br>TC-042950 → TD-TC-042950.step1.purchase.json, TD-TC-042950.step2.timeout-reversal.json<br>TC-042978 → TD-TC-042978.step1.purchase.json, TD-TC-042978.step2.timeout-reversal.json<br>TC-043006 → TD-TC-043006.step1.purchase.json, TD-TC-043006.step2.timeout-reversal.json<br>TC-043086 → TD-TC-043086.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/credit_union_24_fid_pinless_debit/Credit_Union_24-FID_PINless_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042827** (BR76_TS2_TC16)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-042827.step1.purchase.json`, `TD-TC-042827.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-042827.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-042878`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): Opened the test case and data; ATL105 Chapter 10 section 10.3.2 (Supported Transaction Types) lists the supported transactions for this card program without Mail/Phone Reversal, so the premise is in ATL105 (outside the compendium, G-09).<br><br>**Conclusion:** Negative premise stated in ATL105<br><br>**Recorded review:** `a7dff66d`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/credit_union_24_fid_pinless_debit/Credit_Union_24-FID_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042878** (BR76_TS3_TC30)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Credit Union 24-FID PINless POS Debit card (transaction not supported) → declined<br>**File:** `TD-TC-042878.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case → test_objective (Mail/Phone Reversal, Transaction Type C)`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal sent on a Credit Union 24-FID PINless POS Debit card, expected decline` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): Opened the test case and data; ATL105 Chapter 10 section 10.3.2 (Supported Transaction Types) lists the supported transactions for this card program without Mail/Phone Reversal, so the premise is in ATL105 (outside the compendium, G-09).<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Negative premise stated in ATL105

</td>
</tr>
</tbody>
</table>
