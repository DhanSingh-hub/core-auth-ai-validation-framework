# Run Set 30-11-2026: Defect Sheet (Wells Fargo Direct PINless, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/wells_fargo_direct_pinless_debit/test_cases/test_cases.jsonl>) (279 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/wells_fargo_direct_pinless_debit/test_data>) (383 files)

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

**Main:** `atl105-full-generated-dcaed6cdbc`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `wells_fargo_direct_pinless_debit:main:20261201-160602-3bf761` (status `finalized`)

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

**Main:** [Wells_Fargo_Direct_PINless_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/wells_fargo_direct_pinless_debit/Wells_Fargo_Direct_PINless_Defect_Demo_Sheet.md>) · easy-read: [Wells_Fargo_Direct_PINless_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/wells_fargo_direct_pinless_debit/Wells_Fargo_Direct_PINless_Defect_Sheet_Easy_Read.md>)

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

27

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

11-26

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (1 results)

</td>
<td align="left" valign="top">

27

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

Generated from the finalized batch(es) `wells_fargo_direct_pinless_debit@20261201-160602-3bf761`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**63 TCs** (Main)<br>TC-032190 → TD-TC-032190.step1.purchase.json, TD-TC-032190.step2.timeout-reversal.json<br>TC-032194 → TD-TC-032194.step1.purchase.json, TD-TC-032194.step2.timeout-reversal.json<br>TC-032195 → TD-TC-032195.step1.purchase.json, TD-TC-032195.step2.timeout-reversal.json, TD-TC-032195.step3.timeout-reversal.json<br>TC-032196 → TD-TC-032196.step1.purchase.json, TD-TC-032196.step2.timeout-reversal.json<br>TC-032197 → TD-TC-032197.step1.purchase.json, TD-TC-032197.step2.timeout-reversal.json<br>TC-032198 → TD-TC-032198.step1.purchase.json, TD-TC-032198.step2.timeout-reversal.json<br>TC-032199 → TD-TC-032199.step1.purchase.json, TD-TC-032199.step2.timeout-reversal.json, TD-TC-032199.step3.timeout-reversal.json, TD-TC-032199.step4.timeout-reversal.json<br>TC-032221 → TD-TC-032221.step1.purchase.json, TD-TC-032221.step2.timeout-reversal.json<br>TC-032222 → TD-TC-032222.step1.purchase.json, TD-TC-032222.step2.timeout-reversal.json<br>TC-032227 → TD-TC-032227.step1.purchase.json, TD-TC-032227.step2.timeout-reversal.json<br>TC-032228 → TD-TC-032228.step1.purchase.json, TD-TC-032228.step2.timeout-reversal.json, TD-TC-032228.step3.timeout-reversal.json<br>TC-032229 → TD-TC-032229.step1.purchase.json, TD-TC-032229.step2.timeout-reversal.json<br>TC-032230 → TD-TC-032230.step1.purchase.json, TD-TC-032230.step2.timeout-reversal.json<br>TC-032231 → TD-TC-032231.step1.purchase.json, TD-TC-032231.step2.timeout-reversal.json<br>TC-032232 → TD-TC-032232.step1.purchase.json, TD-TC-032232.step2.timeout-reversal.json, TD-TC-032232.step3.timeout-reversal.json, TD-TC-032232.step4.timeout-reversal.json<br>TC-032251 → TD-TC-032251.step1.purchase.json, TD-TC-032251.step2.timeout-reversal.json<br>TC-032252 → TD-TC-032252.step1.purchase.json, TD-TC-032252.step2.timeout-reversal.json<br>TC-032256 → TD-TC-032256.step1.purchase.json, TD-TC-032256.step2.timeout-reversal.json<br>TC-032257 → TD-TC-032257.step1.purchase.json, TD-TC-032257.step2.timeout-reversal.json, TD-TC-032257.step3.timeout-reversal.json<br>TC-032258 → TD-TC-032258.step1.purchase.json, TD-TC-032258.step2.timeout-reversal.json<br>TC-032259 → TD-TC-032259.step1.purchase.json, TD-TC-032259.step2.timeout-reversal.json<br>TC-032260 → TD-TC-032260.step1.purchase.json, TD-TC-032260.step2.timeout-reversal.json<br>TC-032261 → TD-TC-032261.step1.purchase.json, TD-TC-032261.step2.timeout-reversal.json, TD-TC-032261.step3.timeout-reversal.json, TD-TC-032261.step4.timeout-reversal.json<br>TC-032288 → TD-TC-032288.step1.purchase.json, TD-TC-032288.step2.timeout-reversal.json<br>TC-032289 → TD-TC-032289.step1.purchase.json, TD-TC-032289.step2.timeout-reversal.json<br>TC-032293 → TD-TC-032293.step1.purchase.json, TD-TC-032293.step2.timeout-reversal.json<br>TC-032294 → TD-TC-032294.step1.purchase.json, TD-TC-032294.step2.timeout-reversal.json, TD-TC-032294.step3.timeout-reversal.json<br>TC-032295 → TD-TC-032295.step1.purchase.json, TD-TC-032295.step2.timeout-reversal.json<br>TC-032296 → TD-TC-032296.step1.purchase.json, TD-TC-032296.step2.timeout-reversal.json<br>TC-032297 → TD-TC-032297.step1.purchase.json, TD-TC-032297.step2.timeout-reversal.json<br>TC-032298 → TD-TC-032298.step1.purchase.json, TD-TC-032298.step2.timeout-reversal.json, TD-TC-032298.step3.timeout-reversal.json, TD-TC-032298.step4.timeout-reversal.json<br>TC-032316 → TD-TC-032316.step1.purchase.json, TD-TC-032316.step2.timeout-reversal.json<br>TC-032317 → TD-TC-032317.step1.purchase.json, TD-TC-032317.step2.timeout-reversal.json<br>TC-032321 → TD-TC-032321.step1.purchase.json, TD-TC-032321.step2.timeout-reversal.json<br>TC-032322 → TD-TC-032322.step1.purchase.json, TD-TC-032322.step2.timeout-reversal.json, TD-TC-032322.step3.timeout-reversal.json<br>TC-032323 → TD-TC-032323.step1.purchase.json, TD-TC-032323.step2.timeout-reversal.json<br>TC-032324 → TD-TC-032324.step1.purchase.json, TD-TC-032324.step2.timeout-reversal.json<br>TC-032325 → TD-TC-032325.step1.purchase.json, TD-TC-032325.step2.timeout-reversal.json<br>TC-032326 → TD-TC-032326.step1.purchase.json, TD-TC-032326.step2.timeout-reversal.json, TD-TC-032326.step3.timeout-reversal.json, TD-TC-032326.step4.timeout-reversal.json<br>TC-032344 → TD-TC-032344.step1.purchase.json, TD-TC-032344.step2.timeout-reversal.json<br>TC-032345 → TD-TC-032345.step1.purchase.json, TD-TC-032345.step2.timeout-reversal.json<br>TC-032349 → TD-TC-032349.step1.purchase.json, TD-TC-032349.step2.timeout-reversal.json<br>TC-032350 → TD-TC-032350.step1.purchase.json, TD-TC-032350.step2.timeout-reversal.json, TD-TC-032350.step3.timeout-reversal.json<br>TC-032351 → TD-TC-032351.step1.purchase.json, TD-TC-032351.step2.timeout-reversal.json<br>TC-032352 → TD-TC-032352.step1.purchase.json, TD-TC-032352.step2.timeout-reversal.json<br>TC-032353 → TD-TC-032353.step1.purchase.json, TD-TC-032353.step2.timeout-reversal.json<br>TC-032354 → TD-TC-032354.step1.purchase.json, TD-TC-032354.step2.timeout-reversal.json, TD-TC-032354.step3.timeout-reversal.json, TD-TC-032354.step4.timeout-reversal.json<br>TC-032372 → TD-TC-032372.step1.purchase.json, TD-TC-032372.step2.timeout-reversal.json<br>TC-032373 → TD-TC-032373.step1.purchase.json, TD-TC-032373.step2.timeout-reversal.json<br>TC-032376 → TD-TC-032376.step1.purchase.json, TD-TC-032376.step2.timeout-reversal.json<br>TC-032377 → TD-TC-032377.step1.purchase.json, TD-TC-032377.step2.timeout-reversal.json, TD-TC-032377.step3.timeout-reversal.json<br>TC-032378 → TD-TC-032378.step1.purchase.json, TD-TC-032378.step2.timeout-reversal.json<br>TC-032379 → TD-TC-032379.step1.purchase.json, TD-TC-032379.step2.timeout-reversal.json<br>TC-032380 → TD-TC-032380.step1.purchase.json, TD-TC-032380.step2.timeout-reversal.json<br>TC-032381 → TD-TC-032381.step1.purchase.json, TD-TC-032381.step2.timeout-reversal.json, TD-TC-032381.step3.timeout-reversal.json, TD-TC-032381.step4.timeout-reversal.json<br>TC-032400 → TD-TC-032400.step1.purchase.json, TD-TC-032400.step2.timeout-reversal.json<br>TC-032401 → TD-TC-032401.step1.purchase.json, TD-TC-032401.step2.timeout-reversal.json<br>TC-032405 → TD-TC-032405.step1.purchase.json, TD-TC-032405.step2.timeout-reversal.json<br>TC-032406 → TD-TC-032406.step1.purchase.json, TD-TC-032406.step2.timeout-reversal.json, TD-TC-032406.step3.timeout-reversal.json<br>TC-032407 → TD-TC-032407.step1.purchase.json, TD-TC-032407.step2.timeout-reversal.json<br>TC-032408 → TD-TC-032408.step1.purchase.json, TD-TC-032408.step2.timeout-reversal.json<br>TC-032409 → TD-TC-032409.step1.purchase.json, TD-TC-032409.step2.timeout-reversal.json<br>TC-032410 → TD-TC-032410.step1.purchase.json, TD-TC-032410.step2.timeout-reversal.json, TD-TC-032410.step3.timeout-reversal.json, TD-TC-032410.step4.timeout-reversal.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>**What the checker reports:** Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '1130' (November 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3011'; the file repeats '1130', which read as YYMM is month '30' - not a valid month.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-032189.<br><br>**Fix:** A value that meets: Follow-on transaction: expiry as YYMM only (original MMYY 1130 → 3011).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/wells_fargo_direct_pinless_debit/Wells_Fargo_Direct_PINless_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032190** (BR51_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-032190.step1.purchase.json`, `TD-TC-032190.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-032190.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5561234763855306`**<br>• **Card Discretionary Block Data** = **`1130`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`321901`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-032190.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5561234763855306`**<br>• **Card Discretionary Block Data** = **`1130`** ⚠️<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`321901`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '1130' (November 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3011'; the file repeats '1130', which read as YYMM is month '30' - not a valid month. ⚠️<br>• **Actual** = `1130` ⚠️<br>• **Expected** = `CardDiscretionaryBlockData` = `3011` - the expiry as YYMM (the original's MMYY `1130` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** A value that meets: Follow-on transaction: expiry as YYMM only (original MMYY 1130 → 3011).<br><br>**Check by hand:** step 2, [TD-TC-032190.step2.timeout-reversal.json line 15](<../../../../30_11_11_full_run/wells_fargo_direct_pinless_debit/test_data/TD-TC-032190.step2.timeout-reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**19 TCs** (Main)<br>TC-032238 → TD-TC-032238.json<br>TC-032266 → TD-TC-032266.json<br>TC-032271 → TD-TC-032271.json<br>TC-032273 → TD-TC-032273.json<br>TC-032275 → TD-TC-032275.json<br>TC-032303 → TD-TC-032303.json<br>TC-032331 → TD-TC-032331.json<br>TC-032359 → TD-TC-032359.json<br>TC-032386 → TD-TC-032386.json<br>TC-032415 → TD-TC-032415.json<br>TC-032420 → TD-TC-032420.json<br>TC-032424 → TD-TC-032424.json<br>TC-032427 → TD-TC-032427.json<br>TC-032430 → TD-TC-032430.json<br>TC-032433 → TD-TC-032433.json<br>TC-032436 → TD-TC-032436.json<br>TC-032439 → TD-TC-032439.json<br>TC-032442 → TD-TC-032442.json<br>TC-032482 → TD-TC-032482.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-032207.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/wells_fargo_direct_pinless_debit/Wells_Fargo_Direct_PINless_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032238** (BR51_TS2_TC32)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** Response / oracle check: Purchase/Capture → declined (issuer decline)<br>**File:** `TD-TC-032238.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5158817845647086`**<br>• **Card Discretionary Block Data** = **`280220183888905`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`322381`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-032238.json line 10](<../../../../30_11_11_full_run/wells_fargo_direct_pinless_debit/test_data/TD-TC-032238.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**6 TCs** (Main)<br>TC-032372 → TD-TC-032372.step1.purchase.json, TD-TC-032372.step2.timeout-reversal.json<br>TC-032373 → TD-TC-032373.step1.purchase.json, TD-TC-032373.step2.timeout-reversal.json<br>TC-032377 → TD-TC-032377.step1.purchase.json, TD-TC-032377.step2.timeout-reversal.json, TD-TC-032377.step3.timeout-reversal.json<br>TC-032378 → TD-TC-032378.step1.purchase.json, TD-TC-032378.step2.timeout-reversal.json<br>TC-032386 → TD-TC-032386.json<br>TC-032439 → TD-TC-032439.json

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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/wells_fargo_direct_pinless_debit/Wells_Fargo_Direct_PINless_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032372** (BR51_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-032372.step1.purchase.json`, `TD-TC-032372.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-032372.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5560856633884883`**<br>• **Card Discretionary Block Data** = **`0331`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`323721`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-032372.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5560856633884883`**<br>• **Card Discretionary Block Data** = **`0331`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-032372.step1.purchase.json line 27](<../../../../30_11_11_full_run/wells_fargo_direct_pinless_debit/test_data/TD-TC-032372.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**54 TCs** (Main)<br>TC-032190 → TD-TC-032190.step1.purchase.json, TD-TC-032190.step2.timeout-reversal.json<br>TC-032194 → TD-TC-032194.step1.purchase.json, TD-TC-032194.step2.timeout-reversal.json<br>TC-032195 → TD-TC-032195.step1.purchase.json, TD-TC-032195.step2.timeout-reversal.json, TD-TC-032195.step3.timeout-reversal.json<br>TC-032196 → TD-TC-032196.step1.purchase.json, TD-TC-032196.step2.timeout-reversal.json<br>TC-032197 → TD-TC-032197.step1.purchase.json, TD-TC-032197.step2.timeout-reversal.json<br>TC-032198 → TD-TC-032198.step1.purchase.json, TD-TC-032198.step2.timeout-reversal.json<br>TC-032199 → TD-TC-032199.step1.purchase.json, TD-TC-032199.step2.timeout-reversal.json, TD-TC-032199.step3.timeout-reversal.json, TD-TC-032199.step4.timeout-reversal.json<br>TC-032200 → TD-TC-032200.step1.purchase.json, TD-TC-032200.step2.totals.json<br>TC-032221 → TD-TC-032221.step1.purchase.json, TD-TC-032221.step2.timeout-reversal.json<br>TC-032222 → TD-TC-032222.step1.purchase.json, TD-TC-032222.step2.timeout-reversal.json<br>TC-032227 → TD-TC-032227.step1.purchase.json, TD-TC-032227.step2.timeout-reversal.json<br>TC-032228 → TD-TC-032228.step1.purchase.json, TD-TC-032228.step2.timeout-reversal.json, TD-TC-032228.step3.timeout-reversal.json<br>TC-032229 → TD-TC-032229.step1.purchase.json, TD-TC-032229.step2.timeout-reversal.json<br>TC-032230 → TD-TC-032230.step1.purchase.json, TD-TC-032230.step2.timeout-reversal.json<br>TC-032231 → TD-TC-032231.step1.purchase.json, TD-TC-032231.step2.timeout-reversal.json<br>TC-032232 → TD-TC-032232.step1.purchase.json, TD-TC-032232.step2.timeout-reversal.json, TD-TC-032232.step3.timeout-reversal.json, TD-TC-032232.step4.timeout-reversal.json<br>TC-032233 → TD-TC-032233.step1.purchase.json, TD-TC-032233.step2.totals.json<br>TC-032251 → TD-TC-032251.step1.purchase.json, TD-TC-032251.step2.timeout-reversal.json<br>TC-032252 → TD-TC-032252.step1.purchase.json, TD-TC-032252.step2.timeout-reversal.json<br>TC-032256 → TD-TC-032256.step1.purchase.json, TD-TC-032256.step2.timeout-reversal.json<br>TC-032257 → TD-TC-032257.step1.purchase.json, TD-TC-032257.step2.timeout-reversal.json, TD-TC-032257.step3.timeout-reversal.json<br>TC-032258 → TD-TC-032258.step1.purchase.json, TD-TC-032258.step2.timeout-reversal.json<br>TC-032259 → TD-TC-032259.step1.purchase.json, TD-TC-032259.step2.timeout-reversal.json<br>TC-032260 → TD-TC-032260.step1.purchase.json, TD-TC-032260.step2.timeout-reversal.json<br>TC-032261 → TD-TC-032261.step1.purchase.json, TD-TC-032261.step2.timeout-reversal.json, TD-TC-032261.step3.timeout-reversal.json, TD-TC-032261.step4.timeout-reversal.json<br>TC-032262 → TD-TC-032262.step1.purchase.json, TD-TC-032262.step2.totals.json<br>TC-032288 → TD-TC-032288.step1.purchase.json, TD-TC-032288.step2.timeout-reversal.json<br>TC-032289 → TD-TC-032289.step1.purchase.json, TD-TC-032289.step2.timeout-reversal.json<br>TC-032293 → TD-TC-032293.step1.purchase.json, TD-TC-032293.step2.timeout-reversal.json<br>TC-032294 → TD-TC-032294.step1.purchase.json, TD-TC-032294.step2.timeout-reversal.json, TD-TC-032294.step3.timeout-reversal.json<br>TC-032295 → TD-TC-032295.step1.purchase.json, TD-TC-032295.step2.timeout-reversal.json<br>TC-032296 → TD-TC-032296.step1.purchase.json, TD-TC-032296.step2.timeout-reversal.json<br>TC-032297 → TD-TC-032297.step1.purchase.json, TD-TC-032297.step2.timeout-reversal.json<br>TC-032298 → TD-TC-032298.step1.purchase.json, TD-TC-032298.step2.timeout-reversal.json, TD-TC-032298.step3.timeout-reversal.json, TD-TC-032298.step4.timeout-reversal.json<br>TC-032299 → TD-TC-032299.step1.purchase.json, TD-TC-032299.step2.totals.json<br>TC-032400 → TD-TC-032400.step1.purchase.json, TD-TC-032400.step2.timeout-reversal.json<br>TC-032401 → TD-TC-032401.step1.purchase.json, TD-TC-032401.step2.timeout-reversal.json<br>TC-032405 → TD-TC-032405.step1.purchase.json, TD-TC-032405.step2.timeout-reversal.json<br>TC-032406 → TD-TC-032406.step1.purchase.json, TD-TC-032406.step2.timeout-reversal.json, TD-TC-032406.step3.timeout-reversal.json<br>TC-032407 → TD-TC-032407.step1.purchase.json, TD-TC-032407.step2.timeout-reversal.json<br>TC-032408 → TD-TC-032408.step1.purchase.json, TD-TC-032408.step2.timeout-reversal.json<br>TC-032409 → TD-TC-032409.step1.purchase.json, TD-TC-032409.step2.timeout-reversal.json<br>TC-032410 → TD-TC-032410.step1.purchase.json, TD-TC-032410.step2.timeout-reversal.json, TD-TC-032410.step3.timeout-reversal.json, TD-TC-032410.step4.timeout-reversal.json<br>TC-032411 → TD-TC-032411.step1.purchase.json, TD-TC-032411.step2.totals.json<br>TC-032418 → TD-TC-032418.step1.return.json, TD-TC-032418.step2.totals.json<br>TC-032422 → TD-TC-032422.step1.return.json, TD-TC-032422.step2.totals.json<br>TC-032426 → TD-TC-032426.step1.return.json, TD-TC-032426.step2.totals.json<br>TC-032429 → TD-TC-032429.step1.return.json, TD-TC-032429.step2.totals.json<br>TC-032441 → TD-TC-032441.step1.return.json, TD-TC-032441.step2.totals.json<br>TC-032473 → TD-TC-032473.json<br>TC-032474 → TD-TC-032474.json<br>TC-032475 → TD-TC-032475.json<br>TC-032478 → TD-TC-032478.json<br>TC-032479 → TD-TC-032479.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card read from the chip or stripe, but the card data is only an MMYY expiry)<br>`D-13`

</td>
<td align="left" valign="top">

**Card read from the chip or stripe, but the card data is only an MMYY expiry.**<br><br>**What the checker reports:** '1130' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-032189.<br><br>**Fix:** A value that meets: AN, variable length 51.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=79>)<br>
**ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=80>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/wells_fargo_direct_pinless_debit/Wells_Fargo_Direct_PINless_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032190** (BR51_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-032190.step1.purchase.json`, `TD-TC-032190.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-032190.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5561234763855306`**<br>• **Card Discretionary Block Data** = **`1130`** ⚠️<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`321901`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-032190.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5561234763855306`**<br>• **Card Discretionary Block Data** = **`1130`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`321901`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '1130' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. ⚠️<br>• **Actual** = `1130` ⚠️<br>• **Expected** = `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.<br><br>**Corrected version.** A value that meets: AN, variable length 51.<br><br>**Check by hand:** step 1, [TD-TC-032190.step1.purchase.json line 15](<../../../../30_11_11_full_run/wells_fargo_direct_pinless_debit/test_data/TD-TC-032190.step1.purchase.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**172 TCs** (Main)<br>TC-032178 → TD-TC-032178.json<br>TC-032179 → TD-TC-032179.json<br>TC-032180 → TD-TC-032180.json<br>TC-032181 → TD-TC-032181.json<br>TC-032182 → TD-TC-032182.json<br>TC-032183 → TD-TC-032183.json<br>TC-032184 → TD-TC-032184.json<br>TC-032185 → TD-TC-032185.json<br>TC-032186 → TD-TC-032186.json<br>TC-032187 → TD-TC-032187.json<br>TC-032188 → TD-TC-032188.json<br>TC-032191 → TD-TC-032191.json<br>TC-032192 → TD-TC-032192.json<br>TC-032193 → TD-TC-032193.json<br>TC-032201 → TD-TC-032201.json<br>TC-032202 → TD-TC-032202.json<br>TC-032203 → TD-TC-032203.json<br>TC-032204 → TD-TC-032204.json<br>TC-032205 → TD-TC-032205.json<br>TC-032206 → TD-TC-032206.json<br>TC-032208 → TD-TC-032208.json<br>TC-032209 → TD-TC-032209.json<br>TC-032210 → TD-TC-032210.json<br>TC-032211 → TD-TC-032211.json<br>TC-032212 → TD-TC-032212.json<br>TC-032213 → TD-TC-032213.json<br>TC-032214 → TD-TC-032214.json<br>TC-032215 → TD-TC-032215.json<br>TC-032216 → TD-TC-032216.json<br>TC-032217 → TD-TC-032217.json<br>TC-032218 → TD-TC-032218.json<br>TC-032219 → TD-TC-032219.json<br>TC-032220 → TD-TC-032220.json<br>TC-032223 → TD-TC-032223.json<br>TC-032224 → TD-TC-032224.json<br>TC-032225 → TD-TC-032225.json<br>TC-032226 → TD-TC-032226.json<br>TC-032234 → TD-TC-032234.json<br>TC-032235 → TD-TC-032235.json<br>TC-032236 → TD-TC-032236.json<br>TC-032237 → TD-TC-032237.json<br>TC-032239 → TD-TC-032239.json<br>TC-032240 → TD-TC-032240.json<br>TC-032242 → TD-TC-032242.json<br>TC-032243 → TD-TC-032243.json<br>TC-032244 → TD-TC-032244.json<br>TC-032245 → TD-TC-032245.json<br>TC-032247 → TD-TC-032247.json<br>TC-032248 → TD-TC-032248.json<br>TC-032249 → TD-TC-032249.json<br>TC-032250 → TD-TC-032250.json<br>TC-032253 → TD-TC-032253.json<br>TC-032255 → TD-TC-032255.json<br>TC-032263 → TD-TC-032263.json<br>TC-032264 → TD-TC-032264.json<br>TC-032265 → TD-TC-032265.json<br>TC-032268 → TD-TC-032268.json<br>TC-032269 → TD-TC-032269.json<br>TC-032270 → TD-TC-032270.json<br>TC-032272 → TD-TC-032272.json<br>TC-032274 → TD-TC-032274.json<br>TC-032276 → TD-TC-032276.json<br>TC-032277 → TD-TC-032277.json<br>TC-032279 → TD-TC-032279.json<br>TC-032280 → TD-TC-032280.json<br>TC-032281 → TD-TC-032281.json<br>TC-032282 → TD-TC-032282.json<br>TC-032284 → TD-TC-032284.json<br>TC-032285 → TD-TC-032285.json<br>TC-032286 → TD-TC-032286.json<br>TC-032287 → TD-TC-032287.json<br>TC-032290 → TD-TC-032290.json<br>TC-032292 → TD-TC-032292.json<br>TC-032300 → TD-TC-032300.json<br>TC-032301 → TD-TC-032301.json<br>TC-032302 → TD-TC-032302.json<br>TC-032305 → TD-TC-032305.json<br>TC-032307 → TD-TC-032307.json<br>TC-032308 → TD-TC-032308.json<br>TC-032309 → TD-TC-032309.json<br>TC-032310 → TD-TC-032310.json<br>TC-032312 → TD-TC-032312.json<br>TC-032313 → TD-TC-032313.json<br>TC-032314 → TD-TC-032314.json<br>TC-032315 → TD-TC-032315.json<br>TC-032318 → TD-TC-032318.json<br>TC-032320 → TD-TC-032320.json<br>TC-032328 → TD-TC-032328.json<br>TC-032329 → TD-TC-032329.json<br>TC-032330 → TD-TC-032330.json<br>TC-032333 → TD-TC-032333.json<br>TC-032335 → TD-TC-032335.json<br>TC-032336 → TD-TC-032336.json<br>TC-032337 → TD-TC-032337.json<br>TC-032338 → TD-TC-032338.json<br>TC-032340 → TD-TC-032340.json<br>TC-032341 → TD-TC-032341.json<br>TC-032342 → TD-TC-032342.json<br>TC-032343 → TD-TC-032343.json<br>TC-032346 → TD-TC-032346.json<br>TC-032348 → TD-TC-032348.json<br>TC-032356 → TD-TC-032356.json<br>TC-032357 → TD-TC-032357.json<br>TC-032358 → TD-TC-032358.json<br>TC-032361 → TD-TC-032361.json<br>TC-032363 → TD-TC-032363.json<br>TC-032364 → TD-TC-032364.json<br>TC-032365 → TD-TC-032365.json<br>TC-032366 → TD-TC-032366.json<br>TC-032368 → TD-TC-032368.json<br>TC-032369 → TD-TC-032369.json<br>TC-032370 → TD-TC-032370.json<br>TC-032371 → TD-TC-032371.json<br>TC-032374 → TD-TC-032374.json<br>TC-032375 → TD-TC-032375.json<br>TC-032383 → TD-TC-032383.json<br>TC-032384 → TD-TC-032384.json<br>TC-032388 → TD-TC-032388.json<br>TC-032389 → TD-TC-032389.json<br>TC-032391 → TD-TC-032391.json<br>TC-032392 → TD-TC-032392.json<br>TC-032393 → TD-TC-032393.json<br>TC-032394 → TD-TC-032394.json<br>TC-032396 → TD-TC-032396.json<br>TC-032397 → TD-TC-032397.json<br>TC-032398 → TD-TC-032398.json<br>TC-032399 → TD-TC-032399.json<br>TC-032402 → TD-TC-032402.json<br>TC-032404 → TD-TC-032404.json<br>TC-032412 → TD-TC-032412.json<br>TC-032413 → TD-TC-032413.json<br>TC-032414 → TD-TC-032414.json<br>TC-032417 → TD-TC-032417.json<br>TC-032419 → TD-TC-032419.json<br>TC-032421 → TD-TC-032421.json<br>TC-032423 → TD-TC-032423.json<br>TC-032425 → TD-TC-032425.json<br>TC-032428 → TD-TC-032428.json<br>TC-032431 → TD-TC-032431.json<br>TC-032434 → TD-TC-032434.json<br>TC-032437 → TD-TC-032437.json<br>TC-032440 → TD-TC-032440.json<br>TC-032443 → TD-TC-032443.json<br>TC-032444 → TD-TC-032444.json<br>TC-032445 → TD-TC-032445.json<br>TC-032446 → TD-TC-032446.json<br>TC-032447 → TD-TC-032447.json<br>TC-032448 → TD-TC-032448.json<br>TC-032449 → TD-TC-032449.json<br>TC-032450 → TD-TC-032450.json<br>TC-032451 → TD-TC-032451.json<br>TC-032452 → TD-TC-032452.json<br>TC-032453 → TD-TC-032453.json<br>TC-032454 → TD-TC-032454.json<br>TC-032455 → TD-TC-032455.json<br>TC-032456 → TD-TC-032456.json<br>TC-032457 → TD-TC-032457.json<br>TC-032458 → TD-TC-032458.json<br>TC-032459 → TD-TC-032459.json<br>TC-032460 → TD-TC-032460.json<br>TC-032461 → TD-TC-032461.json<br>TC-032462 → TD-TC-032462.json<br>TC-032463 → TD-TC-032463.json<br>TC-032464 → TD-TC-032464.json<br>TC-032465 → TD-TC-032465.json<br>TC-032466 → TD-TC-032466.json<br>TC-032467 → TD-TC-032467.json<br>TC-032468 → TD-TC-032468.json<br>TC-032469 → TD-TC-032469.json<br>TC-032470 → TD-TC-032470.json<br>TC-032471 → TD-TC-032471.json<br>TC-032472 → TD-TC-032472.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-032177.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/wells_fargo_direct_pinless_debit/Wells_Fargo_Direct_PINless_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032178** (BR51_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-032178.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5560868010313063`**<br>• **Card Discretionary Block Data** = **`30022018705436595612`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`321781`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-032178.json line 10](<../../../../30_11_11_full_run/wells_fargo_direct_pinless_debit/test_data/TD-TC-032178.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**21 TCs** (Main)<br>TC-032361 → TD-TC-032361.json<br>TC-032363 → TD-TC-032363.json<br>TC-032364 → TD-TC-032364.json<br>TC-032365 → TD-TC-032365.json<br>TC-032366 → TD-TC-032366.json<br>TC-032368 → TD-TC-032368.json<br>TC-032369 → TD-TC-032369.json<br>TC-032370 → TD-TC-032370.json<br>TC-032371 → TD-TC-032371.json<br>TC-032374 → TD-TC-032374.json<br>TC-032375 → TD-TC-032375.json<br>TC-032376 → TD-TC-032376.step1.purchase.json, TD-TC-032376.step2.timeout-reversal.json<br>TC-032379 → TD-TC-032379.step1.purchase.json, TD-TC-032379.step2.timeout-reversal.json<br>TC-032380 → TD-TC-032380.step1.purchase.json, TD-TC-032380.step2.timeout-reversal.json<br>TC-032381 → TD-TC-032381.step1.purchase.json, TD-TC-032381.step2.timeout-reversal.json, TD-TC-032381.step3.timeout-reversal.json, TD-TC-032381.step4.timeout-reversal.json<br>TC-032382 → TD-TC-032382.step1.purchase.json, TD-TC-032382.step2.totals.json<br>TC-032383 → TD-TC-032383.json<br>TC-032384 → TD-TC-032384.json<br>TC-032388 → TD-TC-032388.json<br>TC-032437 → TD-TC-032437.json<br>TC-032438 → TD-TC-032438.step1.return.json, TD-TC-032438.step2.totals.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/wells_fargo_direct_pinless_debit/Wells_Fargo_Direct_PINless_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032361** (BR51_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-032361.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5567368273981139`**<br>• **Card Discretionary Block Data** = **`0227`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`323611`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-032361.json line 58](<../../../../30_11_11_full_run/wells_fargo_direct_pinless_debit/test_data/TD-TC-032361.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-032272 → TD-TC-032272.json<br>TC-032274 → TD-TC-032274.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/wells_fargo_direct_pinless_debit/Wells_Fargo_Direct_PINless_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032272** (BR51_TS3_TC29)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-032272.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5568509741663218`**<br>• **Card Discretionary Block Data** = **`2901`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`322721`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a reversal. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-032272.json line 23](<../../../../30_11_11_full_run/wells_fargo_direct_pinless_debit/test_data/TD-TC-032272.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**67 TCs** (Main)<br>TC-032194 → TD-TC-032194.step1.purchase.json, TD-TC-032194.step2.timeout-reversal.json<br>TC-032195 → TD-TC-032195.step1.purchase.json, TD-TC-032195.step2.timeout-reversal.json, TD-TC-032195.step3.timeout-reversal.json<br>TC-032197 → TD-TC-032197.step1.purchase.json, TD-TC-032197.step2.timeout-reversal.json<br>TC-032198 → TD-TC-032198.step1.purchase.json, TD-TC-032198.step2.timeout-reversal.json<br>TC-032199 → TD-TC-032199.step1.purchase.json, TD-TC-032199.step2.timeout-reversal.json, TD-TC-032199.step3.timeout-reversal.json, TD-TC-032199.step4.timeout-reversal.json<br>TC-032227 → TD-TC-032227.step1.purchase.json, TD-TC-032227.step2.timeout-reversal.json<br>TC-032228 → TD-TC-032228.step1.purchase.json, TD-TC-032228.step2.timeout-reversal.json, TD-TC-032228.step3.timeout-reversal.json<br>TC-032230 → TD-TC-032230.step1.purchase.json, TD-TC-032230.step2.timeout-reversal.json<br>TC-032231 → TD-TC-032231.step1.purchase.json, TD-TC-032231.step2.timeout-reversal.json<br>TC-032232 → TD-TC-032232.step1.purchase.json, TD-TC-032232.step2.timeout-reversal.json, TD-TC-032232.step3.timeout-reversal.json, TD-TC-032232.step4.timeout-reversal.json<br>TC-032256 → TD-TC-032256.step1.purchase.json, TD-TC-032256.step2.timeout-reversal.json<br>TC-032257 → TD-TC-032257.step1.purchase.json, TD-TC-032257.step2.timeout-reversal.json, TD-TC-032257.step3.timeout-reversal.json<br>TC-032259 → TD-TC-032259.step1.purchase.json, TD-TC-032259.step2.timeout-reversal.json<br>TC-032260 → TD-TC-032260.step1.purchase.json, TD-TC-032260.step2.timeout-reversal.json<br>TC-032261 → TD-TC-032261.step1.purchase.json, TD-TC-032261.step2.timeout-reversal.json, TD-TC-032261.step3.timeout-reversal.json, TD-TC-032261.step4.timeout-reversal.json<br>TC-032274 → TD-TC-032274.json<br>TC-032276 → TD-TC-032276.json<br>TC-032293 → TD-TC-032293.step1.purchase.json, TD-TC-032293.step2.timeout-reversal.json<br>TC-032294 → TD-TC-032294.step1.purchase.json, TD-TC-032294.step2.timeout-reversal.json, TD-TC-032294.step3.timeout-reversal.json<br>TC-032296 → TD-TC-032296.step1.purchase.json, TD-TC-032296.step2.timeout-reversal.json<br>TC-032297 → TD-TC-032297.step1.purchase.json, TD-TC-032297.step2.timeout-reversal.json<br>TC-032298 → TD-TC-032298.step1.purchase.json, TD-TC-032298.step2.timeout-reversal.json, TD-TC-032298.step3.timeout-reversal.json, TD-TC-032298.step4.timeout-reversal.json<br>TC-032321 → TD-TC-032321.step1.purchase.json, TD-TC-032321.step2.timeout-reversal.json<br>TC-032322 → TD-TC-032322.step1.purchase.json, TD-TC-032322.step2.timeout-reversal.json, TD-TC-032322.step3.timeout-reversal.json<br>TC-032324 → TD-TC-032324.step1.purchase.json, TD-TC-032324.step2.timeout-reversal.json<br>TC-032325 → TD-TC-032325.step1.purchase.json, TD-TC-032325.step2.timeout-reversal.json<br>TC-032326 → TD-TC-032326.step1.purchase.json, TD-TC-032326.step2.timeout-reversal.json, TD-TC-032326.step3.timeout-reversal.json, TD-TC-032326.step4.timeout-reversal.json<br>TC-032349 → TD-TC-032349.step1.purchase.json, TD-TC-032349.step2.timeout-reversal.json<br>TC-032350 → TD-TC-032350.step1.purchase.json, TD-TC-032350.step2.timeout-reversal.json, TD-TC-032350.step3.timeout-reversal.json<br>TC-032352 → TD-TC-032352.step1.purchase.json, TD-TC-032352.step2.timeout-reversal.json<br>TC-032353 → TD-TC-032353.step1.purchase.json, TD-TC-032353.step2.timeout-reversal.json<br>TC-032354 → TD-TC-032354.step1.purchase.json, TD-TC-032354.step2.timeout-reversal.json, TD-TC-032354.step3.timeout-reversal.json, TD-TC-032354.step4.timeout-reversal.json<br>TC-032376 → TD-TC-032376.step1.purchase.json, TD-TC-032376.step2.timeout-reversal.json<br>TC-032377 → TD-TC-032377.step1.purchase.json, TD-TC-032377.step2.timeout-reversal.json, TD-TC-032377.step3.timeout-reversal.json<br>TC-032379 → TD-TC-032379.step1.purchase.json, TD-TC-032379.step2.timeout-reversal.json<br>TC-032380 → TD-TC-032380.step1.purchase.json, TD-TC-032380.step2.timeout-reversal.json<br>TC-032381 → TD-TC-032381.step1.purchase.json, TD-TC-032381.step2.timeout-reversal.json, TD-TC-032381.step3.timeout-reversal.json, TD-TC-032381.step4.timeout-reversal.json<br>TC-032405 → TD-TC-032405.step1.purchase.json, TD-TC-032405.step2.timeout-reversal.json<br>TC-032406 → TD-TC-032406.step1.purchase.json, TD-TC-032406.step2.timeout-reversal.json, TD-TC-032406.step3.timeout-reversal.json<br>TC-032408 → TD-TC-032408.step1.purchase.json, TD-TC-032408.step2.timeout-reversal.json<br>TC-032409 → TD-TC-032409.step1.purchase.json, TD-TC-032409.step2.timeout-reversal.json<br>TC-032410 → TD-TC-032410.step1.purchase.json, TD-TC-032410.step2.timeout-reversal.json, TD-TC-032410.step3.timeout-reversal.json, TD-TC-032410.step4.timeout-reversal.json<br>TC-032417 → TD-TC-032417.json<br>TC-032418 → TD-TC-032418.step1.return.json, TD-TC-032418.step2.totals.json<br>TC-032419 → TD-TC-032419.json<br>TC-032421 → TD-TC-032421.json<br>TC-032422 → TD-TC-032422.step1.return.json, TD-TC-032422.step2.totals.json<br>TC-032423 → TD-TC-032423.json<br>TC-032425 → TD-TC-032425.json<br>TC-032426 → TD-TC-032426.step1.return.json, TD-TC-032426.step2.totals.json<br>TC-032428 → TD-TC-032428.json<br>TC-032429 → TD-TC-032429.step1.return.json, TD-TC-032429.step2.totals.json<br>TC-032431 → TD-TC-032431.json<br>TC-032432 → TD-TC-032432.step1.return.json, TD-TC-032432.step2.totals.json<br>TC-032434 → TD-TC-032434.json<br>TC-032435 → TD-TC-032435.step1.return.json, TD-TC-032435.step2.totals.json<br>TC-032437 → TD-TC-032437.json<br>TC-032438 → TD-TC-032438.step1.return.json, TD-TC-032438.step2.totals.json<br>TC-032440 → TD-TC-032440.json<br>TC-032441 → TD-TC-032441.step1.return.json, TD-TC-032441.step2.totals.json<br>TC-032459 → TD-TC-032459.json<br>TC-032460 → TD-TC-032460.json<br>TC-032461 → TD-TC-032461.json<br>TC-032462 → TD-TC-032462.json<br>TC-032463 → TD-TC-032463.json<br>TC-032464 → TD-TC-032464.json<br>TC-032465 → TD-TC-032465.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-032272.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/wells_fargo_direct_pinless_debit/Wells_Fargo_Direct_PINless_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032194** (BR51_TS1_TC20)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]"*<br>**Goal:** Valid flow: Purchase/Capture → Time-out Reversal<br>**File:** `TD-TC-032194.step1.purchase.json`, `TD-TC-032194.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-032194.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5567075452626605`**<br>• **Card Discretionary Block Data** = **`0130`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`321941`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-032194.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5567075452626605`**<br>• **Card Discretionary Block Data** = **`0130`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`321941`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 18](<../../../../30_11_11_full_run/wells_fargo_direct_pinless_debit/test_cases/test_cases.jsonl#L18>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**31 TCs** (Main)<br>TC-032178 → TD-TC-032178.json<br>TC-032184 → TD-TC-032184.json<br>TC-032185 → TD-TC-032185.json<br>TC-032191 → TD-TC-032191.json<br>TC-032210 → TD-TC-032210.json<br>TC-032216 → TD-TC-032216.json<br>TC-032217 → TD-TC-032217.json<br>TC-032223 → TD-TC-032223.json<br>TC-032240 → TD-TC-032240.json<br>TC-032247 → TD-TC-032247.json<br>TC-032253 → TD-TC-032253.json<br>TC-032277 → TD-TC-032277.json<br>TC-032284 → TD-TC-032284.json<br>TC-032290 → TD-TC-032290.json<br>TC-032305 → TD-TC-032305.json<br>TC-032312 → TD-TC-032312.json<br>TC-032318 → TD-TC-032318.json<br>TC-032333 → TD-TC-032333.json<br>TC-032340 → TD-TC-032340.json<br>TC-032346 → TD-TC-032346.json<br>TC-032361 → TD-TC-032361.json<br>TC-032368 → TD-TC-032368.json<br>TC-032374 → TD-TC-032374.json<br>TC-032389 → TD-TC-032389.json<br>TC-032396 → TD-TC-032396.json<br>TC-032402 → TD-TC-032402.json<br>TC-032473 → TD-TC-032473.json<br>TC-032474 → TD-TC-032474.json<br>TC-032475 → TD-TC-032475.json<br>TC-032478 → TD-TC-032478.json<br>TC-032479 → TD-TC-032479.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/wells_fargo_direct_pinless_debit/Wells_Fargo_Direct_PINless_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032178** (BR51_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-032178.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560868010313063`**<br>• **Card Discretionary Block Data** = **`30022018705436595612`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`321781`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/wells_fargo_direct_pinless_debit/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-032482 → TD-TC-032482.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/wells_fargo_direct_pinless_debit/Wells_Fargo_Direct_PINless_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032482** (BR51_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-032482.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5533255660155826`**<br>• **Card Discretionary Block Data** = **`27092015321573318312`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`324821`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 279](<../../../../30_11_11_full_run/wells_fargo_direct_pinless_debit/test_cases/test_cases.jsonl#L279>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**Main**<br>`TC-032177`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 102 / Segment 111 Table 078.**<br><br>Worklist main A1 (30-11): opened TC-032177, TC-032178, TC-032179; a non-fuel product 400 is sent in DS 102 without Table 078 on a PINless debit test with card type 001 (BUYPASS fleet); the rule says 'especially' MC Enhanced Fleet and does not decide whether Table 078 is needed here.<br><br>**Action:** Table 078 sub-table 14 for Non-Fuel products (especially MasterCard Enhanced Fleet EMV)<br><br>**Recorded review:** `c503d266`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-B-RULE-140<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_direct_pinless_debit/Wells_Fargo_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032177** (BR51_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-032177.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 102 / Segment 111 Table 078`<br><br>**Step 2: What the test data sends / setup.** `TC-032177, TC-032178, TC-032179: Segment 102 Product Code 400 (General merchandise, non-fuel), no Table 078; card type 001` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A1 (30-11): opened TC-032177, TC-032178, TC-032179; a non-fuel product 400 is sent in DS 102 without Table 078 on a PINless debit test with card type 001 (BUYPASS fleet); the rule says 'especially' MC Enhanced Fleet and does not decide whether Table 078 is needed here. ⚠️<br><br>**Step 4: Action.** Table 078 sub-table 14 for Non-Fuel products (especially MasterCard Enhanced Fleet EMV)

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-032361`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K).**<br><br>Worklist main A8 (30-11): opened TC-032361, TC-032363, TC-032364; the rule governs data returned in the response, which a request cannot certify (request sends only I-049 sub-table 02).<br><br>**Action:** response-side table behaviour<br><br>**Recorded review:** `4bad93b4`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_direct_pinless_debit/Wells_Fargo_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032361** (BR51_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-032361.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K)`<br><br>**Step 2: What the test data sends / setup.** `TC-032361, TC-032363, TC-032364: request Table 049 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): opened TC-032361, TC-032363, TC-032364; the rule governs data returned in the response, which a request cannot certify (request sends only I-049 sub-table 02). ⚠️<br><br>**Step 4: Action.** response-side table behaviour

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-032361`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K).**<br><br>Worklist main A9 (30-11): opened TC-032361, TC-032363, TC-032364; the rule governs data returned in the response, which a request cannot certify (request sends only I-049 sub-table 02).<br><br>**Action:** response-side table behaviour<br><br>**Recorded review:** `723a77c3`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_direct_pinless_debit/Wells_Fargo_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032361** (BR51_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-032361.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K)`<br><br>**Step 2: What the test data sends / setup.** `TC-032361, TC-032363, TC-032364: request Table 049 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): opened TC-032361, TC-032363, TC-032364; the rule governs data returned in the response, which a request cannot certify (request sends only I-049 sub-table 02). ⚠️<br><br>**Step 4: Action.** response-side table behaviour

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-032361`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K).**<br><br>Worklist main A10 (30-11): opened TC-032361, TC-032363, TC-032364; the rule governs data returned in the response, which a request cannot certify (request sends only I-049 sub-table 02).<br><br>**Action:** response-side table behaviour<br><br>**Recorded review:** `5c3f3380`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_direct_pinless_debit/Wells_Fargo_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032361** (BR51_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-032361.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K)`<br><br>**Step 2: What the test data sends / setup.** `TC-032361, TC-032363, TC-032364: request Table 049 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): opened TC-032361, TC-032363, TC-032364; the rule governs data returned in the response, which a request cannot certify (request sends only I-049 sub-table 02). ⚠️<br><br>**Step 4: Action.** response-side table behaviour

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-032361`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K).**<br><br>Worklist main A11 (30-11): opened TC-032361, TC-032363, TC-032364; the rule governs data returned in the response, which a request cannot certify (request sends only I-049 sub-table 02).<br><br>**Action:** response-side table behaviour<br><br>**Recorded review:** `09c1553d`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_direct_pinless_debit/Wells_Fargo_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032361** (BR51_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-032361.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K)`<br><br>**Step 2: What the test data sends / setup.** `TC-032361, TC-032363, TC-032364: request Table 049 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): opened TC-032361, TC-032363, TC-032364; the rule governs data returned in the response, which a request cannot certify (request sends only I-049 sub-table 02). ⚠️<br><br>**Step 4: Action.** response-side table behaviour

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-032361`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K).**<br><br>Worklist main A12 (30-11): opened TC-032361, TC-032363, TC-032364; the rule governs data returned in the response, which a request cannot certify (request sends only I-049 sub-table 02).<br><br>**Action:** response-side table behaviour<br><br>**Recorded review:** `15f13a9f`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_direct_pinless_debit/Wells_Fargo_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032361** (BR51_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-032361.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K)`<br><br>**Step 2: What the test data sends / setup.** `TC-032361, TC-032363, TC-032364: request Table 049 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): opened TC-032361, TC-032363, TC-032364; the rule governs data returned in the response, which a request cannot certify (request sends only I-049 sub-table 02). ⚠️<br><br>**Step 4: Action.** response-side table behaviour

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-032361`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K).**<br><br>Worklist main A13 (30-11): opened TC-032361, TC-032363, TC-032364; the rule governs data returned in the response, which a request cannot certify (request sends only I-049 sub-table 02).<br><br>**Action:** response-side table behaviour<br><br>**Recorded review:** `52dccd28`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_direct_pinless_debit/Wells_Fargo_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032361** (BR51_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-032361.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K)`<br><br>**Step 2: What the test data sends / setup.** `TC-032361, TC-032363, TC-032364: request Table 049 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): opened TC-032361, TC-032363, TC-032364; the rule governs data returned in the response, which a request cannot certify (request sends only I-049 sub-table 02). ⚠️<br><br>**Step 4: Action.** response-side table behaviour

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-032361`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K).**<br><br>Worklist main A14 (30-11): opened TC-032361, TC-032363, TC-032364; the rule governs data returned in the response, which a request cannot certify (request sends only I-049 sub-table 02).<br><br>**Action:** response-side table behaviour<br><br>**Recorded review:** `d5126e04`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_direct_pinless_debit/Wells_Fargo_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032361** (BR51_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-032361.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K)`<br><br>**Step 2: What the test data sends / setup.** `TC-032361, TC-032363, TC-032364: request Table 049 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A14 (30-11): opened TC-032361, TC-032363, TC-032364; the rule governs data returned in the response, which a request cannot certify (request sends only I-049 sub-table 02). ⚠️<br><br>**Step 4: Action.** response-side table behaviour

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-032189`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Follow-on step sends the keyed card's MMYY expiry instead of YYMM.**<br><br>Worklist main C1 (30-11): opened TC-032189; the Time-out Reversal repeats the chip-read original's expiry-only value; the YYMM follow-on basis is Section 10.1.8.2 of the credit chapter (G-09) and the original is not keyed, so whether a PINless debit TOR must swap it is not decided.<br><br>**Action:** 3002 (validator)<br><br>**Recorded review:** `978ef569`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_direct_pinless_debit/Wells_Fargo_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032189** (BR51_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-032189.step1.purchase.json`, `TD-TC-032189.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Card Discretionary Block Data (step 2 TOR)`<br><br>**Step 2: What the test data sends / setup.** `0230` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C1 (30-11): opened TC-032189; the Time-out Reversal repeats the chip-read original's expiry-only value; the YYMM follow-on basis is Section 10.1.8.2 of the credit chapter (G-09) and the original is not keyed, so whether a PINless debit TOR must swap it is not decided. ⚠️<br><br>**Step 4: Action.** 3002 (validator)

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-032207`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened TC-032207; card type 001 is 'BUYPASS fleet' (Appendix E-2b) on a PINless debit test, which looks wrong, but no compendium rule states the card type for PINless POS Debit, so the expected 020 is not decided.<br><br>**Action:** 020 (validator)<br><br>**Recorded review:** `5e123a0c`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_direct_pinless_debit/Wells_Fargo_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032207** (BR51_TS1_TC33)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** Response / oracle check: Purchase/Capture → declined (issuer decline)<br>**File:** `TD-TC-032207.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Prompt Code (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0001` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TC-032207; card type 001 is 'BUYPASS fleet' (Appendix E-2b) on a PINless debit test, which looks wrong, but no compendium rule states the card type for PINless POS Debit, so the expected 020 is not decided. ⚠️<br><br>**Step 4: Action.** 020 (validator)

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-032189`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '='.**<br><br>Worklist main C3 (30-11): opened TC-032189; chip-read entry mode 05 with expiry-only card data (precedent: D-13 expiry-only on chip/stripe tests NEEDS_SME).<br><br>**Action:** Track 2 data after '=' or a keyed entry mode<br><br>**Recorded review:** `eccff623`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_direct_pinless_debit/Wells_Fargo_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032189** (BR51_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-032189.step1.purchase.json`, `TD-TC-032189.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Card Discretionary Block Data (step 1)`<br><br>**Step 2: What the test data sends / setup.** `0230` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): opened TC-032189; chip-read entry mode 05 with expiry-only card data (precedent: D-13 expiry-only on chip/stripe tests NEEDS_SME). ⚠️<br><br>**Step 4: Action.** Track 2 data after '=' or a keyed entry mode

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-032177`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): opened TC-032177; card type 001 'BUYPASS fleet' with a Fleet segment on a PINless debit test is doubtful, but the compendium has no rule fixing the PINless POS Debit card type, so the validator's 020 cannot be confirmed.<br><br>**Action:** 020 (validator)<br><br>**Recorded review:** `55f1d945`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_direct_pinless_debit/Wells_Fargo_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032177** (BR51_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-032177.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Prompt Code (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0001` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TC-032177; card type 001 'BUYPASS fleet' with a Fleet segment on a PINless debit test is doubtful, but the compendium has no rule fixing the PINless POS Debit card type, so the validator's 020 cannot be confirmed. ⚠️<br><br>**Step 4: Action.** 020 (validator)

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-032190`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): opened TC-032190; step 2 deliberately uses a different generated Terminal Identifier (the test's objective); whether BUYPASS must register it is an environment/setup question (part D: C-07 environment value).<br><br>**Action:** a second terminal set up at BUYPASS<br><br>**Recorded review:** `28e70ef5`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_direct_pinless_debit/Wells_Fargo_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032190** (BR51_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-032190.step1.purchase.json`, `TD-TC-032190.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Terminal Identifier (step 2)`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TC-032190; step 2 deliberately uses a different generated Terminal Identifier (the test's objective); whether BUYPASS must register it is an environment/setup question (part D: C-07 environment value). ⚠️<br><br>**Step 4: Action.** a second terminal set up at BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-032272`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened TC-032272; several acceptable response codes without a stated host setup (precedent: C-04 NEEDS_SME).<br><br>**Action:** one Response Code<br><br>**Recorded review:** `fcfafcde`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_direct_pinless_debit/Wells_Fargo_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032272** (BR51_TS3_TC29)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-032272.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC-032272; several acceptable response codes without a stated host setup (precedent: C-04 NEEDS_SME). ⚠️<br><br>**Step 4: Action.** one Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-032361`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TC-032361; Table 005 = 101, entry mode 10 (stored credential), with a 4-digit expiry; no rule states MMYY or YYMM for stored credentials (precedent: S-xx NEEDS_SME).<br><br>**Action:** expiry format for stored credentials - to confirm<br><br>**Recorded review:** `781c4db3`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_direct_pinless_debit/Wells_Fargo_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032361** (BR51_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-032361.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Card Discretionary Block Data (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `0227` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TC-032361; Table 005 = 101, entry mode 10 (stored credential), with a 4-digit expiry; no rule states MMYY or YYMM for stored credentials (precedent: S-xx NEEDS_SME). ⚠️<br><br>**Step 4: Action.** expiry format for stored credentials - to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-032418`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C9 (30-11): opened TC-032418; after a Merchandise Return the net amount is negative and ATL105 defines no sign for totals amounts (precedent: S-xx NEEDS_SME).<br><br>**Action:** negative net amount - representation not stated<br><br>**Recorded review:** `037f3b03`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_direct_pinless_debit/Wells_Fargo_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032418** (BR51_TS9_TC3)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-032418.step1.return.json`, `TD-TC-032418.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 → Card Type Total Amount, Grand Total`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TC-032418; after a Merchandise Return the net amount is negative and ATL105 defines no sign for totals amounts (precedent: S-xx NEEDS_SME). ⚠️<br><br>**Step 4: Action.** negative net amount - representation not stated

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-032273`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TC-032273; the validator cites the credit list (Section 10.1.2), but Section 10.3.2 (ATL105 2026-3 PDF p.104) lists only Purchase, Merchandise Return\Refund and Time-out Reversal for PINless POS Debit, so the negative premise has a basis.<br><br>**Conclusion:** premise stated in ATL105<br><br>**Recorded review:** `ffc8f7aa`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_direct_pinless_debit/Wells_Fargo_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032273** (BR51_TS3_TC30)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Wells Fargo Direct PINless POS Debit card (transaction not supported) → declined<br>**File:** `TD-TC-032273.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (Transaction Type C) on PINless debit → declined` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TC-032273; the validator cites the credit list (Section 10.1.2), but Section 10.3.2 (ATL105 2026-3 PDF p.104) lists only Purchase, Merchandise Return\Refund and Time-out Reversal for PINless POS Debit, so the negative premise has a basis.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** premise stated in ATL105

</td>
</tr>
</tbody>
</table>
