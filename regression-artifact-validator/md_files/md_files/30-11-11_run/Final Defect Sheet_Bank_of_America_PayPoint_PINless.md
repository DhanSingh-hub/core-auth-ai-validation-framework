# Run Set 30-11-2026: Defect Sheet (Bank of America PayPoint PINless, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/bank_of_america_paypoint_pinless_debit/test_cases/test_cases.jsonl>) (279 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/bank_of_america_paypoint_pinless_debit/test_data>) (383 files)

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

**Main:** `atl105-full-generated-0187a74596`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `bank_of_america_paypoint_pinless_debit:main:20261130-222031-1943f8` (status `finalized`)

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

**Main:** [Bank_of_America_PayPoint_PINless_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Demo_Sheet.md>) · easy-read: [Bank_of_America_PayPoint_PINless_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Sheet_Easy_Read.md>)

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

11-39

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

40-41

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (28 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

11-39

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (2 results)

</td>
<td align="left" valign="top">

40-41

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

18 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 5 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `bank_of_america_paypoint_pinless_debit@20261130-222031-1943f8`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**64 TCs** (Main)<br>TC-029713 → TD-TC-029713.step1.purchase.json, TD-TC-029713.step2.timeout-reversal.json<br>TC-029714 → TD-TC-029714.step1.purchase.json, TD-TC-029714.step2.timeout-reversal.json<br>TC-029718 → TD-TC-029718.step1.purchase.json, TD-TC-029718.step2.timeout-reversal.json<br>TC-029719 → TD-TC-029719.step1.purchase.json, TD-TC-029719.step2.timeout-reversal.json, TD-TC-029719.step3.timeout-reversal.json<br>TC-029720 → TD-TC-029720.step1.purchase.json, TD-TC-029720.step2.timeout-reversal.json<br>TC-029721 → TD-TC-029721.step1.purchase.json, TD-TC-029721.step2.timeout-reversal.json<br>TC-029722 → TD-TC-029722.step1.purchase.json, TD-TC-029722.step2.timeout-reversal.json<br>TC-029723 → TD-TC-029723.step1.purchase.json, TD-TC-029723.step2.timeout-reversal.json, TD-TC-029723.step3.timeout-reversal.json, TD-TC-029723.step4.timeout-reversal.json<br>TC-029745 → TD-TC-029745.step1.purchase.json, TD-TC-029745.step2.timeout-reversal.json<br>TC-029746 → TD-TC-029746.step1.purchase.json, TD-TC-029746.step2.timeout-reversal.json<br>TC-029751 → TD-TC-029751.step1.purchase.json, TD-TC-029751.step2.timeout-reversal.json<br>TC-029752 → TD-TC-029752.step1.purchase.json, TD-TC-029752.step2.timeout-reversal.json, TD-TC-029752.step3.timeout-reversal.json<br>TC-029753 → TD-TC-029753.step1.purchase.json, TD-TC-029753.step2.timeout-reversal.json<br>TC-029754 → TD-TC-029754.step1.purchase.json, TD-TC-029754.step2.timeout-reversal.json<br>TC-029755 → TD-TC-029755.step1.purchase.json, TD-TC-029755.step2.timeout-reversal.json<br>TC-029756 → TD-TC-029756.step1.purchase.json, TD-TC-029756.step2.timeout-reversal.json, TD-TC-029756.step3.timeout-reversal.json, TD-TC-029756.step4.timeout-reversal.json<br>TC-029775 → TD-TC-029775.step1.purchase.json, TD-TC-029775.step2.timeout-reversal.json<br>TC-029776 → TD-TC-029776.step1.purchase.json, TD-TC-029776.step2.timeout-reversal.json<br>TC-029780 → TD-TC-029780.step1.purchase.json, TD-TC-029780.step2.timeout-reversal.json<br>TC-029781 → TD-TC-029781.step1.purchase.json, TD-TC-029781.step2.timeout-reversal.json, TD-TC-029781.step3.timeout-reversal.json<br>TC-029782 → TD-TC-029782.step1.purchase.json, TD-TC-029782.step2.timeout-reversal.json<br>TC-029783 → TD-TC-029783.step1.purchase.json, TD-TC-029783.step2.timeout-reversal.json<br>TC-029784 → TD-TC-029784.step1.purchase.json, TD-TC-029784.step2.timeout-reversal.json<br>TC-029785 → TD-TC-029785.step1.purchase.json, TD-TC-029785.step2.timeout-reversal.json, TD-TC-029785.step3.timeout-reversal.json, TD-TC-029785.step4.timeout-reversal.json<br>TC-029812 → TD-TC-029812.step1.purchase.json, TD-TC-029812.step2.timeout-reversal.json<br>TC-029813 → TD-TC-029813.step1.purchase.json, TD-TC-029813.step2.timeout-reversal.json<br>TC-029817 → TD-TC-029817.step1.purchase.json, TD-TC-029817.step2.timeout-reversal.json<br>TC-029818 → TD-TC-029818.step1.purchase.json, TD-TC-029818.step2.timeout-reversal.json, TD-TC-029818.step3.timeout-reversal.json<br>TC-029819 → TD-TC-029819.step1.purchase.json, TD-TC-029819.step2.timeout-reversal.json<br>TC-029820 → TD-TC-029820.step1.purchase.json, TD-TC-029820.step2.timeout-reversal.json<br>TC-029821 → TD-TC-029821.step1.purchase.json, TD-TC-029821.step2.timeout-reversal.json<br>TC-029822 → TD-TC-029822.step1.purchase.json, TD-TC-029822.step2.timeout-reversal.json, TD-TC-029822.step3.timeout-reversal.json, TD-TC-029822.step4.timeout-reversal.json<br>TC-029840 → TD-TC-029840.step1.purchase.json, TD-TC-029840.step2.timeout-reversal.json<br>TC-029841 → TD-TC-029841.step1.purchase.json, TD-TC-029841.step2.timeout-reversal.json<br>TC-029845 → TD-TC-029845.step1.purchase.json, TD-TC-029845.step2.timeout-reversal.json<br>TC-029846 → TD-TC-029846.step1.purchase.json, TD-TC-029846.step2.timeout-reversal.json, TD-TC-029846.step3.timeout-reversal.json<br>TC-029847 → TD-TC-029847.step1.purchase.json, TD-TC-029847.step2.timeout-reversal.json<br>TC-029848 → TD-TC-029848.step1.purchase.json, TD-TC-029848.step2.timeout-reversal.json<br>TC-029849 → TD-TC-029849.step1.purchase.json, TD-TC-029849.step2.timeout-reversal.json<br>TC-029850 → TD-TC-029850.step1.purchase.json, TD-TC-029850.step2.timeout-reversal.json, TD-TC-029850.step3.timeout-reversal.json, TD-TC-029850.step4.timeout-reversal.json<br>TC-029868 → TD-TC-029868.step1.purchase.json, TD-TC-029868.step2.timeout-reversal.json<br>TC-029869 → TD-TC-029869.step1.purchase.json, TD-TC-029869.step2.timeout-reversal.json<br>TC-029873 → TD-TC-029873.step1.purchase.json, TD-TC-029873.step2.timeout-reversal.json<br>TC-029874 → TD-TC-029874.step1.purchase.json, TD-TC-029874.step2.timeout-reversal.json, TD-TC-029874.step3.timeout-reversal.json<br>TC-029875 → TD-TC-029875.step1.purchase.json, TD-TC-029875.step2.timeout-reversal.json<br>TC-029876 → TD-TC-029876.step1.purchase.json, TD-TC-029876.step2.timeout-reversal.json<br>TC-029877 → TD-TC-029877.step1.purchase.json, TD-TC-029877.step2.timeout-reversal.json<br>TC-029878 → TD-TC-029878.step1.purchase.json, TD-TC-029878.step2.timeout-reversal.json, TD-TC-029878.step3.timeout-reversal.json, TD-TC-029878.step4.timeout-reversal.json<br>TC-029896 → TD-TC-029896.step1.purchase.json, TD-TC-029896.step2.timeout-reversal.json<br>TC-029897 → TD-TC-029897.step1.purchase.json, TD-TC-029897.step2.timeout-reversal.json<br>TC-029900 → TD-TC-029900.step1.purchase.json, TD-TC-029900.step2.timeout-reversal.json<br>TC-029901 → TD-TC-029901.step1.purchase.json, TD-TC-029901.step2.timeout-reversal.json, TD-TC-029901.step3.timeout-reversal.json<br>TC-029902 → TD-TC-029902.step1.purchase.json, TD-TC-029902.step2.timeout-reversal.json<br>TC-029903 → TD-TC-029903.step1.purchase.json, TD-TC-029903.step2.timeout-reversal.json<br>TC-029904 → TD-TC-029904.step1.purchase.json, TD-TC-029904.step2.timeout-reversal.json<br>TC-029905 → TD-TC-029905.step1.purchase.json, TD-TC-029905.step2.timeout-reversal.json, TD-TC-029905.step3.timeout-reversal.json, TD-TC-029905.step4.timeout-reversal.json<br>TC-029924 → TD-TC-029924.step1.purchase.json, TD-TC-029924.step2.timeout-reversal.json<br>TC-029925 → TD-TC-029925.step1.purchase.json, TD-TC-029925.step2.timeout-reversal.json<br>TC-029929 → TD-TC-029929.step1.purchase.json, TD-TC-029929.step2.timeout-reversal.json<br>TC-029930 → TD-TC-029930.step1.purchase.json, TD-TC-029930.step2.timeout-reversal.json, TD-TC-029930.step3.timeout-reversal.json<br>TC-029931 → TD-TC-029931.step1.purchase.json, TD-TC-029931.step2.timeout-reversal.json<br>TC-029932 → TD-TC-029932.step1.purchase.json, TD-TC-029932.step2.timeout-reversal.json<br>TC-029933 → TD-TC-029933.step1.purchase.json, TD-TC-029933.step2.timeout-reversal.json<br>TC-029934 → TD-TC-029934.step1.purchase.json, TD-TC-029934.step2.timeout-reversal.json, TD-TC-029934.step3.timeout-reversal.json, TD-TC-029934.step4.timeout-reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '0930' (September 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3009'; the file repeats '0930', which read as YYMM is month '30' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** follow-on expiry as YYMM (3009)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029713** (BR43_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-029713.step1.purchase.json`, `TD-TC-029713.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-029713.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5560995100422676`**<br>• **Card Discretionary Block Data** = **`0930`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`297131`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-029713.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5560995100422676`**<br>• **Card Discretionary Block Data** = **`0930`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '0930' (September 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3009'; the file repeats '0930', which read as YYMM is month '30' - not a valid month. ❌<br>• **Actual** = `0930` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `3009` - the expiry as YYMM (the original's MMYY `0930` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** follow-on expiry as YYMM (3009)<br><br>**Check by hand:** step 2, [TD-TC-029713.step2.timeout-reversal.json line 15](<../../../../30_11_11_full_run/bank_of_america_paypoint_pinless_debit/test_data/TD-TC-029713.step2.timeout-reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**20 TCs** (Main)<br>TC-029731 → TD-TC-029731.json<br>TC-029762 → TD-TC-029762.json<br>TC-029790 → TD-TC-029790.json<br>TC-029795 → TD-TC-029795.json<br>TC-029797 → TD-TC-029797.json<br>TC-029799 → TD-TC-029799.json<br>TC-029827 → TD-TC-029827.json<br>TC-029855 → TD-TC-029855.json<br>TC-029883 → TD-TC-029883.json<br>TC-029910 → TD-TC-029910.json<br>TC-029939 → TD-TC-029939.json<br>TC-029944 → TD-TC-029944.json<br>TC-029948 → TD-TC-029948.json<br>TC-029951 → TD-TC-029951.json<br>TC-029954 → TD-TC-029954.json<br>TC-029957 → TD-TC-029957.json<br>TC-029960 → TD-TC-029960.json<br>TC-029963 → TD-TC-029963.json<br>TC-029966 → TD-TC-029966.json<br>TC-030006 → TD-TC-030006.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>'0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** a debit card type, not 001 BUYPASS fleet<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029731** (BR43_TS1_TC33)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** Response / oracle check: Purchase/Capture → declined (issuer decline)<br>**File:** `TD-TC-029731.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ❌<br>• **Account Number** = **`5153212812037831`**<br>• **Card Discretionary Block Data** = **`291220121091943`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`297311`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** '0001' has Card Type '001', not 020 (Credit). ❌<br>• **Actual** = `0001` ❌<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** a debit card type, not 001 BUYPASS fleet<br><br>**Check by hand:** step 1, [TD-TC-029731.json line 10](<../../../../30_11_11_full_run/bank_of_america_paypoint_pinless_debit/test_data/TD-TC-029731.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**173 TCs** (Main)<br>TC-029701 → TD-TC-029701.json<br>TC-029702 → TD-TC-029702.json<br>TC-029703 → TD-TC-029703.json<br>TC-029704 → TD-TC-029704.json<br>TC-029705 → TD-TC-029705.json<br>TC-029706 → TD-TC-029706.json<br>TC-029707 → TD-TC-029707.json<br>TC-029708 → TD-TC-029708.json<br>TC-029709 → TD-TC-029709.json<br>TC-029710 → TD-TC-029710.json<br>TC-029711 → TD-TC-029711.json<br>TC-029712 → TD-TC-029712.json<br>TC-029715 → TD-TC-029715.json<br>TC-029716 → TD-TC-029716.json<br>TC-029717 → TD-TC-029717.json<br>TC-029725 → TD-TC-029725.json<br>TC-029726 → TD-TC-029726.json<br>TC-029727 → TD-TC-029727.json<br>TC-029728 → TD-TC-029728.json<br>TC-029729 → TD-TC-029729.json<br>TC-029730 → TD-TC-029730.json<br>TC-029732 → TD-TC-029732.json<br>TC-029733 → TD-TC-029733.json<br>TC-029734 → TD-TC-029734.json<br>TC-029735 → TD-TC-029735.json<br>TC-029736 → TD-TC-029736.json<br>TC-029737 → TD-TC-029737.json<br>TC-029738 → TD-TC-029738.json<br>TC-029739 → TD-TC-029739.json<br>TC-029740 → TD-TC-029740.json<br>TC-029741 → TD-TC-029741.json<br>TC-029742 → TD-TC-029742.json<br>TC-029743 → TD-TC-029743.json<br>TC-029744 → TD-TC-029744.json<br>TC-029747 → TD-TC-029747.json<br>TC-029748 → TD-TC-029748.json<br>TC-029749 → TD-TC-029749.json<br>TC-029750 → TD-TC-029750.json<br>TC-029758 → TD-TC-029758.json<br>TC-029759 → TD-TC-029759.json<br>TC-029760 → TD-TC-029760.json<br>TC-029761 → TD-TC-029761.json<br>TC-029763 → TD-TC-029763.json<br>TC-029764 → TD-TC-029764.json<br>TC-029766 → TD-TC-029766.json<br>TC-029767 → TD-TC-029767.json<br>TC-029768 → TD-TC-029768.json<br>TC-029769 → TD-TC-029769.json<br>TC-029771 → TD-TC-029771.json<br>TC-029772 → TD-TC-029772.json<br>TC-029773 → TD-TC-029773.json<br>TC-029774 → TD-TC-029774.json<br>TC-029777 → TD-TC-029777.json<br>TC-029779 → TD-TC-029779.json<br>TC-029787 → TD-TC-029787.json<br>TC-029788 → TD-TC-029788.json<br>TC-029789 → TD-TC-029789.json<br>TC-029792 → TD-TC-029792.json<br>TC-029793 → TD-TC-029793.json<br>TC-029794 → TD-TC-029794.json<br>TC-029796 → TD-TC-029796.json<br>TC-029798 → TD-TC-029798.json<br>TC-029800 → TD-TC-029800.json<br>TC-029801 → TD-TC-029801.json<br>TC-029803 → TD-TC-029803.json<br>TC-029804 → TD-TC-029804.json<br>TC-029805 → TD-TC-029805.json<br>TC-029806 → TD-TC-029806.json<br>TC-029808 → TD-TC-029808.json<br>TC-029809 → TD-TC-029809.json<br>TC-029810 → TD-TC-029810.json<br>TC-029811 → TD-TC-029811.json<br>TC-029814 → TD-TC-029814.json<br>TC-029816 → TD-TC-029816.json<br>TC-029824 → TD-TC-029824.json<br>TC-029825 → TD-TC-029825.json<br>TC-029826 → TD-TC-029826.json<br>TC-029829 → TD-TC-029829.json<br>TC-029831 → TD-TC-029831.json<br>TC-029832 → TD-TC-029832.json<br>TC-029833 → TD-TC-029833.json<br>TC-029834 → TD-TC-029834.json<br>TC-029836 → TD-TC-029836.json<br>TC-029837 → TD-TC-029837.json<br>TC-029838 → TD-TC-029838.json<br>TC-029839 → TD-TC-029839.json<br>TC-029842 → TD-TC-029842.json<br>TC-029844 → TD-TC-029844.json<br>TC-029852 → TD-TC-029852.json<br>TC-029853 → TD-TC-029853.json<br>TC-029854 → TD-TC-029854.json<br>TC-029857 → TD-TC-029857.json<br>TC-029859 → TD-TC-029859.json<br>TC-029860 → TD-TC-029860.json<br>TC-029861 → TD-TC-029861.json<br>TC-029862 → TD-TC-029862.json<br>TC-029864 → TD-TC-029864.json<br>TC-029865 → TD-TC-029865.json<br>TC-029866 → TD-TC-029866.json<br>TC-029867 → TD-TC-029867.json<br>TC-029870 → TD-TC-029870.json<br>TC-029872 → TD-TC-029872.json<br>TC-029880 → TD-TC-029880.json<br>TC-029881 → TD-TC-029881.json<br>TC-029882 → TD-TC-029882.json<br>TC-029885 → TD-TC-029885.json<br>TC-029887 → TD-TC-029887.json<br>TC-029888 → TD-TC-029888.json<br>TC-029889 → TD-TC-029889.json<br>TC-029890 → TD-TC-029890.json<br>TC-029892 → TD-TC-029892.json<br>TC-029893 → TD-TC-029893.json<br>TC-029894 → TD-TC-029894.json<br>TC-029895 → TD-TC-029895.json<br>TC-029898 → TD-TC-029898.json<br>TC-029899 → TD-TC-029899.json<br>TC-029907 → TD-TC-029907.json<br>TC-029908 → TD-TC-029908.json<br>TC-029912 → TD-TC-029912.json<br>TC-029913 → TD-TC-029913.json<br>TC-029915 → TD-TC-029915.json<br>TC-029916 → TD-TC-029916.json<br>TC-029917 → TD-TC-029917.json<br>TC-029918 → TD-TC-029918.json<br>TC-029920 → TD-TC-029920.json<br>TC-029921 → TD-TC-029921.json<br>TC-029922 → TD-TC-029922.json<br>TC-029923 → TD-TC-029923.json<br>TC-029926 → TD-TC-029926.json<br>TC-029928 → TD-TC-029928.json<br>TC-029936 → TD-TC-029936.json<br>TC-029937 → TD-TC-029937.json<br>TC-029938 → TD-TC-029938.json<br>TC-029941 → TD-TC-029941.json<br>TC-029943 → TD-TC-029943.json<br>TC-029945 → TD-TC-029945.json<br>TC-029947 → TD-TC-029947.json<br>TC-029949 → TD-TC-029949.json<br>TC-029952 → TD-TC-029952.json<br>TC-029955 → TD-TC-029955.json<br>TC-029958 → TD-TC-029958.json<br>TC-029961 → TD-TC-029961.json<br>TC-029964 → TD-TC-029964.json<br>TC-029967 → TD-TC-029967.json<br>TC-029968 → TD-TC-029968.json<br>TC-029969 → TD-TC-029969.json<br>TC-029970 → TD-TC-029970.json<br>TC-029971 → TD-TC-029971.json<br>TC-029972 → TD-TC-029972.json<br>TC-029973 → TD-TC-029973.json<br>TC-029974 → TD-TC-029974.json<br>TC-029975 → TD-TC-029975.json<br>TC-029976 → TD-TC-029976.json<br>TC-029977 → TD-TC-029977.json<br>TC-029978 → TD-TC-029978.json<br>TC-029979 → TD-TC-029979.json<br>TC-029980 → TD-TC-029980.json<br>TC-029981 → TD-TC-029981.json<br>TC-029982 → TD-TC-029982.json<br>TC-029983 → TD-TC-029983.json<br>TC-029984 → TD-TC-029984.json<br>TC-029985 → TD-TC-029985.json<br>TC-029986 → TD-TC-029986.json<br>TC-029987 → TD-TC-029987.json<br>TC-029988 → TD-TC-029988.json<br>TC-029989 → TD-TC-029989.json<br>TC-029990 → TD-TC-029990.json<br>TC-029991 → TD-TC-029991.json<br>TC-029992 → TD-TC-029992.json<br>TC-029993 → TD-TC-029993.json<br>TC-029994 → TD-TC-029994.json<br>TC-029995 → TD-TC-029995.json<br>TC-029996 → TD-TC-029996.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>'0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** a debit card type, not 001 BUYPASS fleet<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029701** (BR43_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-029701.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ❌<br>• **Account Number** = **`5532418054685938`**<br>• **Card Discretionary Block Data** = **`31122015002577178612`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`297011`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** '0001' has Card Type '001', not 020 (Credit). ❌<br>• **Actual** = `0001` ❌<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** a debit card type, not 001 BUYPASS fleet<br><br>**Check by hand:** step 1, [TD-TC-029701.json line 10](<../../../../30_11_11_full_run/bank_of_america_paypoint_pinless_debit/test_data/TD-TC-029701.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**6 TCs** (Main)<br>TC-029896 → TD-TC-029896.step1.purchase.json, TD-TC-029896.step2.timeout-reversal.json<br>TC-029897 → TD-TC-029897.step1.purchase.json, TD-TC-029897.step2.timeout-reversal.json<br>TC-029901 → TD-TC-029901.step1.purchase.json, TD-TC-029901.step2.timeout-reversal.json, TD-TC-029901.step3.timeout-reversal.json<br>TC-029902 → TD-TC-029902.step1.purchase.json, TD-TC-029902.step2.timeout-reversal.json<br>TC-029910 → TD-TC-029910.json<br>TC-029963 → TD-TC-029963.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029896** (BR43_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-029896.step1.purchase.json`, `TD-TC-029896.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-029896.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5567635628683051`**<br>• **Card Discretionary Block Data** = **`0827`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`298961`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-029896.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5567635628683051`**<br>• **Card Discretionary Block Data** = **`0827`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-029896.step1.purchase.json line 27](<../../../../30_11_11_full_run/bank_of_america_paypoint_pinless_debit/test_data/TD-TC-029896.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**54 TCs** (Main)<br>TC-029714 → TD-TC-029714.step1.purchase.json, TD-TC-029714.step2.timeout-reversal.json<br>TC-029718 → TD-TC-029718.step1.purchase.json, TD-TC-029718.step2.timeout-reversal.json<br>TC-029719 → TD-TC-029719.step1.purchase.json, TD-TC-029719.step2.timeout-reversal.json, TD-TC-029719.step3.timeout-reversal.json<br>TC-029720 → TD-TC-029720.step1.purchase.json, TD-TC-029720.step2.timeout-reversal.json<br>TC-029721 → TD-TC-029721.step1.purchase.json, TD-TC-029721.step2.timeout-reversal.json<br>TC-029722 → TD-TC-029722.step1.purchase.json, TD-TC-029722.step2.timeout-reversal.json<br>TC-029723 → TD-TC-029723.step1.purchase.json, TD-TC-029723.step2.timeout-reversal.json, TD-TC-029723.step3.timeout-reversal.json, TD-TC-029723.step4.timeout-reversal.json<br>TC-029724 → TD-TC-029724.step1.purchase.json, TD-TC-029724.step2.totals.json<br>TC-029745 → TD-TC-029745.step1.purchase.json, TD-TC-029745.step2.timeout-reversal.json<br>TC-029746 → TD-TC-029746.step1.purchase.json, TD-TC-029746.step2.timeout-reversal.json<br>TC-029751 → TD-TC-029751.step1.purchase.json, TD-TC-029751.step2.timeout-reversal.json<br>TC-029752 → TD-TC-029752.step1.purchase.json, TD-TC-029752.step2.timeout-reversal.json, TD-TC-029752.step3.timeout-reversal.json<br>TC-029753 → TD-TC-029753.step1.purchase.json, TD-TC-029753.step2.timeout-reversal.json<br>TC-029754 → TD-TC-029754.step1.purchase.json, TD-TC-029754.step2.timeout-reversal.json<br>TC-029755 → TD-TC-029755.step1.purchase.json, TD-TC-029755.step2.timeout-reversal.json<br>TC-029756 → TD-TC-029756.step1.purchase.json, TD-TC-029756.step2.timeout-reversal.json, TD-TC-029756.step3.timeout-reversal.json, TD-TC-029756.step4.timeout-reversal.json<br>TC-029757 → TD-TC-029757.step1.purchase.json, TD-TC-029757.step2.totals.json<br>TC-029775 → TD-TC-029775.step1.purchase.json, TD-TC-029775.step2.timeout-reversal.json<br>TC-029776 → TD-TC-029776.step1.purchase.json, TD-TC-029776.step2.timeout-reversal.json<br>TC-029780 → TD-TC-029780.step1.purchase.json, TD-TC-029780.step2.timeout-reversal.json<br>TC-029781 → TD-TC-029781.step1.purchase.json, TD-TC-029781.step2.timeout-reversal.json, TD-TC-029781.step3.timeout-reversal.json<br>TC-029782 → TD-TC-029782.step1.purchase.json, TD-TC-029782.step2.timeout-reversal.json<br>TC-029783 → TD-TC-029783.step1.purchase.json, TD-TC-029783.step2.timeout-reversal.json<br>TC-029784 → TD-TC-029784.step1.purchase.json, TD-TC-029784.step2.timeout-reversal.json<br>TC-029785 → TD-TC-029785.step1.purchase.json, TD-TC-029785.step2.timeout-reversal.json, TD-TC-029785.step3.timeout-reversal.json, TD-TC-029785.step4.timeout-reversal.json<br>TC-029786 → TD-TC-029786.step1.purchase.json, TD-TC-029786.step2.totals.json<br>TC-029812 → TD-TC-029812.step1.purchase.json, TD-TC-029812.step2.timeout-reversal.json<br>TC-029813 → TD-TC-029813.step1.purchase.json, TD-TC-029813.step2.timeout-reversal.json<br>TC-029817 → TD-TC-029817.step1.purchase.json, TD-TC-029817.step2.timeout-reversal.json<br>TC-029818 → TD-TC-029818.step1.purchase.json, TD-TC-029818.step2.timeout-reversal.json, TD-TC-029818.step3.timeout-reversal.json<br>TC-029819 → TD-TC-029819.step1.purchase.json, TD-TC-029819.step2.timeout-reversal.json<br>TC-029820 → TD-TC-029820.step1.purchase.json, TD-TC-029820.step2.timeout-reversal.json<br>TC-029821 → TD-TC-029821.step1.purchase.json, TD-TC-029821.step2.timeout-reversal.json<br>TC-029822 → TD-TC-029822.step1.purchase.json, TD-TC-029822.step2.timeout-reversal.json, TD-TC-029822.step3.timeout-reversal.json, TD-TC-029822.step4.timeout-reversal.json<br>TC-029823 → TD-TC-029823.step1.purchase.json, TD-TC-029823.step2.totals.json<br>TC-029924 → TD-TC-029924.step1.purchase.json, TD-TC-029924.step2.timeout-reversal.json<br>TC-029925 → TD-TC-029925.step1.purchase.json, TD-TC-029925.step2.timeout-reversal.json<br>TC-029929 → TD-TC-029929.step1.purchase.json, TD-TC-029929.step2.timeout-reversal.json<br>TC-029930 → TD-TC-029930.step1.purchase.json, TD-TC-029930.step2.timeout-reversal.json, TD-TC-029930.step3.timeout-reversal.json<br>TC-029931 → TD-TC-029931.step1.purchase.json, TD-TC-029931.step2.timeout-reversal.json<br>TC-029932 → TD-TC-029932.step1.purchase.json, TD-TC-029932.step2.timeout-reversal.json<br>TC-029933 → TD-TC-029933.step1.purchase.json, TD-TC-029933.step2.timeout-reversal.json<br>TC-029934 → TD-TC-029934.step1.purchase.json, TD-TC-029934.step2.timeout-reversal.json, TD-TC-029934.step3.timeout-reversal.json, TD-TC-029934.step4.timeout-reversal.json<br>TC-029935 → TD-TC-029935.step1.purchase.json, TD-TC-029935.step2.totals.json<br>TC-029942 → TD-TC-029942.step1.return.json, TD-TC-029942.step2.totals.json<br>TC-029946 → TD-TC-029946.step1.return.json, TD-TC-029946.step2.totals.json<br>TC-029950 → TD-TC-029950.step1.return.json, TD-TC-029950.step2.totals.json<br>TC-029953 → TD-TC-029953.step1.return.json, TD-TC-029953.step2.totals.json<br>TC-029965 → TD-TC-029965.step1.return.json, TD-TC-029965.step2.totals.json<br>TC-029997 → TD-TC-029997.json<br>TC-029998 → TD-TC-029998.json<br>TC-029999 → TD-TC-029999.json<br>TC-030002 → TD-TC-030002.json<br>TC-030003 → TD-TC-030003.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card read from the chip or stripe, but the card data is only an MMYY expiry)<br>`D-13`

</td>
<td align="left" valign="top">

**Card read from the chip or stripe, but the card data is only an MMYY expiry.**<br><br>**What the checker reports:** '1132' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-029713.<br><br>**Fix:** A value that meets: AN, variable length 51.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=79>)<br>
**ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=80>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029714** (BR43_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-029714.step1.purchase.json`, `TD-TC-029714.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-029714.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5533808962458262`**<br>• **Card Discretionary Block Data** = **`1132`** ⚠️<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`297141`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-029714.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5533808962458262`**<br>• **Card Discretionary Block Data** = **`1132`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`297141`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '1132' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. ⚠️<br>• **Actual** = `1132` ⚠️<br>• **Expected** = `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.<br><br>**Corrected version.** A value that meets: AN, variable length 51.<br><br>**Check by hand:** step 1, [TD-TC-029714.step1.purchase.json line 15](<../../../../30_11_11_full_run/bank_of_america_paypoint_pinless_debit/test_data/TD-TC-029714.step1.purchase.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**21 TCs** (Main)<br>TC-029885 → TD-TC-029885.json<br>TC-029887 → TD-TC-029887.json<br>TC-029888 → TD-TC-029888.json<br>TC-029889 → TD-TC-029889.json<br>TC-029890 → TD-TC-029890.json<br>TC-029892 → TD-TC-029892.json<br>TC-029893 → TD-TC-029893.json<br>TC-029894 → TD-TC-029894.json<br>TC-029895 → TD-TC-029895.json<br>TC-029898 → TD-TC-029898.json<br>TC-029899 → TD-TC-029899.json<br>TC-029900 → TD-TC-029900.step1.purchase.json, TD-TC-029900.step2.timeout-reversal.json<br>TC-029903 → TD-TC-029903.step1.purchase.json, TD-TC-029903.step2.timeout-reversal.json<br>TC-029904 → TD-TC-029904.step1.purchase.json, TD-TC-029904.step2.timeout-reversal.json<br>TC-029905 → TD-TC-029905.step1.purchase.json, TD-TC-029905.step2.timeout-reversal.json, TD-TC-029905.step3.timeout-reversal.json, TD-TC-029905.step4.timeout-reversal.json<br>TC-029906 → TD-TC-029906.step1.purchase.json, TD-TC-029906.step2.totals.json<br>TC-029907 → TD-TC-029907.json<br>TC-029908 → TD-TC-029908.json<br>TC-029912 → TD-TC-029912.json<br>TC-029961 → TD-TC-029961.json<br>TC-029962 → TD-TC-029962.step1.return.json, TD-TC-029962.step2.totals.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029885** (BR43_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-029885.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5532410057028356`**<br>• **Card Discretionary Block Data** = **`0629`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`298851`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-029885.json line 58](<../../../../30_11_11_full_run/bank_of_america_paypoint_pinless_debit/test_data/TD-TC-029885.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-029796 → TD-TC-029796.json<br>TC-029798 → TD-TC-029798.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029796** (BR43_TS3_TC29)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-029796.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5564807220183862`**<br>• **Card Discretionary Block Data** = **`2812`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`297961`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a reversal. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-029796.json line 23](<../../../../30_11_11_full_run/bank_of_america_paypoint_pinless_debit/test_data/TD-TC-029796.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**67 TCs** (Main)<br>TC-029718 → TD-TC-029718.step1.purchase.json, TD-TC-029718.step2.timeout-reversal.json<br>TC-029719 → TD-TC-029719.step1.purchase.json, TD-TC-029719.step2.timeout-reversal.json, TD-TC-029719.step3.timeout-reversal.json<br>TC-029721 → TD-TC-029721.step1.purchase.json, TD-TC-029721.step2.timeout-reversal.json<br>TC-029722 → TD-TC-029722.step1.purchase.json, TD-TC-029722.step2.timeout-reversal.json<br>TC-029723 → TD-TC-029723.step1.purchase.json, TD-TC-029723.step2.timeout-reversal.json, TD-TC-029723.step3.timeout-reversal.json, TD-TC-029723.step4.timeout-reversal.json<br>TC-029751 → TD-TC-029751.step1.purchase.json, TD-TC-029751.step2.timeout-reversal.json<br>TC-029752 → TD-TC-029752.step1.purchase.json, TD-TC-029752.step2.timeout-reversal.json, TD-TC-029752.step3.timeout-reversal.json<br>TC-029754 → TD-TC-029754.step1.purchase.json, TD-TC-029754.step2.timeout-reversal.json<br>TC-029755 → TD-TC-029755.step1.purchase.json, TD-TC-029755.step2.timeout-reversal.json<br>TC-029756 → TD-TC-029756.step1.purchase.json, TD-TC-029756.step2.timeout-reversal.json, TD-TC-029756.step3.timeout-reversal.json, TD-TC-029756.step4.timeout-reversal.json<br>TC-029780 → TD-TC-029780.step1.purchase.json, TD-TC-029780.step2.timeout-reversal.json<br>TC-029781 → TD-TC-029781.step1.purchase.json, TD-TC-029781.step2.timeout-reversal.json, TD-TC-029781.step3.timeout-reversal.json<br>TC-029783 → TD-TC-029783.step1.purchase.json, TD-TC-029783.step2.timeout-reversal.json<br>TC-029784 → TD-TC-029784.step1.purchase.json, TD-TC-029784.step2.timeout-reversal.json<br>TC-029785 → TD-TC-029785.step1.purchase.json, TD-TC-029785.step2.timeout-reversal.json, TD-TC-029785.step3.timeout-reversal.json, TD-TC-029785.step4.timeout-reversal.json<br>TC-029798 → TD-TC-029798.json<br>TC-029800 → TD-TC-029800.json<br>TC-029817 → TD-TC-029817.step1.purchase.json, TD-TC-029817.step2.timeout-reversal.json<br>TC-029818 → TD-TC-029818.step1.purchase.json, TD-TC-029818.step2.timeout-reversal.json, TD-TC-029818.step3.timeout-reversal.json<br>TC-029820 → TD-TC-029820.step1.purchase.json, TD-TC-029820.step2.timeout-reversal.json<br>TC-029821 → TD-TC-029821.step1.purchase.json, TD-TC-029821.step2.timeout-reversal.json<br>TC-029822 → TD-TC-029822.step1.purchase.json, TD-TC-029822.step2.timeout-reversal.json, TD-TC-029822.step3.timeout-reversal.json, TD-TC-029822.step4.timeout-reversal.json<br>TC-029845 → TD-TC-029845.step1.purchase.json, TD-TC-029845.step2.timeout-reversal.json<br>TC-029846 → TD-TC-029846.step1.purchase.json, TD-TC-029846.step2.timeout-reversal.json, TD-TC-029846.step3.timeout-reversal.json<br>TC-029848 → TD-TC-029848.step1.purchase.json, TD-TC-029848.step2.timeout-reversal.json<br>TC-029849 → TD-TC-029849.step1.purchase.json, TD-TC-029849.step2.timeout-reversal.json<br>TC-029850 → TD-TC-029850.step1.purchase.json, TD-TC-029850.step2.timeout-reversal.json, TD-TC-029850.step3.timeout-reversal.json, TD-TC-029850.step4.timeout-reversal.json<br>TC-029873 → TD-TC-029873.step1.purchase.json, TD-TC-029873.step2.timeout-reversal.json<br>TC-029874 → TD-TC-029874.step1.purchase.json, TD-TC-029874.step2.timeout-reversal.json, TD-TC-029874.step3.timeout-reversal.json<br>TC-029876 → TD-TC-029876.step1.purchase.json, TD-TC-029876.step2.timeout-reversal.json<br>TC-029877 → TD-TC-029877.step1.purchase.json, TD-TC-029877.step2.timeout-reversal.json<br>TC-029878 → TD-TC-029878.step1.purchase.json, TD-TC-029878.step2.timeout-reversal.json, TD-TC-029878.step3.timeout-reversal.json, TD-TC-029878.step4.timeout-reversal.json<br>TC-029900 → TD-TC-029900.step1.purchase.json, TD-TC-029900.step2.timeout-reversal.json<br>TC-029901 → TD-TC-029901.step1.purchase.json, TD-TC-029901.step2.timeout-reversal.json, TD-TC-029901.step3.timeout-reversal.json<br>TC-029903 → TD-TC-029903.step1.purchase.json, TD-TC-029903.step2.timeout-reversal.json<br>TC-029904 → TD-TC-029904.step1.purchase.json, TD-TC-029904.step2.timeout-reversal.json<br>TC-029905 → TD-TC-029905.step1.purchase.json, TD-TC-029905.step2.timeout-reversal.json, TD-TC-029905.step3.timeout-reversal.json, TD-TC-029905.step4.timeout-reversal.json<br>TC-029929 → TD-TC-029929.step1.purchase.json, TD-TC-029929.step2.timeout-reversal.json<br>TC-029930 → TD-TC-029930.step1.purchase.json, TD-TC-029930.step2.timeout-reversal.json, TD-TC-029930.step3.timeout-reversal.json<br>TC-029932 → TD-TC-029932.step1.purchase.json, TD-TC-029932.step2.timeout-reversal.json<br>TC-029933 → TD-TC-029933.step1.purchase.json, TD-TC-029933.step2.timeout-reversal.json<br>TC-029934 → TD-TC-029934.step1.purchase.json, TD-TC-029934.step2.timeout-reversal.json, TD-TC-029934.step3.timeout-reversal.json, TD-TC-029934.step4.timeout-reversal.json<br>TC-029941 → TD-TC-029941.json<br>TC-029942 → TD-TC-029942.step1.return.json, TD-TC-029942.step2.totals.json<br>TC-029943 → TD-TC-029943.json<br>TC-029945 → TD-TC-029945.json<br>TC-029946 → TD-TC-029946.step1.return.json, TD-TC-029946.step2.totals.json<br>TC-029947 → TD-TC-029947.json<br>TC-029949 → TD-TC-029949.json<br>TC-029950 → TD-TC-029950.step1.return.json, TD-TC-029950.step2.totals.json<br>TC-029952 → TD-TC-029952.json<br>TC-029953 → TD-TC-029953.step1.return.json, TD-TC-029953.step2.totals.json<br>TC-029955 → TD-TC-029955.json<br>TC-029956 → TD-TC-029956.step1.return.json, TD-TC-029956.step2.totals.json<br>TC-029958 → TD-TC-029958.json<br>TC-029959 → TD-TC-029959.step1.return.json, TD-TC-029959.step2.totals.json<br>TC-029961 → TD-TC-029961.json<br>TC-029962 → TD-TC-029962.step1.return.json, TD-TC-029962.step2.totals.json<br>TC-029964 → TD-TC-029964.json<br>TC-029965 → TD-TC-029965.step1.return.json, TD-TC-029965.step2.totals.json<br>TC-029983 → TD-TC-029983.json<br>TC-029984 → TD-TC-029984.json<br>TC-029985 → TD-TC-029985.json<br>TC-029986 → TD-TC-029986.json<br>TC-029987 → TD-TC-029987.json<br>TC-029988 → TD-TC-029988.json<br>TC-029989 → TD-TC-029989.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-029796.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029718** (BR43_TS1_TC20)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]"*<br>**Goal:** Valid flow: Purchase/Capture → Time-out Reversal<br>**File:** `TD-TC-029718.step1.purchase.json`, `TD-TC-029718.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-029718.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5532627411304195`**<br>• **Card Discretionary Block Data** = **`0231`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`297181`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-029718.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5532627411304195`**<br>• **Card Discretionary Block Data** = **`0231`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`297181`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 18](<../../../../30_11_11_full_run/bank_of_america_paypoint_pinless_debit/test_cases/test_cases.jsonl#L18>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**31 TCs** (Main)<br>TC-029702 → TD-TC-029702.json<br>TC-029708 → TD-TC-029708.json<br>TC-029709 → TD-TC-029709.json<br>TC-029715 → TD-TC-029715.json<br>TC-029734 → TD-TC-029734.json<br>TC-029740 → TD-TC-029740.json<br>TC-029741 → TD-TC-029741.json<br>TC-029747 → TD-TC-029747.json<br>TC-029764 → TD-TC-029764.json<br>TC-029771 → TD-TC-029771.json<br>TC-029777 → TD-TC-029777.json<br>TC-029801 → TD-TC-029801.json<br>TC-029808 → TD-TC-029808.json<br>TC-029814 → TD-TC-029814.json<br>TC-029829 → TD-TC-029829.json<br>TC-029836 → TD-TC-029836.json<br>TC-029842 → TD-TC-029842.json<br>TC-029857 → TD-TC-029857.json<br>TC-029864 → TD-TC-029864.json<br>TC-029870 → TD-TC-029870.json<br>TC-029885 → TD-TC-029885.json<br>TC-029892 → TD-TC-029892.json<br>TC-029898 → TD-TC-029898.json<br>TC-029913 → TD-TC-029913.json<br>TC-029920 → TD-TC-029920.json<br>TC-029926 → TD-TC-029926.json<br>TC-029997 → TD-TC-029997.json<br>TC-029998 → TD-TC-029998.json<br>TC-029999 → TD-TC-029999.json<br>TC-030002 → TD-TC-030002.json<br>TC-030003 → TD-TC-030003.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029702** (BR43_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-029702.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5532418054685938`**<br>• **Card Discretionary Block Data** = **`31122015002577178612`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`297021`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/bank_of_america_paypoint_pinless_debit/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-030006 → TD-TC-030006.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030006** (BR43_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-030006.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5568385197604984`**<br>• **Card Discretionary Block Data** = **`27042010428288333612`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`300061`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 279](<../../../../30_11_11_full_run/bank_of_america_paypoint_pinless_debit/test_cases/test_cases.jsonl#L279>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**Main**<br>`TC-029701`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 102 → Product Code / Segment 111 Table 078.**<br><br>Worklist main A1 (30-11): opened TC-029701/702/703; DS 102 carries Non-Fuel product 400 without Table 078, but the card is PINless debit (not MasterCard Enhanced Fleet) and ELEM-B-RULE-140 does not state Table 078 is mandatory here.<br><br>**Action:** Non-Fuel measurement code in Table 078 sub-table 14 (MasterCard Enhanced Fleet EMV)<br><br>**Recorded review:** `0091d690`; **NEEDS_SME**; confidence `low`; rules read: ELEM-B-RULE-140<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029701** (BR43_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-029701.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 102 → Product Code / Segment 111 Table 078`<br><br>**Step 2: What the test data sends / setup.** `DS 102 Product Code 400 (General merchandise), no Table 078` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A1 (30-11): opened TC-029701/702/703; DS 102 carries Non-Fuel product 400 without Table 078, but the card is PINless debit (not MasterCard Enhanced Fleet) and ELEM-B-RULE-140 does not state Table 078 is mandatory here. ⚠️<br><br>**Step 4: Action.** Non-Fuel measurement code in Table 078 sub-table 14 (MasterCard Enhanced Fleet EMV)

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-029702`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 102 → Product Code / Segment 111 Table 078.**<br><br>Same as TC-029701: Worklist main A1 (30-11): opened TC-029701/702/703; DS 102 carries Non-Fuel product 400 without Table 078, but the card is PINless debit (not MasterCard Enhanced Fleet) and ELEM-B-RULE-140 does not state Table 078 is mandatory here.<br><br>**Action:** Non-Fuel measurement code in Table 078 sub-table 14 (MasterCard Enhanced Fleet EMV)<br><br>**Recorded review:** `cf95a99f`; **NEEDS_SME**; confidence `low`; rules read: ELEM-B-RULE-140<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029702** (BR43_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-029702.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 102 → Product Code / Segment 111 Table 078`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-029701: Worklist main A1 (30-11): opened TC-029701/702/703; DS 102 carries Non-Fuel product 400 without Table 078, but the card is PINless debit (not MasterCard Enhanced Fleet) and ELEM-B-RULE-140 does not state Table 078 is mandatory here. ⚠️<br><br>**Step 4: Action.** Non-Fuel measurement code in Table 078 sub-table 14 (MasterCard Enhanced Fleet EMV)

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-029703`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 102 → Product Code / Segment 111 Table 078.**<br><br>Same as TC-029701: Worklist main A1 (30-11): opened TC-029701/702/703; DS 102 carries Non-Fuel product 400 without Table 078, but the card is PINless debit (not MasterCard Enhanced Fleet) and ELEM-B-RULE-140 does not state Table 078 is mandatory here.<br><br>**Action:** Non-Fuel measurement code in Table 078 sub-table 14 (MasterCard Enhanced Fleet EMV)<br><br>**Recorded review:** `c958bf56`; **NEEDS_SME**; confidence `low`; rules read: ELEM-B-RULE-140<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029703** (BR43_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-029703.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 102 → Product Code / Segment 111 Table 078`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-029701: Worklist main A1 (30-11): opened TC-029701/702/703; DS 102 carries Non-Fuel product 400 without Table 078, but the card is PINless debit (not MasterCard Enhanced Fleet) and ELEM-B-RULE-140 does not state Table 078 is mandatory here. ⚠️<br><br>**Step 4: Action.** Non-Fuel measurement code in Table 078 sub-table 14 (MasterCard Enhanced Fleet EMV)

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-029885`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Worklist main A8 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-046 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `ba2ec9bf`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029885** (BR43_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-029885.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `requests send Table 049 only as 021C (sub-table 02); no I-049/18/22/25-30 requested` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-046 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-029887`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Same as TC-029885: Worklist main A8 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-046 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `c214acf1`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029887** (BR43_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-029887.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-029885: Worklist main A8 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-046 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-029888`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Same as TC-029885: Worklist main A8 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-046 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `b6fda953`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029888** (BR43_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-029888.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-029885: Worklist main A8 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-046 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-029885`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Worklist main A9 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-051 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `b0f954c1`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029885** (BR43_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-029885.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `requests send Table 049 only as 021C (sub-table 02); no I-049/18/22/25-30 requested` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-051 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-029887`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Same as TC-029885: Worklist main A9 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-051 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `0a0f412b`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029887** (BR43_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-029887.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-029885: Worklist main A9 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-051 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-029888`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Same as TC-029885: Worklist main A9 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-051 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `0fd5fe68`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029888** (BR43_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-029888.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-029885: Worklist main A9 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-051 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-029885`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Worklist main A10 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-058 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `16194fbe`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029885** (BR43_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-029885.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `requests send Table 049 only as 021C (sub-table 02); no I-049/18/22/25-30 requested` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-058 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-029887`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Same as TC-029885: Worklist main A10 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-058 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `7628926c`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029887** (BR43_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-029887.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-029885: Worklist main A10 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-058 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-029888`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Same as TC-029885: Worklist main A10 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-058 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `32bf7eac`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029888** (BR43_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-029888.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-029885: Worklist main A10 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-058 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-029885`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Worklist main A11 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-060 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `a6ca93ed`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029885** (BR43_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-029885.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `requests send Table 049 only as 021C (sub-table 02); no I-049/18/22/25-30 requested` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-060 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-029887`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Same as TC-029885: Worklist main A11 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-060 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `91bf7ba8`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029887** (BR43_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-029887.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-029885: Worklist main A11 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-060 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-029888`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Same as TC-029885: Worklist main A11 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-060 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `36120971`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029888** (BR43_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-029888.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-029885: Worklist main A11 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-060 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-029885`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Worklist main A12 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-061 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `3760630c`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029885** (BR43_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-029885.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `requests send Table 049 only as 021C (sub-table 02); no I-049/18/22/25-30 requested` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-061 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-029887`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Same as TC-029885: Worklist main A12 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-061 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `1fba6f5d`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029887** (BR43_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-029887.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-029885: Worklist main A12 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-061 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-029888`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Same as TC-029885: Worklist main A12 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-061 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `aa8f558c`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029888** (BR43_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-029888.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-029885: Worklist main A12 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-061 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

**Main**<br>`TC-029885`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Worklist main A13 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-062 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `6d07a10c`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029885** (BR43_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-029885.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `requests send Table 049 only as 021C (sub-table 02); no I-049/18/22/25-30 requested` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-062 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

30

</td>
<td align="left" valign="top">

**Main**<br>`TC-029887`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Same as TC-029885: Worklist main A13 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-062 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `5d26a505`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029887** (BR43_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-029887.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-029885: Worklist main A13 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-062 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

31

</td>
<td align="left" valign="top">

**Main**<br>`TC-029888`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Same as TC-029885: Worklist main A13 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-062 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `648606e1`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029888** (BR43_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-029888.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-029885: Worklist main A13 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-062 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

32

</td>
<td align="left" valign="top">

**Main**<br>`TC-029885`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Worklist main A14 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-063 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `79d8ec5b`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029885** (BR43_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-029885.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `requests send Table 049 only as 021C (sub-table 02); no I-049/18/22/25-30 requested` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A14 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-063 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

33

</td>
<td align="left" valign="top">

**Main**<br>`TC-029887`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Same as TC-029885: Worklist main A14 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-063 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `671ca10d`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029887** (BR43_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-029887.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-029885: Worklist main A14 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-063 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

34

</td>
<td align="left" valign="top">

**Main**<br>`TC-029888`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Same as TC-029885: Worklist main A14 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-063 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `b34af4ef`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029888** (BR43_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-029888.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-029885: Worklist main A14 (30-11): opened TC-029885, TC-029887, TC-029888 test data; ADDINFO-RULE-063 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

35

</td>
<td align="left" valign="top">

**Main**<br>`TC-029713`<br>Step `1`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '='.**<br><br>Worklist main C3 (30-11): opened TD-TC-029713 step 1; expiry-only card data on a chip-read step - precedent: D-13 NEEDS_SME.<br><br>**Action:** track data after '=' for a chip/stripe read<br><br>**Recorded review:** `6610e83e`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029713** (BR43_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-029713.step1.purchase.json`, `TD-TC-029713.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Card Discretionary Block Data (step 1)`<br><br>**Step 2: What the test data sends / setup.** `0930 with Table 005 = 051 (chip)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): opened TD-TC-029713 step 1; expiry-only card data on a chip-read step - precedent: D-13 NEEDS_SME. ⚠️<br><br>**Step 4: Action.** track data after '=' for a chip/stripe read

</td>
</tr>
<tr>
<td align="left" valign="top">

36

</td>
<td align="left" valign="top">

**Main**<br>`TC-029796`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened TC-029796; several approval codes accepted without a stated host setup - precedent: C-04 NEEDS_SME.<br><br>**Action:** one expected Response Code<br><br>**Recorded review:** `29dae9dd`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029796** (BR43_TS3_TC29)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-029796.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code (step 1)`<br><br>**Step 2: What the test data sends / setup.** `acceptable 0, 2; value null` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC-029796; several approval codes accepted without a stated host setup - precedent: C-04 NEEDS_SME. ⚠️<br><br>**Step 4: Action.** one expected Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

37

</td>
<td align="left" valign="top">

**Main**<br>`TC-029885`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TD-TC-029885 (Table 005 = 101, CDBD 0629); no rule states the expiry format for stored credentials - S-xx precedent NEEDS_SME.<br><br>**Action:** expiry format for stored credentials<br><br>**Recorded review:** `3bd3e9f2`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029885** (BR43_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-029885.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Card Discretionary Block Data (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `0629` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TD-TC-029885 (Table 005 = 101, CDBD 0629); no rule states the expiry format for stored credentials - S-xx precedent NEEDS_SME. ⚠️<br><br>**Step 4: Action.** expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

38

</td>
<td align="left" valign="top">

**Main**<br>`TC-029942`<br>Step `2`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C9 (30-11): opened TD-TC-029942 steps 1-2 and sidecar (totals declared awaited, negative representation not stated); ATL105 defines no sign - S-xx precedent NEEDS_SME.<br><br>**Action:** sign of negative net not defined<br><br>**Recorded review:** `e6a529c4`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029942** (BR43_TS9_TC3)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-029942.step1.return.json`, `TD-TC-029942.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 → totals after Merchandise Return`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TD-TC-029942 steps 1-2 and sidecar (totals declared awaited, negative representation not stated); ATL105 defines no sign - S-xx precedent NEEDS_SME. ⚠️<br><br>**Step 4: Action.** sign of negative net not defined

</td>
</tr>
<tr>
<td align="left" valign="top">

39

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-029746 → TD-TC-029746.step1.purchase.json, TD-TC-029746.step2.timeout-reversal.json<br>TC-029776 → TD-TC-029776.step1.purchase.json, TD-TC-029776.step2.timeout-reversal.json<br>TC-029813 → TD-TC-029813.step1.purchase.json, TD-TC-029813.step2.timeout-reversal.json<br>TC-029841 → TD-TC-029841.step1.purchase.json, TD-TC-029841.step2.timeout-reversal.json<br>TC-029869 → TD-TC-029869.step1.purchase.json, TD-TC-029869.step2.timeout-reversal.json<br>TC-029897 → TD-TC-029897.step1.purchase.json, TD-TC-029897.step2.timeout-reversal.json<br>TC-029925 → TD-TC-029925.step1.purchase.json, TD-TC-029925.step2.timeout-reversal.json<br>TC-030005 → TD-TC-030005.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029746** (BR43_TS2_TC16)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-029746.step1.purchase.json`, `TD-TC-029746.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-029746.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

40

</td>
<td align="left" valign="top">

**Main**<br>`TC-029797`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TC-029797; the validator cites the credit list (10.1.2), but ATL105 2026-3 PDF p.104 (10.3.2) lists only Purchase, Merchandise Return/Refund and Time-out Reversal for PINless POS Debit, so the premise has an ATL105 basis (Chapter 10, G-09).<br><br>**Conclusion:** negative premise grounded in ATL105<br><br>**Recorded review:** `2b344603`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029797** (BR43_TS3_TC30)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Bank of America PayPoint PINless POS Debit card (transaction not supported) → declined<br>**File:** `TD-TC-029797.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (C001) on a PINless POS Debit card → declined` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TC-029797; the validator cites the credit list (10.1.2), but ATL105 2026-3 PDF p.104 (10.3.2) lists only Purchase, Merchandise Return/Refund and Time-out Reversal for PINless POS Debit, so the premise has an ATL105 basis (Chapter 10, G-09).<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** negative premise grounded in ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

41

</td>
<td align="left" valign="top">

**Main**<br>`TC-029714`<br>Step `2`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): opened TD-TC-029714 step 2; the different terminal is a generated environment value, recorded as not a test data defect by the part D ba_dev_filter decision for C-07 (G-14).<br><br>**Conclusion:** terminal set up by BUYPASS for execution<br><br>**Recorded review:** `143f597f`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_pinless_debit/Bank_of_America_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029714** (BR43_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-029714.step1.purchase.json`, `TD-TC-029714.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Terminal Identifier (step 2)`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TD-TC-029714 step 2; the different terminal is a generated environment value, recorded as not a test data defect by the part D ba_dev_filter decision for C-07 (G-14).<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** terminal set up by BUYPASS for execution

</td>
</tr>
</tbody>
</table>
