# Run Set 30-11-2026: Defect Sheet (Jeanie Direct PINless, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/jeanie_direct_pinless_debit/test_cases/test_cases.jsonl>) (279 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/jeanie_direct_pinless_debit/test_data>) (383 files)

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

**Main:** `atl105-full-generated-cfb2a97796`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `jeanie_direct_pinless_debit:main:20261130-222415-34c93f` (status `finalized`)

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

**Main:** [Jeanie_Direct_PINless_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/jeanie_direct_pinless_debit/Jeanie_Direct_PINless_Defect_Demo_Sheet.md>) · easy-read: [Jeanie_Direct_PINless_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/jeanie_direct_pinless_debit/Jeanie_Direct_PINless_Defect_Sheet_Easy_Read.md>)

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

12-25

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

26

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (13 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

12-25

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (1 results)

</td>
<td align="left" valign="top">

26

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

7 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 4 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `jeanie_direct_pinless_debit@20261130-222415-34c93f`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**64 TCs** (Main)<br>TC-051709 → TD-TC-051709.step1.purchase.json, TD-TC-051709.step2.timeout-reversal.json<br>TC-051710 → TD-TC-051710.step1.purchase.json, TD-TC-051710.step2.timeout-reversal.json<br>TC-051714 → TD-TC-051714.step1.purchase.json, TD-TC-051714.step2.timeout-reversal.json<br>TC-051715 → TD-TC-051715.step1.purchase.json, TD-TC-051715.step2.timeout-reversal.json, TD-TC-051715.step3.timeout-reversal.json<br>TC-051716 → TD-TC-051716.step1.purchase.json, TD-TC-051716.step2.timeout-reversal.json<br>TC-051717 → TD-TC-051717.step1.purchase.json, TD-TC-051717.step2.timeout-reversal.json<br>TC-051718 → TD-TC-051718.step1.purchase.json, TD-TC-051718.step2.timeout-reversal.json<br>TC-051719 → TD-TC-051719.step1.purchase.json, TD-TC-051719.step2.timeout-reversal.json, TD-TC-051719.step3.timeout-reversal.json, TD-TC-051719.step4.timeout-reversal.json<br>TC-051741 → TD-TC-051741.step1.purchase.json, TD-TC-051741.step2.timeout-reversal.json<br>TC-051742 → TD-TC-051742.step1.purchase.json, TD-TC-051742.step2.timeout-reversal.json<br>TC-051747 → TD-TC-051747.step1.purchase.json, TD-TC-051747.step2.timeout-reversal.json<br>TC-051748 → TD-TC-051748.step1.purchase.json, TD-TC-051748.step2.timeout-reversal.json, TD-TC-051748.step3.timeout-reversal.json<br>TC-051749 → TD-TC-051749.step1.purchase.json, TD-TC-051749.step2.timeout-reversal.json<br>TC-051750 → TD-TC-051750.step1.purchase.json, TD-TC-051750.step2.timeout-reversal.json<br>TC-051751 → TD-TC-051751.step1.purchase.json, TD-TC-051751.step2.timeout-reversal.json<br>TC-051752 → TD-TC-051752.step1.purchase.json, TD-TC-051752.step2.timeout-reversal.json, TD-TC-051752.step3.timeout-reversal.json, TD-TC-051752.step4.timeout-reversal.json<br>TC-051771 → TD-TC-051771.step1.purchase.json, TD-TC-051771.step2.timeout-reversal.json<br>TC-051772 → TD-TC-051772.step1.purchase.json, TD-TC-051772.step2.timeout-reversal.json<br>TC-051776 → TD-TC-051776.step1.purchase.json, TD-TC-051776.step2.timeout-reversal.json<br>TC-051777 → TD-TC-051777.step1.purchase.json, TD-TC-051777.step2.timeout-reversal.json, TD-TC-051777.step3.timeout-reversal.json<br>TC-051778 → TD-TC-051778.step1.purchase.json, TD-TC-051778.step2.timeout-reversal.json<br>TC-051779 → TD-TC-051779.step1.purchase.json, TD-TC-051779.step2.timeout-reversal.json<br>TC-051780 → TD-TC-051780.step1.purchase.json, TD-TC-051780.step2.timeout-reversal.json<br>TC-051781 → TD-TC-051781.step1.purchase.json, TD-TC-051781.step2.timeout-reversal.json, TD-TC-051781.step3.timeout-reversal.json, TD-TC-051781.step4.timeout-reversal.json<br>TC-051808 → TD-TC-051808.step1.purchase.json, TD-TC-051808.step2.timeout-reversal.json<br>TC-051809 → TD-TC-051809.step1.purchase.json, TD-TC-051809.step2.timeout-reversal.json<br>TC-051813 → TD-TC-051813.step1.purchase.json, TD-TC-051813.step2.timeout-reversal.json<br>TC-051814 → TD-TC-051814.step1.purchase.json, TD-TC-051814.step2.timeout-reversal.json, TD-TC-051814.step3.timeout-reversal.json<br>TC-051815 → TD-TC-051815.step1.purchase.json, TD-TC-051815.step2.timeout-reversal.json<br>TC-051816 → TD-TC-051816.step1.purchase.json, TD-TC-051816.step2.timeout-reversal.json<br>TC-051817 → TD-TC-051817.step1.purchase.json, TD-TC-051817.step2.timeout-reversal.json<br>TC-051818 → TD-TC-051818.step1.purchase.json, TD-TC-051818.step2.timeout-reversal.json, TD-TC-051818.step3.timeout-reversal.json, TD-TC-051818.step4.timeout-reversal.json<br>TC-051836 → TD-TC-051836.step1.purchase.json, TD-TC-051836.step2.timeout-reversal.json<br>TC-051837 → TD-TC-051837.step1.purchase.json, TD-TC-051837.step2.timeout-reversal.json<br>TC-051841 → TD-TC-051841.step1.purchase.json, TD-TC-051841.step2.timeout-reversal.json<br>TC-051842 → TD-TC-051842.step1.purchase.json, TD-TC-051842.step2.timeout-reversal.json, TD-TC-051842.step3.timeout-reversal.json<br>TC-051843 → TD-TC-051843.step1.purchase.json, TD-TC-051843.step2.timeout-reversal.json<br>TC-051844 → TD-TC-051844.step1.purchase.json, TD-TC-051844.step2.timeout-reversal.json<br>TC-051845 → TD-TC-051845.step1.purchase.json, TD-TC-051845.step2.timeout-reversal.json<br>TC-051846 → TD-TC-051846.step1.purchase.json, TD-TC-051846.step2.timeout-reversal.json, TD-TC-051846.step3.timeout-reversal.json, TD-TC-051846.step4.timeout-reversal.json<br>TC-051864 → TD-TC-051864.step1.purchase.json, TD-TC-051864.step2.timeout-reversal.json<br>TC-051865 → TD-TC-051865.step1.purchase.json, TD-TC-051865.step2.timeout-reversal.json<br>TC-051869 → TD-TC-051869.step1.purchase.json, TD-TC-051869.step2.timeout-reversal.json<br>TC-051870 → TD-TC-051870.step1.purchase.json, TD-TC-051870.step2.timeout-reversal.json, TD-TC-051870.step3.timeout-reversal.json<br>TC-051871 → TD-TC-051871.step1.purchase.json, TD-TC-051871.step2.timeout-reversal.json<br>TC-051872 → TD-TC-051872.step1.purchase.json, TD-TC-051872.step2.timeout-reversal.json<br>TC-051873 → TD-TC-051873.step1.purchase.json, TD-TC-051873.step2.timeout-reversal.json<br>TC-051874 → TD-TC-051874.step1.purchase.json, TD-TC-051874.step2.timeout-reversal.json, TD-TC-051874.step3.timeout-reversal.json, TD-TC-051874.step4.timeout-reversal.json<br>TC-051892 → TD-TC-051892.step1.purchase.json, TD-TC-051892.step2.timeout-reversal.json<br>TC-051893 → TD-TC-051893.step1.purchase.json, TD-TC-051893.step2.timeout-reversal.json<br>TC-051896 → TD-TC-051896.step1.purchase.json, TD-TC-051896.step2.timeout-reversal.json<br>TC-051897 → TD-TC-051897.step1.purchase.json, TD-TC-051897.step2.timeout-reversal.json, TD-TC-051897.step3.timeout-reversal.json<br>TC-051898 → TD-TC-051898.step1.purchase.json, TD-TC-051898.step2.timeout-reversal.json<br>TC-051899 → TD-TC-051899.step1.purchase.json, TD-TC-051899.step2.timeout-reversal.json<br>TC-051900 → TD-TC-051900.step1.purchase.json, TD-TC-051900.step2.timeout-reversal.json<br>TC-051901 → TD-TC-051901.step1.purchase.json, TD-TC-051901.step2.timeout-reversal.json, TD-TC-051901.step3.timeout-reversal.json, TD-TC-051901.step4.timeout-reversal.json<br>TC-051920 → TD-TC-051920.step1.purchase.json, TD-TC-051920.step2.timeout-reversal.json<br>TC-051921 → TD-TC-051921.step1.purchase.json, TD-TC-051921.step2.timeout-reversal.json<br>TC-051925 → TD-TC-051925.step1.purchase.json, TD-TC-051925.step2.timeout-reversal.json<br>TC-051926 → TD-TC-051926.step1.purchase.json, TD-TC-051926.step2.timeout-reversal.json, TD-TC-051926.step3.timeout-reversal.json<br>TC-051927 → TD-TC-051927.step1.purchase.json, TD-TC-051927.step2.timeout-reversal.json<br>TC-051928 → TD-TC-051928.step1.purchase.json, TD-TC-051928.step2.timeout-reversal.json<br>TC-051929 → TD-TC-051929.step1.purchase.json, TD-TC-051929.step2.timeout-reversal.json<br>TC-051930 → TD-TC-051930.step1.purchase.json, TD-TC-051930.step2.timeout-reversal.json, TD-TC-051930.step3.timeout-reversal.json, TD-TC-051930.step4.timeout-reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '0431' (April 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3104'; the file repeats '0431', which read as YYMM is month '31' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 3104 - YYMM storage format for a debit time-out reversal<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/jeanie_direct_pinless_debit/Jeanie_Direct_PINless_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051709** (BR98_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-051709.step1.purchase.json`, `TD-TC-051709.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-051709.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5560890426874462`**<br>• **Card Discretionary Block Data** = **`0431`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`517091`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-051709.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5560890426874462`**<br>• **Card Discretionary Block Data** = **`0431`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '0431' (April 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3104'; the file repeats '0431', which read as YYMM is month '31' - not a valid month. ❌<br>• **Actual** = `0431` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `3104` - the expiry as YYMM (the original's MMYY `0431` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 3104 - YYMM storage format for a debit time-out reversal<br><br>**Check by hand:** step 2, [TD-TC-051709.step2.timeout-reversal.json line 15](<../../../../30_11_11_full_run/jeanie_direct_pinless_debit/test_data/TD-TC-051709.step2.timeout-reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**19 TCs** (Main)<br>TC-051758 → TD-TC-051758.json<br>TC-051786 → TD-TC-051786.json<br>TC-051791 → TD-TC-051791.json<br>TC-051793 → TD-TC-051793.json<br>TC-051795 → TD-TC-051795.json<br>TC-051823 → TD-TC-051823.json<br>TC-051851 → TD-TC-051851.json<br>TC-051879 → TD-TC-051879.json<br>TC-051906 → TD-TC-051906.json<br>TC-051935 → TD-TC-051935.json<br>TC-051940 → TD-TC-051940.json<br>TC-051944 → TD-TC-051944.json<br>TC-051947 → TD-TC-051947.json<br>TC-051950 → TD-TC-051950.json<br>TC-051953 → TD-TC-051953.json<br>TC-051956 → TD-TC-051956.json<br>TC-051959 → TD-TC-051959.json<br>TC-051962 → TD-TC-051962.json<br>TC-052002 → TD-TC-052002.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-051727.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/jeanie_direct_pinless_debit/Jeanie_Direct_PINless_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051758** (BR98_TS2_TC32)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** Response / oracle check: Purchase/Capture → declined (issuer decline)<br>**File:** `TD-TC-051758.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5115951138436154`**<br>• **Card Discretionary Block Data** = **`320620124045207`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`517581`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-051758.json line 10](<../../../../30_11_11_full_run/jeanie_direct_pinless_debit/test_data/TD-TC-051758.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**6 TCs** (Main)<br>TC-051892 → TD-TC-051892.step1.purchase.json, TD-TC-051892.step2.timeout-reversal.json<br>TC-051893 → TD-TC-051893.step1.purchase.json, TD-TC-051893.step2.timeout-reversal.json<br>TC-051897 → TD-TC-051897.step1.purchase.json, TD-TC-051897.step2.timeout-reversal.json, TD-TC-051897.step3.timeout-reversal.json<br>TC-051898 → TD-TC-051898.step1.purchase.json, TD-TC-051898.step2.timeout-reversal.json<br>TC-051906 → TD-TC-051906.json<br>TC-051959 → TD-TC-051959.json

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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/jeanie_direct_pinless_debit/Jeanie_Direct_PINless_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051892** (BR98_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-051892.step1.purchase.json`, `TD-TC-051892.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-051892.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5563486096029797`**<br>• **Card Discretionary Block Data** = **`1229`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`518921`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-051892.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5563486096029797`**<br>• **Card Discretionary Block Data** = **`1229`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-051892.step1.purchase.json line 27](<../../../../30_11_11_full_run/jeanie_direct_pinless_debit/test_data/TD-TC-051892.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**54 TCs** (Main)<br>TC-051710 → TD-TC-051710.step1.purchase.json, TD-TC-051710.step2.timeout-reversal.json<br>TC-051714 → TD-TC-051714.step1.purchase.json, TD-TC-051714.step2.timeout-reversal.json<br>TC-051715 → TD-TC-051715.step1.purchase.json, TD-TC-051715.step2.timeout-reversal.json, TD-TC-051715.step3.timeout-reversal.json<br>TC-051716 → TD-TC-051716.step1.purchase.json, TD-TC-051716.step2.timeout-reversal.json<br>TC-051717 → TD-TC-051717.step1.purchase.json, TD-TC-051717.step2.timeout-reversal.json<br>TC-051718 → TD-TC-051718.step1.purchase.json, TD-TC-051718.step2.timeout-reversal.json<br>TC-051719 → TD-TC-051719.step1.purchase.json, TD-TC-051719.step2.timeout-reversal.json, TD-TC-051719.step3.timeout-reversal.json, TD-TC-051719.step4.timeout-reversal.json<br>TC-051720 → TD-TC-051720.step1.purchase.json, TD-TC-051720.step2.totals.json<br>TC-051741 → TD-TC-051741.step1.purchase.json, TD-TC-051741.step2.timeout-reversal.json<br>TC-051742 → TD-TC-051742.step1.purchase.json, TD-TC-051742.step2.timeout-reversal.json<br>TC-051747 → TD-TC-051747.step1.purchase.json, TD-TC-051747.step2.timeout-reversal.json<br>TC-051748 → TD-TC-051748.step1.purchase.json, TD-TC-051748.step2.timeout-reversal.json, TD-TC-051748.step3.timeout-reversal.json<br>TC-051749 → TD-TC-051749.step1.purchase.json, TD-TC-051749.step2.timeout-reversal.json<br>TC-051750 → TD-TC-051750.step1.purchase.json, TD-TC-051750.step2.timeout-reversal.json<br>TC-051751 → TD-TC-051751.step1.purchase.json, TD-TC-051751.step2.timeout-reversal.json<br>TC-051752 → TD-TC-051752.step1.purchase.json, TD-TC-051752.step2.timeout-reversal.json, TD-TC-051752.step3.timeout-reversal.json, TD-TC-051752.step4.timeout-reversal.json<br>TC-051753 → TD-TC-051753.step1.purchase.json, TD-TC-051753.step2.totals.json<br>TC-051771 → TD-TC-051771.step1.purchase.json, TD-TC-051771.step2.timeout-reversal.json<br>TC-051772 → TD-TC-051772.step1.purchase.json, TD-TC-051772.step2.timeout-reversal.json<br>TC-051776 → TD-TC-051776.step1.purchase.json, TD-TC-051776.step2.timeout-reversal.json<br>TC-051777 → TD-TC-051777.step1.purchase.json, TD-TC-051777.step2.timeout-reversal.json, TD-TC-051777.step3.timeout-reversal.json<br>TC-051778 → TD-TC-051778.step1.purchase.json, TD-TC-051778.step2.timeout-reversal.json<br>TC-051779 → TD-TC-051779.step1.purchase.json, TD-TC-051779.step2.timeout-reversal.json<br>TC-051780 → TD-TC-051780.step1.purchase.json, TD-TC-051780.step2.timeout-reversal.json<br>TC-051781 → TD-TC-051781.step1.purchase.json, TD-TC-051781.step2.timeout-reversal.json, TD-TC-051781.step3.timeout-reversal.json, TD-TC-051781.step4.timeout-reversal.json<br>TC-051782 → TD-TC-051782.step1.purchase.json, TD-TC-051782.step2.totals.json<br>TC-051808 → TD-TC-051808.step1.purchase.json, TD-TC-051808.step2.timeout-reversal.json<br>TC-051809 → TD-TC-051809.step1.purchase.json, TD-TC-051809.step2.timeout-reversal.json<br>TC-051813 → TD-TC-051813.step1.purchase.json, TD-TC-051813.step2.timeout-reversal.json<br>TC-051814 → TD-TC-051814.step1.purchase.json, TD-TC-051814.step2.timeout-reversal.json, TD-TC-051814.step3.timeout-reversal.json<br>TC-051815 → TD-TC-051815.step1.purchase.json, TD-TC-051815.step2.timeout-reversal.json<br>TC-051816 → TD-TC-051816.step1.purchase.json, TD-TC-051816.step2.timeout-reversal.json<br>TC-051817 → TD-TC-051817.step1.purchase.json, TD-TC-051817.step2.timeout-reversal.json<br>TC-051818 → TD-TC-051818.step1.purchase.json, TD-TC-051818.step2.timeout-reversal.json, TD-TC-051818.step3.timeout-reversal.json, TD-TC-051818.step4.timeout-reversal.json<br>TC-051819 → TD-TC-051819.step1.purchase.json, TD-TC-051819.step2.totals.json<br>TC-051920 → TD-TC-051920.step1.purchase.json, TD-TC-051920.step2.timeout-reversal.json<br>TC-051921 → TD-TC-051921.step1.purchase.json, TD-TC-051921.step2.timeout-reversal.json<br>TC-051925 → TD-TC-051925.step1.purchase.json, TD-TC-051925.step2.timeout-reversal.json<br>TC-051926 → TD-TC-051926.step1.purchase.json, TD-TC-051926.step2.timeout-reversal.json, TD-TC-051926.step3.timeout-reversal.json<br>TC-051927 → TD-TC-051927.step1.purchase.json, TD-TC-051927.step2.timeout-reversal.json<br>TC-051928 → TD-TC-051928.step1.purchase.json, TD-TC-051928.step2.timeout-reversal.json<br>TC-051929 → TD-TC-051929.step1.purchase.json, TD-TC-051929.step2.timeout-reversal.json<br>TC-051930 → TD-TC-051930.step1.purchase.json, TD-TC-051930.step2.timeout-reversal.json, TD-TC-051930.step3.timeout-reversal.json, TD-TC-051930.step4.timeout-reversal.json<br>TC-051931 → TD-TC-051931.step1.purchase.json, TD-TC-051931.step2.totals.json<br>TC-051938 → TD-TC-051938.step1.return.json, TD-TC-051938.step2.totals.json<br>TC-051942 → TD-TC-051942.step1.return.json, TD-TC-051942.step2.totals.json<br>TC-051946 → TD-TC-051946.step1.return.json, TD-TC-051946.step2.totals.json<br>TC-051949 → TD-TC-051949.step1.return.json, TD-TC-051949.step2.totals.json<br>TC-051961 → TD-TC-051961.step1.return.json, TD-TC-051961.step2.totals.json<br>TC-051993 → TD-TC-051993.json<br>TC-051994 → TD-TC-051994.json<br>TC-051995 → TD-TC-051995.json<br>TC-051998 → TD-TC-051998.json<br>TC-051999 → TD-TC-051999.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card read from the chip or stripe, but the card data is only an MMYY expiry)<br>`D-13`

</td>
<td align="left" valign="top">

**Card read from the chip or stripe, but the card data is only an MMYY expiry.**<br><br>**What the checker reports:** '0930' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-051709.<br><br>**Fix:** A value that meets: AN, variable length 51.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=79>)<br>
**ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=80>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/jeanie_direct_pinless_debit/Jeanie_Direct_PINless_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051710** (BR98_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-051710.step1.purchase.json`, `TD-TC-051710.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-051710.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5563683665001757`**<br>• **Card Discretionary Block Data** = **`0930`** ⚠️<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`517101`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-051710.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5563683665001757`**<br>• **Card Discretionary Block Data** = **`0930`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`517101`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0930' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. ⚠️<br>• **Actual** = `0930` ⚠️<br>• **Expected** = `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.<br><br>**Corrected version.** A value that meets: AN, variable length 51.<br><br>**Check by hand:** step 1, [TD-TC-051710.step1.purchase.json line 15](<../../../../30_11_11_full_run/jeanie_direct_pinless_debit/test_data/TD-TC-051710.step1.purchase.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**172 TCs** (Main)<br>TC-051698 → TD-TC-051698.json<br>TC-051699 → TD-TC-051699.json<br>TC-051700 → TD-TC-051700.json<br>TC-051701 → TD-TC-051701.json<br>TC-051702 → TD-TC-051702.json<br>TC-051703 → TD-TC-051703.json<br>TC-051704 → TD-TC-051704.json<br>TC-051705 → TD-TC-051705.json<br>TC-051706 → TD-TC-051706.json<br>TC-051707 → TD-TC-051707.json<br>TC-051708 → TD-TC-051708.json<br>TC-051711 → TD-TC-051711.json<br>TC-051712 → TD-TC-051712.json<br>TC-051713 → TD-TC-051713.json<br>TC-051721 → TD-TC-051721.json<br>TC-051722 → TD-TC-051722.json<br>TC-051723 → TD-TC-051723.json<br>TC-051724 → TD-TC-051724.json<br>TC-051725 → TD-TC-051725.json<br>TC-051726 → TD-TC-051726.json<br>TC-051728 → TD-TC-051728.json<br>TC-051729 → TD-TC-051729.json<br>TC-051730 → TD-TC-051730.json<br>TC-051731 → TD-TC-051731.json<br>TC-051732 → TD-TC-051732.json<br>TC-051733 → TD-TC-051733.json<br>TC-051734 → TD-TC-051734.json<br>TC-051735 → TD-TC-051735.json<br>TC-051736 → TD-TC-051736.json<br>TC-051737 → TD-TC-051737.json<br>TC-051738 → TD-TC-051738.json<br>TC-051739 → TD-TC-051739.json<br>TC-051740 → TD-TC-051740.json<br>TC-051743 → TD-TC-051743.json<br>TC-051744 → TD-TC-051744.json<br>TC-051745 → TD-TC-051745.json<br>TC-051746 → TD-TC-051746.json<br>TC-051754 → TD-TC-051754.json<br>TC-051755 → TD-TC-051755.json<br>TC-051756 → TD-TC-051756.json<br>TC-051757 → TD-TC-051757.json<br>TC-051759 → TD-TC-051759.json<br>TC-051760 → TD-TC-051760.json<br>TC-051762 → TD-TC-051762.json<br>TC-051763 → TD-TC-051763.json<br>TC-051764 → TD-TC-051764.json<br>TC-051765 → TD-TC-051765.json<br>TC-051767 → TD-TC-051767.json<br>TC-051768 → TD-TC-051768.json<br>TC-051769 → TD-TC-051769.json<br>TC-051770 → TD-TC-051770.json<br>TC-051773 → TD-TC-051773.json<br>TC-051775 → TD-TC-051775.json<br>TC-051783 → TD-TC-051783.json<br>TC-051784 → TD-TC-051784.json<br>TC-051785 → TD-TC-051785.json<br>TC-051788 → TD-TC-051788.json<br>TC-051789 → TD-TC-051789.json<br>TC-051790 → TD-TC-051790.json<br>TC-051792 → TD-TC-051792.json<br>TC-051794 → TD-TC-051794.json<br>TC-051796 → TD-TC-051796.json<br>TC-051797 → TD-TC-051797.json<br>TC-051799 → TD-TC-051799.json<br>TC-051800 → TD-TC-051800.json<br>TC-051801 → TD-TC-051801.json<br>TC-051802 → TD-TC-051802.json<br>TC-051804 → TD-TC-051804.json<br>TC-051805 → TD-TC-051805.json<br>TC-051806 → TD-TC-051806.json<br>TC-051807 → TD-TC-051807.json<br>TC-051810 → TD-TC-051810.json<br>TC-051812 → TD-TC-051812.json<br>TC-051820 → TD-TC-051820.json<br>TC-051821 → TD-TC-051821.json<br>TC-051822 → TD-TC-051822.json<br>TC-051825 → TD-TC-051825.json<br>TC-051827 → TD-TC-051827.json<br>TC-051828 → TD-TC-051828.json<br>TC-051829 → TD-TC-051829.json<br>TC-051830 → TD-TC-051830.json<br>TC-051832 → TD-TC-051832.json<br>TC-051833 → TD-TC-051833.json<br>TC-051834 → TD-TC-051834.json<br>TC-051835 → TD-TC-051835.json<br>TC-051838 → TD-TC-051838.json<br>TC-051840 → TD-TC-051840.json<br>TC-051848 → TD-TC-051848.json<br>TC-051849 → TD-TC-051849.json<br>TC-051850 → TD-TC-051850.json<br>TC-051853 → TD-TC-051853.json<br>TC-051855 → TD-TC-051855.json<br>TC-051856 → TD-TC-051856.json<br>TC-051857 → TD-TC-051857.json<br>TC-051858 → TD-TC-051858.json<br>TC-051860 → TD-TC-051860.json<br>TC-051861 → TD-TC-051861.json<br>TC-051862 → TD-TC-051862.json<br>TC-051863 → TD-TC-051863.json<br>TC-051866 → TD-TC-051866.json<br>TC-051868 → TD-TC-051868.json<br>TC-051876 → TD-TC-051876.json<br>TC-051877 → TD-TC-051877.json<br>TC-051878 → TD-TC-051878.json<br>TC-051881 → TD-TC-051881.json<br>TC-051883 → TD-TC-051883.json<br>TC-051884 → TD-TC-051884.json<br>TC-051885 → TD-TC-051885.json<br>TC-051886 → TD-TC-051886.json<br>TC-051888 → TD-TC-051888.json<br>TC-051889 → TD-TC-051889.json<br>TC-051890 → TD-TC-051890.json<br>TC-051891 → TD-TC-051891.json<br>TC-051894 → TD-TC-051894.json<br>TC-051895 → TD-TC-051895.json<br>TC-051903 → TD-TC-051903.json<br>TC-051904 → TD-TC-051904.json<br>TC-051908 → TD-TC-051908.json<br>TC-051909 → TD-TC-051909.json<br>TC-051911 → TD-TC-051911.json<br>TC-051912 → TD-TC-051912.json<br>TC-051913 → TD-TC-051913.json<br>TC-051914 → TD-TC-051914.json<br>TC-051916 → TD-TC-051916.json<br>TC-051917 → TD-TC-051917.json<br>TC-051918 → TD-TC-051918.json<br>TC-051919 → TD-TC-051919.json<br>TC-051922 → TD-TC-051922.json<br>TC-051924 → TD-TC-051924.json<br>TC-051932 → TD-TC-051932.json<br>TC-051933 → TD-TC-051933.json<br>TC-051934 → TD-TC-051934.json<br>TC-051937 → TD-TC-051937.json<br>TC-051939 → TD-TC-051939.json<br>TC-051941 → TD-TC-051941.json<br>TC-051943 → TD-TC-051943.json<br>TC-051945 → TD-TC-051945.json<br>TC-051948 → TD-TC-051948.json<br>TC-051951 → TD-TC-051951.json<br>TC-051954 → TD-TC-051954.json<br>TC-051957 → TD-TC-051957.json<br>TC-051960 → TD-TC-051960.json<br>TC-051963 → TD-TC-051963.json<br>TC-051964 → TD-TC-051964.json<br>TC-051965 → TD-TC-051965.json<br>TC-051966 → TD-TC-051966.json<br>TC-051967 → TD-TC-051967.json<br>TC-051968 → TD-TC-051968.json<br>TC-051969 → TD-TC-051969.json<br>TC-051970 → TD-TC-051970.json<br>TC-051971 → TD-TC-051971.json<br>TC-051972 → TD-TC-051972.json<br>TC-051973 → TD-TC-051973.json<br>TC-051974 → TD-TC-051974.json<br>TC-051975 → TD-TC-051975.json<br>TC-051976 → TD-TC-051976.json<br>TC-051977 → TD-TC-051977.json<br>TC-051978 → TD-TC-051978.json<br>TC-051979 → TD-TC-051979.json<br>TC-051980 → TD-TC-051980.json<br>TC-051981 → TD-TC-051981.json<br>TC-051982 → TD-TC-051982.json<br>TC-051983 → TD-TC-051983.json<br>TC-051984 → TD-TC-051984.json<br>TC-051985 → TD-TC-051985.json<br>TC-051986 → TD-TC-051986.json<br>TC-051987 → TD-TC-051987.json<br>TC-051988 → TD-TC-051988.json<br>TC-051989 → TD-TC-051989.json<br>TC-051990 → TD-TC-051990.json<br>TC-051991 → TD-TC-051991.json<br>TC-051992 → TD-TC-051992.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-051697.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/jeanie_direct_pinless_debit/Jeanie_Direct_PINless_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051698** (BR98_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-051698.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5569922890700047`**<br>• **Card Discretionary Block Data** = **`27032019651444444912`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`516981`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-051698.json line 10](<../../../../30_11_11_full_run/jeanie_direct_pinless_debit/test_data/TD-TC-051698.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**21 TCs** (Main)<br>TC-051881 → TD-TC-051881.json<br>TC-051883 → TD-TC-051883.json<br>TC-051884 → TD-TC-051884.json<br>TC-051885 → TD-TC-051885.json<br>TC-051886 → TD-TC-051886.json<br>TC-051888 → TD-TC-051888.json<br>TC-051889 → TD-TC-051889.json<br>TC-051890 → TD-TC-051890.json<br>TC-051891 → TD-TC-051891.json<br>TC-051894 → TD-TC-051894.json<br>TC-051895 → TD-TC-051895.json<br>TC-051896 → TD-TC-051896.step1.purchase.json, TD-TC-051896.step2.timeout-reversal.json<br>TC-051899 → TD-TC-051899.step1.purchase.json, TD-TC-051899.step2.timeout-reversal.json<br>TC-051900 → TD-TC-051900.step1.purchase.json, TD-TC-051900.step2.timeout-reversal.json<br>TC-051901 → TD-TC-051901.step1.purchase.json, TD-TC-051901.step2.timeout-reversal.json, TD-TC-051901.step3.timeout-reversal.json, TD-TC-051901.step4.timeout-reversal.json<br>TC-051902 → TD-TC-051902.step1.purchase.json, TD-TC-051902.step2.totals.json<br>TC-051903 → TD-TC-051903.json<br>TC-051904 → TD-TC-051904.json<br>TC-051908 → TD-TC-051908.json<br>TC-051957 → TD-TC-051957.json<br>TC-051958 → TD-TC-051958.step1.return.json, TD-TC-051958.step2.totals.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/jeanie_direct_pinless_debit/Jeanie_Direct_PINless_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051881** (BR98_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-051881.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5532372733240674`**<br>• **Card Discretionary Block Data** = **`1127`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`518811`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-051881.json line 58](<../../../../30_11_11_full_run/jeanie_direct_pinless_debit/test_data/TD-TC-051881.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-051792 → TD-TC-051792.json<br>TC-051794 → TD-TC-051794.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/jeanie_direct_pinless_debit/Jeanie_Direct_PINless_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051792** (BR98_TS3_TC29)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-051792.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5564398257885512`**<br>• **Card Discretionary Block Data** = **`2902`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`517921`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a reversal. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-051792.json line 23](<../../../../30_11_11_full_run/jeanie_direct_pinless_debit/test_data/TD-TC-051792.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-051710 → TD-TC-051710.step1.purchase.json, TD-TC-051710.step2.timeout-reversal.json

</td>
<td align="left" valign="top">

**Test design / labelling defect**<br>('Different terminal' negative tests use a terminal BUYPASS does not know)<br>`C-07`

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ❌ confirmed for this example (medium confidence).<br><br>**Fix:** a second real Terminal Identifier of the same merchant assigned by BUYPASS<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "The Terminal Identifier must be assigned by and set up at BUYPASS." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br>
**ATL105 2026-3, PDF p.38** (printed 2-5), Section 2.3.1 Time-out by Customer's Host/Controller/POS System: "A TOR must be sent from the same device as the original financial transaction request that resulted in the TOR." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=38>)<br>
**ATL105 2026-3, PDF p.410** (printed 13-77): definition of Element 102 Terminal Identifier (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br>
**Compendium p.75**: Element 102 Terminal Identifier, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=75>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/jeanie_direct_pinless_debit/Jeanie_Direct_PINless_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051710** (BR98_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-051710.step1.purchase.json`, `TD-TC-051710.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-051710.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5563683665001757`**<br>• **Card Discretionary Block Data** = **`0930`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`517101`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-051710.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`** ❌<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5563683665001757`**<br>• **Card Discretionary Block Data** = **`0930`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`517101`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ❌<br>• **Actual** = `JX41894821002` ❌<br>• **Expected** = Use a second real terminal of the same merchant.<br><br>**Corrected version.** a second real Terminal Identifier of the same merchant assigned by BUYPASS<br><br>**Check by hand:** step 2, [TD-TC-051710.step2.timeout-reversal.json line 9](<../../../../30_11_11_full_run/jeanie_direct_pinless_debit/test_data/TD-TC-051710.step2.timeout-reversal.json#L9>) → Standard Message Data Segment (Segment 100) → `TerminalIdentifier` - this is Element 102 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**67 TCs** (Main)<br>TC-051714 → TD-TC-051714.step1.purchase.json, TD-TC-051714.step2.timeout-reversal.json<br>TC-051715 → TD-TC-051715.step1.purchase.json, TD-TC-051715.step2.timeout-reversal.json, TD-TC-051715.step3.timeout-reversal.json<br>TC-051717 → TD-TC-051717.step1.purchase.json, TD-TC-051717.step2.timeout-reversal.json<br>TC-051718 → TD-TC-051718.step1.purchase.json, TD-TC-051718.step2.timeout-reversal.json<br>TC-051719 → TD-TC-051719.step1.purchase.json, TD-TC-051719.step2.timeout-reversal.json, TD-TC-051719.step3.timeout-reversal.json, TD-TC-051719.step4.timeout-reversal.json<br>TC-051747 → TD-TC-051747.step1.purchase.json, TD-TC-051747.step2.timeout-reversal.json<br>TC-051748 → TD-TC-051748.step1.purchase.json, TD-TC-051748.step2.timeout-reversal.json, TD-TC-051748.step3.timeout-reversal.json<br>TC-051750 → TD-TC-051750.step1.purchase.json, TD-TC-051750.step2.timeout-reversal.json<br>TC-051751 → TD-TC-051751.step1.purchase.json, TD-TC-051751.step2.timeout-reversal.json<br>TC-051752 → TD-TC-051752.step1.purchase.json, TD-TC-051752.step2.timeout-reversal.json, TD-TC-051752.step3.timeout-reversal.json, TD-TC-051752.step4.timeout-reversal.json<br>TC-051776 → TD-TC-051776.step1.purchase.json, TD-TC-051776.step2.timeout-reversal.json<br>TC-051777 → TD-TC-051777.step1.purchase.json, TD-TC-051777.step2.timeout-reversal.json, TD-TC-051777.step3.timeout-reversal.json<br>TC-051779 → TD-TC-051779.step1.purchase.json, TD-TC-051779.step2.timeout-reversal.json<br>TC-051780 → TD-TC-051780.step1.purchase.json, TD-TC-051780.step2.timeout-reversal.json<br>TC-051781 → TD-TC-051781.step1.purchase.json, TD-TC-051781.step2.timeout-reversal.json, TD-TC-051781.step3.timeout-reversal.json, TD-TC-051781.step4.timeout-reversal.json<br>TC-051794 → TD-TC-051794.json<br>TC-051796 → TD-TC-051796.json<br>TC-051813 → TD-TC-051813.step1.purchase.json, TD-TC-051813.step2.timeout-reversal.json<br>TC-051814 → TD-TC-051814.step1.purchase.json, TD-TC-051814.step2.timeout-reversal.json, TD-TC-051814.step3.timeout-reversal.json<br>TC-051816 → TD-TC-051816.step1.purchase.json, TD-TC-051816.step2.timeout-reversal.json<br>TC-051817 → TD-TC-051817.step1.purchase.json, TD-TC-051817.step2.timeout-reversal.json<br>TC-051818 → TD-TC-051818.step1.purchase.json, TD-TC-051818.step2.timeout-reversal.json, TD-TC-051818.step3.timeout-reversal.json, TD-TC-051818.step4.timeout-reversal.json<br>TC-051841 → TD-TC-051841.step1.purchase.json, TD-TC-051841.step2.timeout-reversal.json<br>TC-051842 → TD-TC-051842.step1.purchase.json, TD-TC-051842.step2.timeout-reversal.json, TD-TC-051842.step3.timeout-reversal.json<br>TC-051844 → TD-TC-051844.step1.purchase.json, TD-TC-051844.step2.timeout-reversal.json<br>TC-051845 → TD-TC-051845.step1.purchase.json, TD-TC-051845.step2.timeout-reversal.json<br>TC-051846 → TD-TC-051846.step1.purchase.json, TD-TC-051846.step2.timeout-reversal.json, TD-TC-051846.step3.timeout-reversal.json, TD-TC-051846.step4.timeout-reversal.json<br>TC-051869 → TD-TC-051869.step1.purchase.json, TD-TC-051869.step2.timeout-reversal.json<br>TC-051870 → TD-TC-051870.step1.purchase.json, TD-TC-051870.step2.timeout-reversal.json, TD-TC-051870.step3.timeout-reversal.json<br>TC-051872 → TD-TC-051872.step1.purchase.json, TD-TC-051872.step2.timeout-reversal.json<br>TC-051873 → TD-TC-051873.step1.purchase.json, TD-TC-051873.step2.timeout-reversal.json<br>TC-051874 → TD-TC-051874.step1.purchase.json, TD-TC-051874.step2.timeout-reversal.json, TD-TC-051874.step3.timeout-reversal.json, TD-TC-051874.step4.timeout-reversal.json<br>TC-051896 → TD-TC-051896.step1.purchase.json, TD-TC-051896.step2.timeout-reversal.json<br>TC-051897 → TD-TC-051897.step1.purchase.json, TD-TC-051897.step2.timeout-reversal.json, TD-TC-051897.step3.timeout-reversal.json<br>TC-051899 → TD-TC-051899.step1.purchase.json, TD-TC-051899.step2.timeout-reversal.json<br>TC-051900 → TD-TC-051900.step1.purchase.json, TD-TC-051900.step2.timeout-reversal.json<br>TC-051901 → TD-TC-051901.step1.purchase.json, TD-TC-051901.step2.timeout-reversal.json, TD-TC-051901.step3.timeout-reversal.json, TD-TC-051901.step4.timeout-reversal.json<br>TC-051925 → TD-TC-051925.step1.purchase.json, TD-TC-051925.step2.timeout-reversal.json<br>TC-051926 → TD-TC-051926.step1.purchase.json, TD-TC-051926.step2.timeout-reversal.json, TD-TC-051926.step3.timeout-reversal.json<br>TC-051928 → TD-TC-051928.step1.purchase.json, TD-TC-051928.step2.timeout-reversal.json<br>TC-051929 → TD-TC-051929.step1.purchase.json, TD-TC-051929.step2.timeout-reversal.json<br>TC-051930 → TD-TC-051930.step1.purchase.json, TD-TC-051930.step2.timeout-reversal.json, TD-TC-051930.step3.timeout-reversal.json, TD-TC-051930.step4.timeout-reversal.json<br>TC-051937 → TD-TC-051937.json<br>TC-051938 → TD-TC-051938.step1.return.json, TD-TC-051938.step2.totals.json<br>TC-051939 → TD-TC-051939.json<br>TC-051941 → TD-TC-051941.json<br>TC-051942 → TD-TC-051942.step1.return.json, TD-TC-051942.step2.totals.json<br>TC-051943 → TD-TC-051943.json<br>TC-051945 → TD-TC-051945.json<br>TC-051946 → TD-TC-051946.step1.return.json, TD-TC-051946.step2.totals.json<br>TC-051948 → TD-TC-051948.json<br>TC-051949 → TD-TC-051949.step1.return.json, TD-TC-051949.step2.totals.json<br>TC-051951 → TD-TC-051951.json<br>TC-051952 → TD-TC-051952.step1.return.json, TD-TC-051952.step2.totals.json<br>TC-051954 → TD-TC-051954.json<br>TC-051955 → TD-TC-051955.step1.return.json, TD-TC-051955.step2.totals.json<br>TC-051957 → TD-TC-051957.json<br>TC-051958 → TD-TC-051958.step1.return.json, TD-TC-051958.step2.totals.json<br>TC-051960 → TD-TC-051960.json<br>TC-051961 → TD-TC-051961.step1.return.json, TD-TC-051961.step2.totals.json<br>TC-051979 → TD-TC-051979.json<br>TC-051980 → TD-TC-051980.json<br>TC-051981 → TD-TC-051981.json<br>TC-051982 → TD-TC-051982.json<br>TC-051983 → TD-TC-051983.json<br>TC-051984 → TD-TC-051984.json<br>TC-051985 → TD-TC-051985.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-051792.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/jeanie_direct_pinless_debit/Jeanie_Direct_PINless_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051714** (BR98_TS1_TC20)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]"*<br>**Goal:** Valid flow: Purchase/Capture → Time-out Reversal<br>**File:** `TD-TC-051714.step1.purchase.json`, `TD-TC-051714.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-051714.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5568281770492378`**<br>• **Card Discretionary Block Data** = **`1230`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`517141`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-051714.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5568281770492378`**<br>• **Card Discretionary Block Data** = **`1230`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`517141`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 18](<../../../../30_11_11_full_run/jeanie_direct_pinless_debit/test_cases/test_cases.jsonl#L18>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**31 TCs** (Main)<br>TC-051698 → TD-TC-051698.json<br>TC-051704 → TD-TC-051704.json<br>TC-051705 → TD-TC-051705.json<br>TC-051711 → TD-TC-051711.json<br>TC-051730 → TD-TC-051730.json<br>TC-051736 → TD-TC-051736.json<br>TC-051737 → TD-TC-051737.json<br>TC-051743 → TD-TC-051743.json<br>TC-051760 → TD-TC-051760.json<br>TC-051767 → TD-TC-051767.json<br>TC-051773 → TD-TC-051773.json<br>TC-051797 → TD-TC-051797.json<br>TC-051804 → TD-TC-051804.json<br>TC-051810 → TD-TC-051810.json<br>TC-051825 → TD-TC-051825.json<br>TC-051832 → TD-TC-051832.json<br>TC-051838 → TD-TC-051838.json<br>TC-051853 → TD-TC-051853.json<br>TC-051860 → TD-TC-051860.json<br>TC-051866 → TD-TC-051866.json<br>TC-051881 → TD-TC-051881.json<br>TC-051888 → TD-TC-051888.json<br>TC-051894 → TD-TC-051894.json<br>TC-051909 → TD-TC-051909.json<br>TC-051916 → TD-TC-051916.json<br>TC-051922 → TD-TC-051922.json<br>TC-051993 → TD-TC-051993.json<br>TC-051994 → TD-TC-051994.json<br>TC-051995 → TD-TC-051995.json<br>TC-051998 → TD-TC-051998.json<br>TC-051999 → TD-TC-051999.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/jeanie_direct_pinless_debit/Jeanie_Direct_PINless_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051698** (BR98_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-051698.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5569922890700047`**<br>• **Card Discretionary Block Data** = **`27032019651444444912`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`516981`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/jeanie_direct_pinless_debit/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-052002 → TD-TC-052002.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/jeanie_direct_pinless_debit/Jeanie_Direct_PINless_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052002** (BR98_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-052002.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5568723767769243`**<br>• **Card Discretionary Block Data** = **`30032013928544213112`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`520021`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 279](<../../../../30_11_11_full_run/jeanie_direct_pinless_debit/test_cases/test_cases.jsonl#L279>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-051881`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information → Table 034.**<br><br>Worklist main A8 (30-11): opened TD files of TC-051881/051883/051884; ADDINFO-RULE-046 is about data returned in the response (K-table), which request test data cannot certify.<br><br>**Action:** rule governs what BUYPASS returns in the response<br><br>**Recorded review:** `bf807843`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/jeanie_direct_pinless_debit/Jeanie_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051881** (BR98_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-051881.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 034`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only, no I-049/18); no response data in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): opened TD files of TC-051881/051883/051884; ADDINFO-RULE-046 is about data returned in the response (K-table), which request test data cannot certify. ⚠️<br><br>**Step 4: Action.** rule governs what BUYPASS returns in the response

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-051881`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information → Table 038.**<br><br>Worklist main A9 (30-11): opened TD files of TC-051881/051883/051884; ADDINFO-RULE-051 is about data returned in the response (K-table), which request test data cannot certify.<br><br>**Action:** rule governs what BUYPASS returns in the response<br><br>**Recorded review:** `b93eca19`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/jeanie_direct_pinless_debit/Jeanie_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051881** (BR98_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-051881.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 038`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only, no I-049/22); no response data in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): opened TD files of TC-051881/051883/051884; ADDINFO-RULE-051 is about data returned in the response (K-table), which request test data cannot certify. ⚠️<br><br>**Step 4: Action.** rule governs what BUYPASS returns in the response

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-051881`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information → Table 039.**<br><br>Worklist main A10 (30-11): opened TD files of TC-051881/051883/051884; ADDINFO-RULE-058 is about data returned in the response (K-table), which request test data cannot certify.<br><br>**Action:** rule governs what BUYPASS returns in the response<br><br>**Recorded review:** `65a4aee7`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/jeanie_direct_pinless_debit/Jeanie_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051881** (BR98_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-051881.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 039`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only, no I-049/26); no response data in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): opened TD files of TC-051881/051883/051884; ADDINFO-RULE-058 is about data returned in the response (K-table), which request test data cannot certify. ⚠️<br><br>**Step 4: Action.** rule governs what BUYPASS returns in the response

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-051881`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information → Table 044.**<br><br>Worklist main A11 (30-11): opened TD files of TC-051881/051883/051884; ADDINFO-RULE-060 is about data returned in the response (K-table), which request test data cannot certify.<br><br>**Action:** rule governs what BUYPASS returns in the response<br><br>**Recorded review:** `7755335f`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/jeanie_direct_pinless_debit/Jeanie_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051881** (BR98_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-051881.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 044`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only, no I-049/25); no response data in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): opened TD files of TC-051881/051883/051884; ADDINFO-RULE-060 is about data returned in the response (K-table), which request test data cannot certify. ⚠️<br><br>**Step 4: Action.** rule governs what BUYPASS returns in the response

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-051881`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information → Table 045.**<br><br>Worklist main A12 (30-11): opened TD files of TC-051881/051883/051884; ADDINFO-RULE-061 is about data returned in the response (K-table), which request test data cannot certify.<br><br>**Action:** rule governs what BUYPASS returns in the response<br><br>**Recorded review:** `b21846f3`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/jeanie_direct_pinless_debit/Jeanie_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051881** (BR98_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-051881.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 045`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only, no I-049/27); no response data in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): opened TD files of TC-051881/051883/051884; ADDINFO-RULE-061 is about data returned in the response (K-table), which request test data cannot certify. ⚠️<br><br>**Step 4: Action.** rule governs what BUYPASS returns in the response

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-051881`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information → Table 046.**<br><br>Worklist main A13 (30-11): opened TD files of TC-051881/051883/051884; ADDINFO-RULE-062 is about data returned in the response (K-table), which request test data cannot certify.<br><br>**Action:** rule governs what BUYPASS returns in the response<br><br>**Recorded review:** `0aec32ed`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/jeanie_direct_pinless_debit/Jeanie_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051881** (BR98_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-051881.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 046`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only, no I-049/28); no response data in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): opened TD files of TC-051881/051883/051884; ADDINFO-RULE-062 is about data returned in the response (K-table), which request test data cannot certify. ⚠️<br><br>**Step 4: Action.** rule governs what BUYPASS returns in the response

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-051881`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information → Table 047.**<br><br>Worklist main A14 (30-11): opened TD files of TC-051881/051883/051884; ADDINFO-RULE-063 is about data returned in the response (K-table), which request test data cannot certify.<br><br>**Action:** rule governs what BUYPASS returns in the response<br><br>**Recorded review:** `290cf0c4`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/jeanie_direct_pinless_debit/Jeanie_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051881** (BR98_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-051881.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 047`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only, no I-049/30); no response data in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A14 (30-11): opened TD files of TC-051881/051883/051884; ADDINFO-RULE-063 is about data returned in the response (K-table), which request test data cannot certify. ⚠️<br><br>**Step 4: Action.** rule governs what BUYPASS returns in the response

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-051727`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened TD-TC-051727.json, Appendix E (001 = BUYPASS fleet, 011-013 debit, 020 credit) and section 10.3 (PINless POS Debit); 001 looks wrong for Jeanie Direct Debit but the spec does not name the card type to use, so the validator's Credit expectation cannot be confirmed.<br><br>**Action:** validator wants 020 (Credit); Appendix E has no PINless-debit-specific card type<br><br>**Recorded review:** `b155de8a`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/jeanie_direct_pinless_debit/Jeanie_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051727** (BR98_TS1_TC33)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** Response / oracle check: Purchase/Capture → declined (issuer decline)<br>**File:** `TD-TC-051727.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0001 (Card Type 001 BUYPASS fleet); other TCs of the run use 020` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TD-TC-051727.json, Appendix E (001 = BUYPASS fleet, 011-013 debit, 020 credit) and section 10.3 (PINless POS Debit); 001 looks wrong for Jeanie Direct Debit but the spec does not name the card type to use, so the validator's Credit expectation cannot be confirmed. ⚠️<br><br>**Step 4: Action.** validator wants 020 (Credit); Appendix E has no PINless-debit-specific card type

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-051709`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '='.**<br><br>Worklist main C3 (30-11): opened TD-TC-051709 step 1 and its sidecar (AccountNumber stand-in only); precedent G-14 keeps expiry-only card data on chip/stripe tests as an SME point.<br><br>**Action:** data read from the card, not an MMYY expiry only<br><br>**Recorded review:** `03789ecd`; **NEEDS_SME**; confidence `low`; rules read: ELEM-A-RULE-010<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/jeanie_direct_pinless_debit/Jeanie_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051709** (BR98_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-051709.step1.purchase.json`, `TD-TC-051709.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 1 purchase → Segment 100 → Card Discretionary Block Data`<br><br>**Step 2: What the test data sends / setup.** `0431 with Table 005 entry mode 051 (contact chip)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): opened TD-TC-051709 step 1 and its sidecar (AccountNumber stand-in only); precedent G-14 keeps expiry-only card data on chip/stripe tests as an SME point. ⚠️<br><br>**Step 4: Action.** data read from the card, not an MMYY expiry only

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-051697`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): opened TD-TC-051697.json and Appendix E; a fleet card type on a Jeanie Direct Debit BR is doubtful, but ATL105 does not state which card type a PINless debit uses, so neither 001 nor the validator's 020 can be confirmed.<br><br>**Action:** validator wants 020 (Credit)<br><br>**Recorded review:** `322fecd9`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/jeanie_direct_pinless_debit/Jeanie_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051697** (BR98_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-051697.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0001 (Card Type 001 BUYPASS fleet) with Segments 101/102` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TD-TC-051697.json and Appendix E; a fleet card type on a Jeanie Direct Debit BR is doubtful, but ATL105 does not state which card type a PINless debit uses, so neither 001 nor the validator's 020 can be confirmed. ⚠️<br><br>**Step 4: Action.** validator wants 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-051792`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened TD-TC-051792.json and its test case; several codes are accepted without a stated host setup (precedent G-14), and 10.3.2 does not list Purchase Reversal for PINless debit.<br><br>**Action:** one stated Response Code<br><br>**Recorded review:** `4cfe9412`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/jeanie_direct_pinless_debit/Jeanie_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051792** (BR98_TS3_TC29)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-051792.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2 (value null) for a Purchase Reversal 'support to confirm'` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TD-TC-051792.json and its test case; several codes are accepted without a stated host setup (precedent G-14), and 10.3.2 does not list Purchase Reversal for PINless debit. ⚠️<br><br>**Step 4: Action.** one stated Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-051881`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TD-TC-051881.json (T005=101); ELEM-A-RULE-036 (keyed MMYY) and the YYMM storage format do not decide entry mode 10.<br><br>**Action:** MMYY or YYMM - not stated for stored credentials<br><br>**Recorded review:** `c4f4f2a6`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/jeanie_direct_pinless_debit/Jeanie_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051881** (BR98_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-051881.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Card Discretionary Block Data (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `1127` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TD-TC-051881.json (T005=101); ELEM-A-RULE-036 (keyed MMYY) and the YYMM storage format do not decide entry mode 10. ⚠️<br><br>**Step 4: Action.** MMYY or YYMM - not stated for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-051938`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C9 (30-11): opened both TD files and the totals sidecar (declares the totals awaiting, 'its representation is not stated'); the spec does not decide how a negative net is sent.<br><br>**Action:** negative net amount - sign not defined in ATL105<br><br>**Recorded review:** `0568cb3a`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/jeanie_direct_pinless_debit/Jeanie_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051938** (BR98_TS9_TC3)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-051938.step1.return.json`, `TD-TC-051938.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Totals Request → Segment 105 Card Type Total Amount`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000 after a Merchandise Return of 1500` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened both TD files and the totals sidecar (declares the totals awaiting, 'its representation is not stated'); the spec does not decide how a negative net is sent. ⚠️<br><br>**Step 4: Action.** negative net amount - sign not defined in ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-051742 → TD-TC-051742.step1.purchase.json, TD-TC-051742.step2.timeout-reversal.json<br>TC-051772 → TD-TC-051772.step1.purchase.json, TD-TC-051772.step2.timeout-reversal.json<br>TC-051809 → TD-TC-051809.step1.purchase.json, TD-TC-051809.step2.timeout-reversal.json<br>TC-051837 → TD-TC-051837.step1.purchase.json, TD-TC-051837.step2.timeout-reversal.json<br>TC-051865 → TD-TC-051865.step1.purchase.json, TD-TC-051865.step2.timeout-reversal.json<br>TC-051893 → TD-TC-051893.step1.purchase.json, TD-TC-051893.step2.timeout-reversal.json<br>TC-051921 → TD-TC-051921.step1.purchase.json, TD-TC-051921.step2.timeout-reversal.json<br>TC-052001 → TD-TC-052001.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/jeanie_direct_pinless_debit/Jeanie_Direct_PINless_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051742** (BR98_TS2_TC16)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-051742.step1.purchase.json`, `TD-TC-051742.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-051742.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-051793`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TD-TC-051793.json and ATL105 section 10.3.2 (PINless POS Debit supports only Purchase, Merchandise Return\\Refund and Time-out Reversal); the premise is grounded in ATL105, the credit card list does not apply.<br><br>**Conclusion:** validator: Mail/Phone Reversal is supported (cites 10.1.2 credit list)<br><br>**Recorded review:** `fee80dcd`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/jeanie_direct_pinless_debit/Jeanie_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051793** (BR98_TS3_TC30)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Jeanie Direct PINless POS Debit card (transaction not supported) → declined<br>**File:** `TD-TC-051793.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective (Mail/Phone Reversal not supported)`<br><br>**Step 2: What the test data sends / setup.** `Prompt Code C001, Mail/Phone Reversal on a PINless POS Debit card, expected decline` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TD-TC-051793.json and ATL105 section 10.3.2 (PINless POS Debit supports only Purchase, Merchandise Return\\Refund and Time-out Reversal); the premise is grounded in ATL105, the credit card list does not apply.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator: Mail/Phone Reversal is supported (cites 10.1.2 credit list)

</td>
</tr>
</tbody>
</table>
