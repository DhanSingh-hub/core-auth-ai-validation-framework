# Run Set 30-11-2026: Defect Sheet (Interlink PINless, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/interlink_pinless_debit/test_cases/test_cases.jsonl>) (279 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/interlink_pinless_debit/test_data>) (383 files)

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

**Main:** `atl105-full-generated-f9c5eb4d0a`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `interlink_pinless_debit:main:20261201-154302-110d23` (status `finalized`)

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

**Main:** [Interlink_PINless_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/interlink_pinless_debit/Interlink_PINless_Defect_Demo_Sheet.md>) · easy-read: [Interlink_PINless_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/interlink_pinless_debit/Interlink_PINless_Defect_Sheet_Easy_Read.md>)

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

11-26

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

27-28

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (15 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

11-26

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (2 results)

</td>
<td align="left" valign="top">

27-28

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

6 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 2 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `interlink_pinless_debit@20261201-154302-110d23`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**63 TCs** (Main)<br>TC-033817 → TD-TC-033817.step1.purchase.json, TD-TC-033817.step2.timeout-reversal.json<br>TC-033821 → TD-TC-033821.step1.purchase.json, TD-TC-033821.step2.timeout-reversal.json<br>TC-033822 → TD-TC-033822.step1.purchase.json, TD-TC-033822.step2.timeout-reversal.json, TD-TC-033822.step3.timeout-reversal.json<br>TC-033823 → TD-TC-033823.step1.purchase.json, TD-TC-033823.step2.timeout-reversal.json<br>TC-033824 → TD-TC-033824.step1.purchase.json, TD-TC-033824.step2.timeout-reversal.json<br>TC-033825 → TD-TC-033825.step1.purchase.json, TD-TC-033825.step2.timeout-reversal.json<br>TC-033826 → TD-TC-033826.step1.purchase.json, TD-TC-033826.step2.timeout-reversal.json, TD-TC-033826.step3.timeout-reversal.json, TD-TC-033826.step4.timeout-reversal.json<br>TC-033848 → TD-TC-033848.step1.purchase.json, TD-TC-033848.step2.timeout-reversal.json<br>TC-033849 → TD-TC-033849.step1.purchase.json, TD-TC-033849.step2.timeout-reversal.json<br>TC-033854 → TD-TC-033854.step1.purchase.json, TD-TC-033854.step2.timeout-reversal.json<br>TC-033855 → TD-TC-033855.step1.purchase.json, TD-TC-033855.step2.timeout-reversal.json, TD-TC-033855.step3.timeout-reversal.json<br>TC-033856 → TD-TC-033856.step1.purchase.json, TD-TC-033856.step2.timeout-reversal.json<br>TC-033857 → TD-TC-033857.step1.purchase.json, TD-TC-033857.step2.timeout-reversal.json<br>TC-033858 → TD-TC-033858.step1.purchase.json, TD-TC-033858.step2.timeout-reversal.json<br>TC-033859 → TD-TC-033859.step1.purchase.json, TD-TC-033859.step2.timeout-reversal.json, TD-TC-033859.step3.timeout-reversal.json, TD-TC-033859.step4.timeout-reversal.json<br>TC-033878 → TD-TC-033878.step1.purchase.json, TD-TC-033878.step2.timeout-reversal.json<br>TC-033879 → TD-TC-033879.step1.purchase.json, TD-TC-033879.step2.timeout-reversal.json<br>TC-033883 → TD-TC-033883.step1.purchase.json, TD-TC-033883.step2.timeout-reversal.json<br>TC-033884 → TD-TC-033884.step1.purchase.json, TD-TC-033884.step2.timeout-reversal.json, TD-TC-033884.step3.timeout-reversal.json<br>TC-033885 → TD-TC-033885.step1.purchase.json, TD-TC-033885.step2.timeout-reversal.json<br>TC-033886 → TD-TC-033886.step1.purchase.json, TD-TC-033886.step2.timeout-reversal.json<br>TC-033887 → TD-TC-033887.step1.purchase.json, TD-TC-033887.step2.timeout-reversal.json<br>TC-033888 → TD-TC-033888.step1.purchase.json, TD-TC-033888.step2.timeout-reversal.json, TD-TC-033888.step3.timeout-reversal.json, TD-TC-033888.step4.timeout-reversal.json<br>TC-033915 → TD-TC-033915.step1.purchase.json, TD-TC-033915.step2.timeout-reversal.json<br>TC-033916 → TD-TC-033916.step1.purchase.json, TD-TC-033916.step2.timeout-reversal.json<br>TC-033920 → TD-TC-033920.step1.purchase.json, TD-TC-033920.step2.timeout-reversal.json<br>TC-033921 → TD-TC-033921.step1.purchase.json, TD-TC-033921.step2.timeout-reversal.json, TD-TC-033921.step3.timeout-reversal.json<br>TC-033922 → TD-TC-033922.step1.purchase.json, TD-TC-033922.step2.timeout-reversal.json<br>TC-033923 → TD-TC-033923.step1.purchase.json, TD-TC-033923.step2.timeout-reversal.json<br>TC-033924 → TD-TC-033924.step1.purchase.json, TD-TC-033924.step2.timeout-reversal.json<br>TC-033925 → TD-TC-033925.step1.purchase.json, TD-TC-033925.step2.timeout-reversal.json, TD-TC-033925.step3.timeout-reversal.json, TD-TC-033925.step4.timeout-reversal.json<br>TC-033943 → TD-TC-033943.step1.purchase.json, TD-TC-033943.step2.timeout-reversal.json<br>TC-033944 → TD-TC-033944.step1.purchase.json, TD-TC-033944.step2.timeout-reversal.json<br>TC-033948 → TD-TC-033948.step1.purchase.json, TD-TC-033948.step2.timeout-reversal.json<br>TC-033949 → TD-TC-033949.step1.purchase.json, TD-TC-033949.step2.timeout-reversal.json, TD-TC-033949.step3.timeout-reversal.json<br>TC-033950 → TD-TC-033950.step1.purchase.json, TD-TC-033950.step2.timeout-reversal.json<br>TC-033951 → TD-TC-033951.step1.purchase.json, TD-TC-033951.step2.timeout-reversal.json<br>TC-033952 → TD-TC-033952.step1.purchase.json, TD-TC-033952.step2.timeout-reversal.json<br>TC-033953 → TD-TC-033953.step1.purchase.json, TD-TC-033953.step2.timeout-reversal.json, TD-TC-033953.step3.timeout-reversal.json, TD-TC-033953.step4.timeout-reversal.json<br>TC-033971 → TD-TC-033971.step1.purchase.json, TD-TC-033971.step2.timeout-reversal.json<br>TC-033972 → TD-TC-033972.step1.purchase.json, TD-TC-033972.step2.timeout-reversal.json<br>TC-033976 → TD-TC-033976.step1.purchase.json, TD-TC-033976.step2.timeout-reversal.json<br>TC-033977 → TD-TC-033977.step1.purchase.json, TD-TC-033977.step2.timeout-reversal.json, TD-TC-033977.step3.timeout-reversal.json<br>TC-033978 → TD-TC-033978.step1.purchase.json, TD-TC-033978.step2.timeout-reversal.json<br>TC-033979 → TD-TC-033979.step1.purchase.json, TD-TC-033979.step2.timeout-reversal.json<br>TC-033980 → TD-TC-033980.step1.purchase.json, TD-TC-033980.step2.timeout-reversal.json<br>TC-033981 → TD-TC-033981.step1.purchase.json, TD-TC-033981.step2.timeout-reversal.json, TD-TC-033981.step3.timeout-reversal.json, TD-TC-033981.step4.timeout-reversal.json<br>TC-033999 → TD-TC-033999.step1.purchase.json, TD-TC-033999.step2.timeout-reversal.json<br>TC-034000 → TD-TC-034000.step1.purchase.json, TD-TC-034000.step2.timeout-reversal.json<br>TC-034003 → TD-TC-034003.step1.purchase.json, TD-TC-034003.step2.timeout-reversal.json<br>TC-034004 → TD-TC-034004.step1.purchase.json, TD-TC-034004.step2.timeout-reversal.json, TD-TC-034004.step3.timeout-reversal.json<br>TC-034005 → TD-TC-034005.step1.purchase.json, TD-TC-034005.step2.timeout-reversal.json<br>TC-034006 → TD-TC-034006.step1.purchase.json, TD-TC-034006.step2.timeout-reversal.json<br>TC-034007 → TD-TC-034007.step1.purchase.json, TD-TC-034007.step2.timeout-reversal.json<br>TC-034008 → TD-TC-034008.step1.purchase.json, TD-TC-034008.step2.timeout-reversal.json, TD-TC-034008.step3.timeout-reversal.json, TD-TC-034008.step4.timeout-reversal.json<br>TC-034027 → TD-TC-034027.step1.purchase.json, TD-TC-034027.step2.timeout-reversal.json<br>TC-034028 → TD-TC-034028.step1.purchase.json, TD-TC-034028.step2.timeout-reversal.json<br>TC-034032 → TD-TC-034032.step1.purchase.json, TD-TC-034032.step2.timeout-reversal.json<br>TC-034033 → TD-TC-034033.step1.purchase.json, TD-TC-034033.step2.timeout-reversal.json, TD-TC-034033.step3.timeout-reversal.json<br>TC-034034 → TD-TC-034034.step1.purchase.json, TD-TC-034034.step2.timeout-reversal.json<br>TC-034035 → TD-TC-034035.step1.purchase.json, TD-TC-034035.step2.timeout-reversal.json<br>TC-034036 → TD-TC-034036.step1.purchase.json, TD-TC-034036.step2.timeout-reversal.json<br>TC-034037 → TD-TC-034037.step1.purchase.json, TD-TC-034037.step2.timeout-reversal.json, TD-TC-034037.step3.timeout-reversal.json, TD-TC-034037.step4.timeout-reversal.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>**What the checker reports:** Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '0231' (February 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3102'; the file repeats '0231', which read as YYMM is month '31' - not a valid month.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-033816.<br><br>**Fix:** A value that meets: Follow-on transaction: expiry as YYMM only (original MMYY 0231 → 3102).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/interlink_pinless_debit/Interlink_PINless_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033817** (BR55_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-033817.step1.purchase.json`, `TD-TC-033817.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-033817.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5533713415372237`**<br>• **Card Discretionary Block Data** = **`0231`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`338171`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-033817.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5533713415372237`**<br>• **Card Discretionary Block Data** = **`0231`** ⚠️<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`338171`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '0231' (February 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3102'; the file repeats '0231', which read as YYMM is month '31' - not a valid month. ⚠️<br>• **Actual** = `0231` ⚠️<br>• **Expected** = `CardDiscretionaryBlockData` = `3102` - the expiry as YYMM (the original's MMYY `0231` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** A value that meets: Follow-on transaction: expiry as YYMM only (original MMYY 0231 → 3102).<br><br>**Check by hand:** step 2, [TD-TC-033817.step2.timeout-reversal.json line 15](<../../../../30_11_11_full_run/interlink_pinless_debit/test_data/TD-TC-033817.step2.timeout-reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**19 TCs** (Main)<br>TC-033865 → TD-TC-033865.json<br>TC-033893 → TD-TC-033893.json<br>TC-033898 → TD-TC-033898.json<br>TC-033900 → TD-TC-033900.json<br>TC-033902 → TD-TC-033902.json<br>TC-033930 → TD-TC-033930.json<br>TC-033958 → TD-TC-033958.json<br>TC-033986 → TD-TC-033986.json<br>TC-034013 → TD-TC-034013.json<br>TC-034042 → TD-TC-034042.json<br>TC-034047 → TD-TC-034047.json<br>TC-034051 → TD-TC-034051.json<br>TC-034054 → TD-TC-034054.json<br>TC-034057 → TD-TC-034057.json<br>TC-034060 → TD-TC-034060.json<br>TC-034063 → TD-TC-034063.json<br>TC-034066 → TD-TC-034066.json<br>TC-034069 → TD-TC-034069.json<br>TC-034109 → TD-TC-034109.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-033834.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/interlink_pinless_debit/Interlink_PINless_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033865** (BR55_TS2_TC32)<br>**Name:** *"BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** Response / oracle check: Purchase/Capture → declined (issuer decline)<br>**File:** `TD-TC-033865.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5144841003440370`**<br>• **Card Discretionary Block Data** = **`321120140170842`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`338651`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-033865.json line 10](<../../../../30_11_11_full_run/interlink_pinless_debit/test_data/TD-TC-033865.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**6 TCs** (Main)<br>TC-033999 → TD-TC-033999.step1.purchase.json, TD-TC-033999.step2.timeout-reversal.json<br>TC-034000 → TD-TC-034000.step1.purchase.json, TD-TC-034000.step2.timeout-reversal.json<br>TC-034004 → TD-TC-034004.step1.purchase.json, TD-TC-034004.step2.timeout-reversal.json, TD-TC-034004.step3.timeout-reversal.json<br>TC-034005 → TD-TC-034005.step1.purchase.json, TD-TC-034005.step2.timeout-reversal.json<br>TC-034013 → TD-TC-034013.json<br>TC-034066 → TD-TC-034066.json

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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/interlink_pinless_debit/Interlink_PINless_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033999** (BR55_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-033999.step1.purchase.json`, `TD-TC-033999.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-033999.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5568521575978448`**<br>• **Card Discretionary Block Data** = **`0431`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`339991`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-033999.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5568521575978448`**<br>• **Card Discretionary Block Data** = **`0431`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-033999.step1.purchase.json line 27](<../../../../30_11_11_full_run/interlink_pinless_debit/test_data/TD-TC-033999.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**54 TCs** (Main)<br>TC-033817 → TD-TC-033817.step1.purchase.json, TD-TC-033817.step2.timeout-reversal.json<br>TC-033821 → TD-TC-033821.step1.purchase.json, TD-TC-033821.step2.timeout-reversal.json<br>TC-033822 → TD-TC-033822.step1.purchase.json, TD-TC-033822.step2.timeout-reversal.json, TD-TC-033822.step3.timeout-reversal.json<br>TC-033823 → TD-TC-033823.step1.purchase.json, TD-TC-033823.step2.timeout-reversal.json<br>TC-033824 → TD-TC-033824.step1.purchase.json, TD-TC-033824.step2.timeout-reversal.json<br>TC-033825 → TD-TC-033825.step1.purchase.json, TD-TC-033825.step2.timeout-reversal.json<br>TC-033826 → TD-TC-033826.step1.purchase.json, TD-TC-033826.step2.timeout-reversal.json, TD-TC-033826.step3.timeout-reversal.json, TD-TC-033826.step4.timeout-reversal.json<br>TC-033827 → TD-TC-033827.step1.purchase.json, TD-TC-033827.step2.totals.json<br>TC-033848 → TD-TC-033848.step1.purchase.json, TD-TC-033848.step2.timeout-reversal.json<br>TC-033849 → TD-TC-033849.step1.purchase.json, TD-TC-033849.step2.timeout-reversal.json<br>TC-033854 → TD-TC-033854.step1.purchase.json, TD-TC-033854.step2.timeout-reversal.json<br>TC-033855 → TD-TC-033855.step1.purchase.json, TD-TC-033855.step2.timeout-reversal.json, TD-TC-033855.step3.timeout-reversal.json<br>TC-033856 → TD-TC-033856.step1.purchase.json, TD-TC-033856.step2.timeout-reversal.json<br>TC-033857 → TD-TC-033857.step1.purchase.json, TD-TC-033857.step2.timeout-reversal.json<br>TC-033858 → TD-TC-033858.step1.purchase.json, TD-TC-033858.step2.timeout-reversal.json<br>TC-033859 → TD-TC-033859.step1.purchase.json, TD-TC-033859.step2.timeout-reversal.json, TD-TC-033859.step3.timeout-reversal.json, TD-TC-033859.step4.timeout-reversal.json<br>TC-033860 → TD-TC-033860.step1.purchase.json, TD-TC-033860.step2.totals.json<br>TC-033878 → TD-TC-033878.step1.purchase.json, TD-TC-033878.step2.timeout-reversal.json<br>TC-033879 → TD-TC-033879.step1.purchase.json, TD-TC-033879.step2.timeout-reversal.json<br>TC-033883 → TD-TC-033883.step1.purchase.json, TD-TC-033883.step2.timeout-reversal.json<br>TC-033884 → TD-TC-033884.step1.purchase.json, TD-TC-033884.step2.timeout-reversal.json, TD-TC-033884.step3.timeout-reversal.json<br>TC-033885 → TD-TC-033885.step1.purchase.json, TD-TC-033885.step2.timeout-reversal.json<br>TC-033886 → TD-TC-033886.step1.purchase.json, TD-TC-033886.step2.timeout-reversal.json<br>TC-033887 → TD-TC-033887.step1.purchase.json, TD-TC-033887.step2.timeout-reversal.json<br>TC-033888 → TD-TC-033888.step1.purchase.json, TD-TC-033888.step2.timeout-reversal.json, TD-TC-033888.step3.timeout-reversal.json, TD-TC-033888.step4.timeout-reversal.json<br>TC-033889 → TD-TC-033889.step1.purchase.json, TD-TC-033889.step2.totals.json<br>TC-033915 → TD-TC-033915.step1.purchase.json, TD-TC-033915.step2.timeout-reversal.json<br>TC-033916 → TD-TC-033916.step1.purchase.json, TD-TC-033916.step2.timeout-reversal.json<br>TC-033920 → TD-TC-033920.step1.purchase.json, TD-TC-033920.step2.timeout-reversal.json<br>TC-033921 → TD-TC-033921.step1.purchase.json, TD-TC-033921.step2.timeout-reversal.json, TD-TC-033921.step3.timeout-reversal.json<br>TC-033922 → TD-TC-033922.step1.purchase.json, TD-TC-033922.step2.timeout-reversal.json<br>TC-033923 → TD-TC-033923.step1.purchase.json, TD-TC-033923.step2.timeout-reversal.json<br>TC-033924 → TD-TC-033924.step1.purchase.json, TD-TC-033924.step2.timeout-reversal.json<br>TC-033925 → TD-TC-033925.step1.purchase.json, TD-TC-033925.step2.timeout-reversal.json, TD-TC-033925.step3.timeout-reversal.json, TD-TC-033925.step4.timeout-reversal.json<br>TC-033926 → TD-TC-033926.step1.purchase.json, TD-TC-033926.step2.totals.json<br>TC-034027 → TD-TC-034027.step1.purchase.json, TD-TC-034027.step2.timeout-reversal.json<br>TC-034028 → TD-TC-034028.step1.purchase.json, TD-TC-034028.step2.timeout-reversal.json<br>TC-034032 → TD-TC-034032.step1.purchase.json, TD-TC-034032.step2.timeout-reversal.json<br>TC-034033 → TD-TC-034033.step1.purchase.json, TD-TC-034033.step2.timeout-reversal.json, TD-TC-034033.step3.timeout-reversal.json<br>TC-034034 → TD-TC-034034.step1.purchase.json, TD-TC-034034.step2.timeout-reversal.json<br>TC-034035 → TD-TC-034035.step1.purchase.json, TD-TC-034035.step2.timeout-reversal.json<br>TC-034036 → TD-TC-034036.step1.purchase.json, TD-TC-034036.step2.timeout-reversal.json<br>TC-034037 → TD-TC-034037.step1.purchase.json, TD-TC-034037.step2.timeout-reversal.json, TD-TC-034037.step3.timeout-reversal.json, TD-TC-034037.step4.timeout-reversal.json<br>TC-034038 → TD-TC-034038.step1.purchase.json, TD-TC-034038.step2.totals.json<br>TC-034045 → TD-TC-034045.step1.return.json, TD-TC-034045.step2.totals.json<br>TC-034049 → TD-TC-034049.step1.return.json, TD-TC-034049.step2.totals.json<br>TC-034053 → TD-TC-034053.step1.return.json, TD-TC-034053.step2.totals.json<br>TC-034056 → TD-TC-034056.step1.return.json, TD-TC-034056.step2.totals.json<br>TC-034068 → TD-TC-034068.step1.return.json, TD-TC-034068.step2.totals.json<br>TC-034100 → TD-TC-034100.json<br>TC-034101 → TD-TC-034101.json<br>TC-034102 → TD-TC-034102.json<br>TC-034105 → TD-TC-034105.json<br>TC-034106 → TD-TC-034106.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card read from the chip or stripe, but the card data is only an MMYY expiry)<br>`D-13`

</td>
<td align="left" valign="top">

**Card read from the chip or stripe, but the card data is only an MMYY expiry.**<br><br>**What the checker reports:** '0231' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-033816.<br><br>**Fix:** A value that meets: AN, variable length 51.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=79>)<br>
**ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=80>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/interlink_pinless_debit/Interlink_PINless_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033817** (BR55_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-033817.step1.purchase.json`, `TD-TC-033817.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-033817.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5533713415372237`**<br>• **Card Discretionary Block Data** = **`0231`** ⚠️<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`338171`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-033817.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5533713415372237`**<br>• **Card Discretionary Block Data** = **`0231`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`338171`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0231' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. ⚠️<br>• **Actual** = `0231` ⚠️<br>• **Expected** = `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.<br><br>**Corrected version.** A value that meets: AN, variable length 51.<br><br>**Check by hand:** step 1, [TD-TC-033817.step1.purchase.json line 15](<../../../../30_11_11_full_run/interlink_pinless_debit/test_data/TD-TC-033817.step1.purchase.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**172 TCs** (Main)<br>TC-033805 → TD-TC-033805.json<br>TC-033806 → TD-TC-033806.json<br>TC-033807 → TD-TC-033807.json<br>TC-033808 → TD-TC-033808.json<br>TC-033809 → TD-TC-033809.json<br>TC-033810 → TD-TC-033810.json<br>TC-033811 → TD-TC-033811.json<br>TC-033812 → TD-TC-033812.json<br>TC-033813 → TD-TC-033813.json<br>TC-033814 → TD-TC-033814.json<br>TC-033815 → TD-TC-033815.json<br>TC-033818 → TD-TC-033818.json<br>TC-033819 → TD-TC-033819.json<br>TC-033820 → TD-TC-033820.json<br>TC-033828 → TD-TC-033828.json<br>TC-033829 → TD-TC-033829.json<br>TC-033830 → TD-TC-033830.json<br>TC-033831 → TD-TC-033831.json<br>TC-033832 → TD-TC-033832.json<br>TC-033833 → TD-TC-033833.json<br>TC-033835 → TD-TC-033835.json<br>TC-033836 → TD-TC-033836.json<br>TC-033837 → TD-TC-033837.json<br>TC-033838 → TD-TC-033838.json<br>TC-033839 → TD-TC-033839.json<br>TC-033840 → TD-TC-033840.json<br>TC-033841 → TD-TC-033841.json<br>TC-033842 → TD-TC-033842.json<br>TC-033843 → TD-TC-033843.json<br>TC-033844 → TD-TC-033844.json<br>TC-033845 → TD-TC-033845.json<br>TC-033846 → TD-TC-033846.json<br>TC-033847 → TD-TC-033847.json<br>TC-033850 → TD-TC-033850.json<br>TC-033851 → TD-TC-033851.json<br>TC-033852 → TD-TC-033852.json<br>TC-033853 → TD-TC-033853.json<br>TC-033861 → TD-TC-033861.json<br>TC-033862 → TD-TC-033862.json<br>TC-033863 → TD-TC-033863.json<br>TC-033864 → TD-TC-033864.json<br>TC-033866 → TD-TC-033866.json<br>TC-033867 → TD-TC-033867.json<br>TC-033869 → TD-TC-033869.json<br>TC-033870 → TD-TC-033870.json<br>TC-033871 → TD-TC-033871.json<br>TC-033872 → TD-TC-033872.json<br>TC-033874 → TD-TC-033874.json<br>TC-033875 → TD-TC-033875.json<br>TC-033876 → TD-TC-033876.json<br>TC-033877 → TD-TC-033877.json<br>TC-033880 → TD-TC-033880.json<br>TC-033882 → TD-TC-033882.json<br>TC-033890 → TD-TC-033890.json<br>TC-033891 → TD-TC-033891.json<br>TC-033892 → TD-TC-033892.json<br>TC-033895 → TD-TC-033895.json<br>TC-033896 → TD-TC-033896.json<br>TC-033897 → TD-TC-033897.json<br>TC-033899 → TD-TC-033899.json<br>TC-033901 → TD-TC-033901.json<br>TC-033903 → TD-TC-033903.json<br>TC-033904 → TD-TC-033904.json<br>TC-033906 → TD-TC-033906.json<br>TC-033907 → TD-TC-033907.json<br>TC-033908 → TD-TC-033908.json<br>TC-033909 → TD-TC-033909.json<br>TC-033911 → TD-TC-033911.json<br>TC-033912 → TD-TC-033912.json<br>TC-033913 → TD-TC-033913.json<br>TC-033914 → TD-TC-033914.json<br>TC-033917 → TD-TC-033917.json<br>TC-033919 → TD-TC-033919.json<br>TC-033927 → TD-TC-033927.json<br>TC-033928 → TD-TC-033928.json<br>TC-033929 → TD-TC-033929.json<br>TC-033932 → TD-TC-033932.json<br>TC-033934 → TD-TC-033934.json<br>TC-033935 → TD-TC-033935.json<br>TC-033936 → TD-TC-033936.json<br>TC-033937 → TD-TC-033937.json<br>TC-033939 → TD-TC-033939.json<br>TC-033940 → TD-TC-033940.json<br>TC-033941 → TD-TC-033941.json<br>TC-033942 → TD-TC-033942.json<br>TC-033945 → TD-TC-033945.json<br>TC-033947 → TD-TC-033947.json<br>TC-033955 → TD-TC-033955.json<br>TC-033956 → TD-TC-033956.json<br>TC-033957 → TD-TC-033957.json<br>TC-033960 → TD-TC-033960.json<br>TC-033962 → TD-TC-033962.json<br>TC-033963 → TD-TC-033963.json<br>TC-033964 → TD-TC-033964.json<br>TC-033965 → TD-TC-033965.json<br>TC-033967 → TD-TC-033967.json<br>TC-033968 → TD-TC-033968.json<br>TC-033969 → TD-TC-033969.json<br>TC-033970 → TD-TC-033970.json<br>TC-033973 → TD-TC-033973.json<br>TC-033975 → TD-TC-033975.json<br>TC-033983 → TD-TC-033983.json<br>TC-033984 → TD-TC-033984.json<br>TC-033985 → TD-TC-033985.json<br>TC-033988 → TD-TC-033988.json<br>TC-033990 → TD-TC-033990.json<br>TC-033991 → TD-TC-033991.json<br>TC-033992 → TD-TC-033992.json<br>TC-033993 → TD-TC-033993.json<br>TC-033995 → TD-TC-033995.json<br>TC-033996 → TD-TC-033996.json<br>TC-033997 → TD-TC-033997.json<br>TC-033998 → TD-TC-033998.json<br>TC-034001 → TD-TC-034001.json<br>TC-034002 → TD-TC-034002.json<br>TC-034010 → TD-TC-034010.json<br>TC-034011 → TD-TC-034011.json<br>TC-034015 → TD-TC-034015.json<br>TC-034016 → TD-TC-034016.json<br>TC-034018 → TD-TC-034018.json<br>TC-034019 → TD-TC-034019.json<br>TC-034020 → TD-TC-034020.json<br>TC-034021 → TD-TC-034021.json<br>TC-034023 → TD-TC-034023.json<br>TC-034024 → TD-TC-034024.json<br>TC-034025 → TD-TC-034025.json<br>TC-034026 → TD-TC-034026.json<br>TC-034029 → TD-TC-034029.json<br>TC-034031 → TD-TC-034031.json<br>TC-034039 → TD-TC-034039.json<br>TC-034040 → TD-TC-034040.json<br>TC-034041 → TD-TC-034041.json<br>TC-034044 → TD-TC-034044.json<br>TC-034046 → TD-TC-034046.json<br>TC-034048 → TD-TC-034048.json<br>TC-034050 → TD-TC-034050.json<br>TC-034052 → TD-TC-034052.json<br>TC-034055 → TD-TC-034055.json<br>TC-034058 → TD-TC-034058.json<br>TC-034061 → TD-TC-034061.json<br>TC-034064 → TD-TC-034064.json<br>TC-034067 → TD-TC-034067.json<br>TC-034070 → TD-TC-034070.json<br>TC-034071 → TD-TC-034071.json<br>TC-034072 → TD-TC-034072.json<br>TC-034073 → TD-TC-034073.json<br>TC-034074 → TD-TC-034074.json<br>TC-034075 → TD-TC-034075.json<br>TC-034076 → TD-TC-034076.json<br>TC-034077 → TD-TC-034077.json<br>TC-034078 → TD-TC-034078.json<br>TC-034079 → TD-TC-034079.json<br>TC-034080 → TD-TC-034080.json<br>TC-034081 → TD-TC-034081.json<br>TC-034082 → TD-TC-034082.json<br>TC-034083 → TD-TC-034083.json<br>TC-034084 → TD-TC-034084.json<br>TC-034085 → TD-TC-034085.json<br>TC-034086 → TD-TC-034086.json<br>TC-034087 → TD-TC-034087.json<br>TC-034088 → TD-TC-034088.json<br>TC-034089 → TD-TC-034089.json<br>TC-034090 → TD-TC-034090.json<br>TC-034091 → TD-TC-034091.json<br>TC-034092 → TD-TC-034092.json<br>TC-034093 → TD-TC-034093.json<br>TC-034094 → TD-TC-034094.json<br>TC-034095 → TD-TC-034095.json<br>TC-034096 → TD-TC-034096.json<br>TC-034097 → TD-TC-034097.json<br>TC-034098 → TD-TC-034098.json<br>TC-034099 → TD-TC-034099.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-033804.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/interlink_pinless_debit/Interlink_PINless_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033805** (BR55_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-033805.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5532503856898316`**<br>• **Card Discretionary Block Data** = **`30082018279470563412`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`338051`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-033805.json line 10](<../../../../30_11_11_full_run/interlink_pinless_debit/test_data/TD-TC-033805.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**21 TCs** (Main)<br>TC-033988 → TD-TC-033988.json<br>TC-033990 → TD-TC-033990.json<br>TC-033991 → TD-TC-033991.json<br>TC-033992 → TD-TC-033992.json<br>TC-033993 → TD-TC-033993.json<br>TC-033995 → TD-TC-033995.json<br>TC-033996 → TD-TC-033996.json<br>TC-033997 → TD-TC-033997.json<br>TC-033998 → TD-TC-033998.json<br>TC-034001 → TD-TC-034001.json<br>TC-034002 → TD-TC-034002.json<br>TC-034003 → TD-TC-034003.step1.purchase.json, TD-TC-034003.step2.timeout-reversal.json<br>TC-034006 → TD-TC-034006.step1.purchase.json, TD-TC-034006.step2.timeout-reversal.json<br>TC-034007 → TD-TC-034007.step1.purchase.json, TD-TC-034007.step2.timeout-reversal.json<br>TC-034008 → TD-TC-034008.step1.purchase.json, TD-TC-034008.step2.timeout-reversal.json, TD-TC-034008.step3.timeout-reversal.json, TD-TC-034008.step4.timeout-reversal.json<br>TC-034009 → TD-TC-034009.step1.purchase.json, TD-TC-034009.step2.totals.json<br>TC-034010 → TD-TC-034010.json<br>TC-034011 → TD-TC-034011.json<br>TC-034015 → TD-TC-034015.json<br>TC-034064 → TD-TC-034064.json<br>TC-034065 → TD-TC-034065.step1.return.json, TD-TC-034065.step2.totals.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/interlink_pinless_debit/Interlink_PINless_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033988** (BR55_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-033988.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5562789064284117`**<br>• **Card Discretionary Block Data** = **`0431`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`339881`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-033988.json line 58](<../../../../30_11_11_full_run/interlink_pinless_debit/test_data/TD-TC-033988.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-033899 → TD-TC-033899.json<br>TC-033901 → TD-TC-033901.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/interlink_pinless_debit/Interlink_PINless_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033899** (BR55_TS3_TC29)<br>**Name:** *"BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-033899.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5564095779829263`**<br>• **Card Discretionary Block Data** = **`3109`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`338991`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a reversal. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-033899.json line 23](<../../../../30_11_11_full_run/interlink_pinless_debit/test_data/TD-TC-033899.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**67 TCs** (Main)<br>TC-033821 → TD-TC-033821.step1.purchase.json, TD-TC-033821.step2.timeout-reversal.json<br>TC-033822 → TD-TC-033822.step1.purchase.json, TD-TC-033822.step2.timeout-reversal.json, TD-TC-033822.step3.timeout-reversal.json<br>TC-033824 → TD-TC-033824.step1.purchase.json, TD-TC-033824.step2.timeout-reversal.json<br>TC-033825 → TD-TC-033825.step1.purchase.json, TD-TC-033825.step2.timeout-reversal.json<br>TC-033826 → TD-TC-033826.step1.purchase.json, TD-TC-033826.step2.timeout-reversal.json, TD-TC-033826.step3.timeout-reversal.json, TD-TC-033826.step4.timeout-reversal.json<br>TC-033854 → TD-TC-033854.step1.purchase.json, TD-TC-033854.step2.timeout-reversal.json<br>TC-033855 → TD-TC-033855.step1.purchase.json, TD-TC-033855.step2.timeout-reversal.json, TD-TC-033855.step3.timeout-reversal.json<br>TC-033857 → TD-TC-033857.step1.purchase.json, TD-TC-033857.step2.timeout-reversal.json<br>TC-033858 → TD-TC-033858.step1.purchase.json, TD-TC-033858.step2.timeout-reversal.json<br>TC-033859 → TD-TC-033859.step1.purchase.json, TD-TC-033859.step2.timeout-reversal.json, TD-TC-033859.step3.timeout-reversal.json, TD-TC-033859.step4.timeout-reversal.json<br>TC-033883 → TD-TC-033883.step1.purchase.json, TD-TC-033883.step2.timeout-reversal.json<br>TC-033884 → TD-TC-033884.step1.purchase.json, TD-TC-033884.step2.timeout-reversal.json, TD-TC-033884.step3.timeout-reversal.json<br>TC-033886 → TD-TC-033886.step1.purchase.json, TD-TC-033886.step2.timeout-reversal.json<br>TC-033887 → TD-TC-033887.step1.purchase.json, TD-TC-033887.step2.timeout-reversal.json<br>TC-033888 → TD-TC-033888.step1.purchase.json, TD-TC-033888.step2.timeout-reversal.json, TD-TC-033888.step3.timeout-reversal.json, TD-TC-033888.step4.timeout-reversal.json<br>TC-033901 → TD-TC-033901.json<br>TC-033903 → TD-TC-033903.json<br>TC-033920 → TD-TC-033920.step1.purchase.json, TD-TC-033920.step2.timeout-reversal.json<br>TC-033921 → TD-TC-033921.step1.purchase.json, TD-TC-033921.step2.timeout-reversal.json, TD-TC-033921.step3.timeout-reversal.json<br>TC-033923 → TD-TC-033923.step1.purchase.json, TD-TC-033923.step2.timeout-reversal.json<br>TC-033924 → TD-TC-033924.step1.purchase.json, TD-TC-033924.step2.timeout-reversal.json<br>TC-033925 → TD-TC-033925.step1.purchase.json, TD-TC-033925.step2.timeout-reversal.json, TD-TC-033925.step3.timeout-reversal.json, TD-TC-033925.step4.timeout-reversal.json<br>TC-033948 → TD-TC-033948.step1.purchase.json, TD-TC-033948.step2.timeout-reversal.json<br>TC-033949 → TD-TC-033949.step1.purchase.json, TD-TC-033949.step2.timeout-reversal.json, TD-TC-033949.step3.timeout-reversal.json<br>TC-033951 → TD-TC-033951.step1.purchase.json, TD-TC-033951.step2.timeout-reversal.json<br>TC-033952 → TD-TC-033952.step1.purchase.json, TD-TC-033952.step2.timeout-reversal.json<br>TC-033953 → TD-TC-033953.step1.purchase.json, TD-TC-033953.step2.timeout-reversal.json, TD-TC-033953.step3.timeout-reversal.json, TD-TC-033953.step4.timeout-reversal.json<br>TC-033976 → TD-TC-033976.step1.purchase.json, TD-TC-033976.step2.timeout-reversal.json<br>TC-033977 → TD-TC-033977.step1.purchase.json, TD-TC-033977.step2.timeout-reversal.json, TD-TC-033977.step3.timeout-reversal.json<br>TC-033979 → TD-TC-033979.step1.purchase.json, TD-TC-033979.step2.timeout-reversal.json<br>TC-033980 → TD-TC-033980.step1.purchase.json, TD-TC-033980.step2.timeout-reversal.json<br>TC-033981 → TD-TC-033981.step1.purchase.json, TD-TC-033981.step2.timeout-reversal.json, TD-TC-033981.step3.timeout-reversal.json, TD-TC-033981.step4.timeout-reversal.json<br>TC-034003 → TD-TC-034003.step1.purchase.json, TD-TC-034003.step2.timeout-reversal.json<br>TC-034004 → TD-TC-034004.step1.purchase.json, TD-TC-034004.step2.timeout-reversal.json, TD-TC-034004.step3.timeout-reversal.json<br>TC-034006 → TD-TC-034006.step1.purchase.json, TD-TC-034006.step2.timeout-reversal.json<br>TC-034007 → TD-TC-034007.step1.purchase.json, TD-TC-034007.step2.timeout-reversal.json<br>TC-034008 → TD-TC-034008.step1.purchase.json, TD-TC-034008.step2.timeout-reversal.json, TD-TC-034008.step3.timeout-reversal.json, TD-TC-034008.step4.timeout-reversal.json<br>TC-034032 → TD-TC-034032.step1.purchase.json, TD-TC-034032.step2.timeout-reversal.json<br>TC-034033 → TD-TC-034033.step1.purchase.json, TD-TC-034033.step2.timeout-reversal.json, TD-TC-034033.step3.timeout-reversal.json<br>TC-034035 → TD-TC-034035.step1.purchase.json, TD-TC-034035.step2.timeout-reversal.json<br>TC-034036 → TD-TC-034036.step1.purchase.json, TD-TC-034036.step2.timeout-reversal.json<br>TC-034037 → TD-TC-034037.step1.purchase.json, TD-TC-034037.step2.timeout-reversal.json, TD-TC-034037.step3.timeout-reversal.json, TD-TC-034037.step4.timeout-reversal.json<br>TC-034044 → TD-TC-034044.json<br>TC-034045 → TD-TC-034045.step1.return.json, TD-TC-034045.step2.totals.json<br>TC-034046 → TD-TC-034046.json<br>TC-034048 → TD-TC-034048.json<br>TC-034049 → TD-TC-034049.step1.return.json, TD-TC-034049.step2.totals.json<br>TC-034050 → TD-TC-034050.json<br>TC-034052 → TD-TC-034052.json<br>TC-034053 → TD-TC-034053.step1.return.json, TD-TC-034053.step2.totals.json<br>TC-034055 → TD-TC-034055.json<br>TC-034056 → TD-TC-034056.step1.return.json, TD-TC-034056.step2.totals.json<br>TC-034058 → TD-TC-034058.json<br>TC-034059 → TD-TC-034059.step1.return.json, TD-TC-034059.step2.totals.json<br>TC-034061 → TD-TC-034061.json<br>TC-034062 → TD-TC-034062.step1.return.json, TD-TC-034062.step2.totals.json<br>TC-034064 → TD-TC-034064.json<br>TC-034065 → TD-TC-034065.step1.return.json, TD-TC-034065.step2.totals.json<br>TC-034067 → TD-TC-034067.json<br>TC-034068 → TD-TC-034068.step1.return.json, TD-TC-034068.step2.totals.json<br>TC-034086 → TD-TC-034086.json<br>TC-034087 → TD-TC-034087.json<br>TC-034088 → TD-TC-034088.json<br>TC-034089 → TD-TC-034089.json<br>TC-034090 → TD-TC-034090.json<br>TC-034091 → TD-TC-034091.json<br>TC-034092 → TD-TC-034092.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-033899.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/interlink_pinless_debit/Interlink_PINless_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033821** (BR55_TS1_TC20)<br>**Name:** *"BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]"*<br>**Goal:** Valid flow: Purchase/Capture → Time-out Reversal<br>**File:** `TD-TC-033821.step1.purchase.json`, `TD-TC-033821.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-033821.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5560991595933848`**<br>• **Card Discretionary Block Data** = **`0329`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`338211`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-033821.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5560991595933848`**<br>• **Card Discretionary Block Data** = **`0329`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`338211`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 18](<../../../../30_11_11_full_run/interlink_pinless_debit/test_cases/test_cases.jsonl#L18>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**31 TCs** (Main)<br>TC-033805 → TD-TC-033805.json<br>TC-033811 → TD-TC-033811.json<br>TC-033812 → TD-TC-033812.json<br>TC-033818 → TD-TC-033818.json<br>TC-033837 → TD-TC-033837.json<br>TC-033843 → TD-TC-033843.json<br>TC-033844 → TD-TC-033844.json<br>TC-033850 → TD-TC-033850.json<br>TC-033867 → TD-TC-033867.json<br>TC-033874 → TD-TC-033874.json<br>TC-033880 → TD-TC-033880.json<br>TC-033904 → TD-TC-033904.json<br>TC-033911 → TD-TC-033911.json<br>TC-033917 → TD-TC-033917.json<br>TC-033932 → TD-TC-033932.json<br>TC-033939 → TD-TC-033939.json<br>TC-033945 → TD-TC-033945.json<br>TC-033960 → TD-TC-033960.json<br>TC-033967 → TD-TC-033967.json<br>TC-033973 → TD-TC-033973.json<br>TC-033988 → TD-TC-033988.json<br>TC-033995 → TD-TC-033995.json<br>TC-034001 → TD-TC-034001.json<br>TC-034016 → TD-TC-034016.json<br>TC-034023 → TD-TC-034023.json<br>TC-034029 → TD-TC-034029.json<br>TC-034100 → TD-TC-034100.json<br>TC-034101 → TD-TC-034101.json<br>TC-034102 → TD-TC-034102.json<br>TC-034105 → TD-TC-034105.json<br>TC-034106 → TD-TC-034106.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/interlink_pinless_debit/Interlink_PINless_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033805** (BR55_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-033805.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5532503856898316`**<br>• **Card Discretionary Block Data** = **`30082018279470563412`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`338051`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/interlink_pinless_debit/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-034109 → TD-TC-034109.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/interlink_pinless_debit/Interlink_PINless_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034109** (BR55_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-034109.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5561605864953910`**<br>• **Card Discretionary Block Data** = **`28012014210062275912`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`341091`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 279](<../../../../30_11_11_full_run/interlink_pinless_debit/test_cases/test_cases.jsonl#L279>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**Main**<br>`TC-033804`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 102 → Product Code / Segment 111 Table 078.**<br><br>Worklist main A1 (30-11): opened TC-033804, TC-033805, TC-033806: each sends a non-fuel product (code F 400 = General merchandise) in Segment 102 but no Table 078. The rule names MasterCard Enhanced Fleet EMV 'especially' and does not say whether Table 078/14 is required for this Interlink PINless request.<br><br>**Action:** measurement code of non-fuel products in Table 078 sub-table 14<br><br>**Recorded review:** `bb956ee5`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-B-RULE-140<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/interlink_pinless_debit/Interlink_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033804** (BR55_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-033804.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 102 → Product Code / Segment 111 Table 078`<br><br>**Step 2: What the test data sends / setup.** `Segment 102 ProductCode 400 (General merchandise), no Table 078; card type 001` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A1 (30-11): opened TC-033804, TC-033805, TC-033806: each sends a non-fuel product (code F 400 = General merchandise) in Segment 102 but no Table 078. The rule names MasterCard Enhanced Fleet EMV 'especially' and does not say whether Table 078/14 is required for this Interlink PINless request. ⚠️<br><br>**Step 4: Action.** measurement code of non-fuel products in Table 078 sub-table 14

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-033988`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of request Table 049 sub-table 18; response K-034.**<br><br>Worklist main A8 (30-11): opened TC-033988, TC-033990, TC-033991: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** K-034 returned only under the rule's request gate<br><br>**Recorded review:** `c0f7023b`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/interlink_pinless_debit/Interlink_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033988** (BR55_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-033988.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `request Table 049 sub-table 18; response K-034`<br><br>**Step 2: What the test data sends / setup.** `Table 049 L=004 = 021C (sub-table 02 only); no response in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): opened TC-033988, TC-033990, TC-033991: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** K-034 returned only under the rule's request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-033988`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of request Table 049 sub-table 22; response K-038.**<br><br>Worklist main A9 (30-11): opened TC-033988, TC-033990, TC-033991: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** K-038 returned only under the rule's request gate<br><br>**Recorded review:** `ab4936e0`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/interlink_pinless_debit/Interlink_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033988** (BR55_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-033988.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `request Table 049 sub-table 22; response K-038`<br><br>**Step 2: What the test data sends / setup.** `Table 049 L=004 = 021C (sub-table 02 only); no response in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): opened TC-033988, TC-033990, TC-033991: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** K-038 returned only under the rule's request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-033988`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of request Table 049 sub-table 26; response K-039.**<br><br>Worklist main A10 (30-11): opened TC-033988, TC-033990, TC-033991: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** K-039 returned only under the rule's request gate<br><br>**Recorded review:** `9d95d62b`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/interlink_pinless_debit/Interlink_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033988** (BR55_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-033988.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `request Table 049 sub-table 26; response K-039`<br><br>**Step 2: What the test data sends / setup.** `Table 049 L=004 = 021C (sub-table 02 only); no response in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): opened TC-033988, TC-033990, TC-033991: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** K-039 returned only under the rule's request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-033988`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of request Table 049 sub-table 25; response K-044.**<br><br>Worklist main A11 (30-11): opened TC-033988, TC-033990, TC-033991: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** K-044 returned only under the rule's request gate<br><br>**Recorded review:** `71dccd9a`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/interlink_pinless_debit/Interlink_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033988** (BR55_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-033988.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `request Table 049 sub-table 25; response K-044`<br><br>**Step 2: What the test data sends / setup.** `Table 049 L=004 = 021C (sub-table 02 only); no response in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): opened TC-033988, TC-033990, TC-033991: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** K-044 returned only under the rule's request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-033988`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of request Table 049 sub-table 27; response K-045.**<br><br>Worklist main A12 (30-11): opened TC-033988, TC-033990, TC-033991: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** K-045 returned only under the rule's request gate<br><br>**Recorded review:** `36d2d726`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/interlink_pinless_debit/Interlink_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033988** (BR55_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-033988.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `request Table 049 sub-table 27; response K-045`<br><br>**Step 2: What the test data sends / setup.** `Table 049 L=004 = 021C (sub-table 02 only); no response in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): opened TC-033988, TC-033990, TC-033991: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** K-045 returned only under the rule's request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-033988`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of request Table 049 sub-table 28; response K-046.**<br><br>Worklist main A13 (30-11): opened TC-033988, TC-033990, TC-033991: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** K-046 returned only under the rule's request gate<br><br>**Recorded review:** `cbafbce6`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/interlink_pinless_debit/Interlink_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033988** (BR55_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-033988.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `request Table 049 sub-table 28; response K-046`<br><br>**Step 2: What the test data sends / setup.** `Table 049 L=004 = 021C (sub-table 02 only); no response in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): opened TC-033988, TC-033990, TC-033991: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** K-046 returned only under the rule's request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-033988`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of request Table 049 sub-table 30; response K-047.**<br><br>Worklist main A14 (30-11): opened TC-033988, TC-033990, TC-033991: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** K-047 returned only under the rule's request gate<br><br>**Recorded review:** `81e1e781`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/interlink_pinless_debit/Interlink_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033988** (BR55_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-033988.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `request Table 049 sub-table 30; response K-047`<br><br>**Step 2: What the test data sends / setup.** `Table 049 L=004 = 021C (sub-table 02 only); no response in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A14 (30-11): opened TC-033988, TC-033990, TC-033991: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** K-047 returned only under the rule's request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-033816`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Follow-on step sends the keyed card's MMYY expiry instead of YYMM.**<br><br>Worklist main C1 (30-11): opened both legs of TC-033816: step 1 is an EMV contact chip purchase (Table 005 = 051), not a keyed card, and step 2 is a Time-out Reversal repeating 0128. The finding's keyed-MMYY premise does not hold and no rule in the worklist decides what the TOR repeats.<br><br>**Action:** resolve the card data a Time-out Reversal of a chip purchase repeats<br><br>**Recorded review:** `1d4e3104`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/interlink_pinless_debit/Interlink_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033816** (BR55_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-033816.step1.purchase.json`, `TD-TC-033816.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Time-out Reversal Segment 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0128 (step 1 also 0128, Table 005 = 051)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C1 (30-11): opened both legs of TC-033816: step 1 is an EMV contact chip purchase (Table 005 = 051), not a keyed card, and step 2 is a Time-out Reversal repeating 0128. The finding's keyed-MMYY premise does not hold and no rule in the worklist decides what the TOR repeats. ⚠️<br><br>**Step 4: Action.** resolve the card data a Time-out Reversal of a chip purchase repeats

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-033834`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened both legs of TC-033834: Prompt Code 0001 = Card Type 001, which 'code E-2b 001' gives as 'BUYPASS fleet Fleet' (Appendix E, compendium p.274). The finding's basis (not 020 Credit) does not fit Interlink PINless POS Debit, but whether 001 is the right card type for it is not decided by the compendium.<br><br>**Action:** BUYPASS-confirmed card type for Interlink PINless POS Debit<br><br>**Recorded review:** `4da9fb7c`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/interlink_pinless_debit/Interlink_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033834** (BR55_TS1_TC33)<br>**Name:** *"BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** Response / oracle check: Purchase/Capture → declined (issuer decline)<br>**File:** `TD-TC-033834.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0001` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened both legs of TC-033834: Prompt Code 0001 = Card Type 001, which 'code E-2b 001' gives as 'BUYPASS fleet Fleet' (Appendix E, compendium p.274). The finding's basis (not 020 Credit) does not fit Interlink PINless POS Debit, but whether 001 is the right card type for it is not decided by the compendium. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed card type for Interlink PINless POS Debit

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-033816`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '='.**<br><br>Worklist main C3 (30-11): opened step 1 of TC-033816 and its sidecar: chip entry with a 4-digit block 0128 (only AccountNumber is declared as a stand-in). Expiry-only card data on chip/stripe tests is an open point (precedent); the cited rule covers track parsing, not this chip layout.<br><br>**Action:** Track 2 equivalent data from the client's test card, or a keyed entry mode<br><br>**Recorded review:** `97a6fa2e`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-A-RULE-010<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/interlink_pinless_debit/Interlink_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033816** (BR55_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-033816.step1.purchase.json`, `TD-TC-033816.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 1 Segment 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0128; Table 005 = 051 (EMV contact chip)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): opened step 1 of TC-033816 and its sidecar: chip entry with a 4-digit block 0128 (only AccountNumber is declared as a stand-in). Expiry-only card data on chip/stripe tests is an open point (precedent); the cited rule covers track parsing, not this chip layout. ⚠️<br><br>**Step 4: Action.** Track 2 equivalent data from the client's test card, or a keyed entry mode

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-033804`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): opened both legs of TC-033804: Prompt Code 0001 = Card Type 001, which 'code E-2b 001' gives as 'BUYPASS fleet Fleet' (Appendix E, compendium p.274). The finding's basis (not 020 Credit) does not fit Interlink PINless POS Debit, but whether 001 is the right card type for it is not decided by the compendium.<br><br>**Action:** BUYPASS-confirmed card type for Interlink PINless POS Debit<br><br>**Recorded review:** `61adc514`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/interlink_pinless_debit/Interlink_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033804** (BR55_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-033804.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0001` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened both legs of TC-033804: Prompt Code 0001 = Card Type 001, which 'code E-2b 001' gives as 'BUYPASS fleet Fleet' (Appendix E, compendium p.274). The finding's basis (not 020 Credit) does not fit Interlink PINless POS Debit, but whether 001 is the right card type for it is not decided by the compendium. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed card type for Interlink PINless POS Debit

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-033899`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened the test case record of TC-033899: Purchase Reversal (8001) with response_code tier INFER, value null, acceptable_values ['0','2'], note 'outcome to confirm: the spec's support list omits this transaction'. Several acceptable codes without a stated host setup (precedent).<br><br>**Action:** one BUYPASS-confirmed Response Code<br><br>**Recorded review:** `66f0c538`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/interlink_pinless_debit/Interlink_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033899** (BR55_TS3_TC29)<br>**Name:** *"BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-033899.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `value null; acceptable_values 0, 2 (tier INFER)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened the test case record of TC-033899: Purchase Reversal (8001) with response_code tier INFER, value null, acceptable_values ['0','2'], note 'outcome to confirm: the spec's support list omits this transaction'. Several acceptable codes without a stated host setup (precedent). ⚠️<br><br>**Step 4: Action.** one BUYPASS-confirmed Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-033988`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TC-033988: Table 005 = 101 (credential on file) with a 4-digit expiry 0431; the MMYY rule is conditional on manually keyed cards and does not decide the stored-credential layout.<br><br>**Action:** BUYPASS-confirmed expiry format for stored credentials<br><br>**Recorded review:** `b9dd81a9`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-A-RULE-036<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/interlink_pinless_debit/Interlink_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033988** (BR55_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-033988.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `0431; Table 005 = 101` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TC-033988: Table 005 = 101 (credential on file) with a 4-digit expiry 0431; the MMYY rule is conditional on manually keyed cards and does not decide the stored-credential layout. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-034045`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C9 (30-11): opened both legs of TC-034045: a 1500 Merchandise Return gives +count/-amount, i.e. a negative net; ATL105 defines no sign for the totals amounts, so the expected value cannot be set from the rule.<br><br>**Action:** BUYPASS-confirmed encoding of a negative net amount<br><br>**Recorded review:** `ffb413d5`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/interlink_pinless_debit/Interlink_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034045** (BR55_TS9_TC3)<br>**Name:** *"BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-034045.step1.return.json`, `TD-TC-034045.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Segment 105 → totals`<br><br>**Step 2: What the test data sends / setup.** `CC count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened both legs of TC-034045: a 1500 Merchandise Return gives +count/-amount, i.e. a negative net; ATL105 defines no sign for the totals amounts, so the expected value cannot be set from the rule. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed encoding of a negative net amount

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-033849 → TD-TC-033849.step1.purchase.json, TD-TC-033849.step2.timeout-reversal.json<br>TC-033879 → TD-TC-033879.step1.purchase.json, TD-TC-033879.step2.timeout-reversal.json<br>TC-033916 → TD-TC-033916.step1.purchase.json, TD-TC-033916.step2.timeout-reversal.json<br>TC-033944 → TD-TC-033944.step1.purchase.json, TD-TC-033944.step2.timeout-reversal.json<br>TC-033972 → TD-TC-033972.step1.purchase.json, TD-TC-033972.step2.timeout-reversal.json<br>TC-034000 → TD-TC-034000.step1.purchase.json, TD-TC-034000.step2.timeout-reversal.json<br>TC-034028 → TD-TC-034028.step1.purchase.json, TD-TC-034028.step2.timeout-reversal.json<br>TC-034108 → TD-TC-034108.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/interlink_pinless_debit/Interlink_PINless_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033849** (BR55_TS2_TC16)<br>**Name:** *"BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-033849.step1.purchase.json`, `TD-TC-033849.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-033849.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-033900`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TC-033900 (Transaction Type C). The finding cites the credit list (Section 10.1.2, PDF p.81); the Section 10.3.2 PINless POS Debit (Purchase, Merchandise Return\Refund, Time-out Reversal) list (ATL105 2026-3 PDF p.104, via spec-find) has no Mail/Phone Reversal, so the test's premise is in ATL105.<br><br>**Conclusion:** premise backed by the Interlink PINless POS Debit supported-transaction list<br><br>**Recorded review:** `a60bd823`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/interlink_pinless_debit/Interlink_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033900** (BR55_TS3_TC30)<br>**Name:** *"BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Interlink PINless POS Debit card (transaction not supported) → declined<br>**File:** `TD-TC-033900.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective / Segment 100 Transaction Type C`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal declared not supported (expected Response Code 1)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TC-033900 (Transaction Type C). The finding cites the credit list (Section 10.1.2, PDF p.81); the Section 10.3.2 PINless POS Debit (Purchase, Merchandise Return\Refund, Time-out Reversal) list (ATL105 2026-3 PDF p.104, via spec-find) has no Mail/Phone Reversal, so the test's premise is in ATL105.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** premise backed by the Interlink PINless POS Debit supported-transaction list

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-033817`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): opened both legs of TC-033817: the Time-out Reversal deliberately uses a second generated terminal (the test's single broken rule). Per the recorded ba_dev_filter decision for C-07, the generated terminal is an environment value, not a test data defect.<br><br>**Conclusion:** environment value assigned by BUYPASS at execution<br><br>**Recorded review:** `bb5cf6b7`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/interlink_pinless_debit/Interlink_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033817** (BR55_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-033817.step1.purchase.json`, `TD-TC-033817.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1 JX41894821001)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened both legs of TC-033817: the Time-out Reversal deliberately uses a second generated terminal (the test's single broken rule). Per the recorded ba_dev_filter decision for C-07, the generated terminal is an environment value, not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** environment value assigned by BUYPASS at execution

</td>
</tr>
</tbody>
</table>
