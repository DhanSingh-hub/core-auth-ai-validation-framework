# Run Set 30-11-2026: Defect Sheet (STAR PINless, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/star_pinless_debit/test_cases/test_cases.jsonl>) (280 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/star_pinless_debit/test_data>) (384 files)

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

**Main:** `atl105-full-generated-3b83af6455`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `star_pinless_debit:main:20261201-155518-09412a` (status `finalized`)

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

**Main:** [STAR_PINless_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/star_pinless_debit/STAR_PINless_Defect_Demo_Sheet.md>) · easy-read: [STAR_PINless_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/star_pinless_debit/STAR_PINless_Defect_Sheet_Easy_Read.md>)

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

11-18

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

19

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (7 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

11-18

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (1 results)

</td>
<td align="left" valign="top">

19

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

3 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 5 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `star_pinless_debit@20261201-155518-09412a`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**64 TCs** (Main)<br>TC-016094 → TD-TC-016094.step1.purchase.json, TD-TC-016094.step2.timeout-reversal.json<br>TC-016095 → TD-TC-016095.step1.purchase.json, TD-TC-016095.step2.timeout-reversal.json<br>TC-016099 → TD-TC-016099.step1.purchase.json, TD-TC-016099.step2.timeout-reversal.json<br>TC-016100 → TD-TC-016100.step1.purchase.json, TD-TC-016100.step2.timeout-reversal.json, TD-TC-016100.step3.timeout-reversal.json<br>TC-016101 → TD-TC-016101.step1.purchase.json, TD-TC-016101.step2.timeout-reversal.json<br>TC-016102 → TD-TC-016102.step1.purchase.json, TD-TC-016102.step2.timeout-reversal.json<br>TC-016103 → TD-TC-016103.step1.purchase.json, TD-TC-016103.step2.timeout-reversal.json<br>TC-016104 → TD-TC-016104.step1.purchase.json, TD-TC-016104.step2.timeout-reversal.json, TD-TC-016104.step3.timeout-reversal.json, TD-TC-016104.step4.timeout-reversal.json<br>TC-016126 → TD-TC-016126.step1.purchase.json, TD-TC-016126.step2.timeout-reversal.json<br>TC-016127 → TD-TC-016127.step1.purchase.json, TD-TC-016127.step2.timeout-reversal.json<br>TC-016132 → TD-TC-016132.step1.purchase.json, TD-TC-016132.step2.timeout-reversal.json<br>TC-016133 → TD-TC-016133.step1.purchase.json, TD-TC-016133.step2.timeout-reversal.json, TD-TC-016133.step3.timeout-reversal.json<br>TC-016134 → TD-TC-016134.step1.purchase.json, TD-TC-016134.step2.timeout-reversal.json<br>TC-016135 → TD-TC-016135.step1.purchase.json, TD-TC-016135.step2.timeout-reversal.json<br>TC-016136 → TD-TC-016136.step1.purchase.json, TD-TC-016136.step2.timeout-reversal.json<br>TC-016137 → TD-TC-016137.step1.purchase.json, TD-TC-016137.step2.timeout-reversal.json, TD-TC-016137.step3.timeout-reversal.json, TD-TC-016137.step4.timeout-reversal.json<br>TC-016156 → TD-TC-016156.step1.purchase.json, TD-TC-016156.step2.timeout-reversal.json<br>TC-016157 → TD-TC-016157.step1.purchase.json, TD-TC-016157.step2.timeout-reversal.json<br>TC-016161 → TD-TC-016161.step1.purchase.json, TD-TC-016161.step2.timeout-reversal.json<br>TC-016162 → TD-TC-016162.step1.purchase.json, TD-TC-016162.step2.timeout-reversal.json, TD-TC-016162.step3.timeout-reversal.json<br>TC-016163 → TD-TC-016163.step1.purchase.json, TD-TC-016163.step2.timeout-reversal.json<br>TC-016164 → TD-TC-016164.step1.purchase.json, TD-TC-016164.step2.timeout-reversal.json<br>TC-016165 → TD-TC-016165.step1.purchase.json, TD-TC-016165.step2.timeout-reversal.json<br>TC-016166 → TD-TC-016166.step1.purchase.json, TD-TC-016166.step2.timeout-reversal.json, TD-TC-016166.step3.timeout-reversal.json, TD-TC-016166.step4.timeout-reversal.json<br>TC-016193 → TD-TC-016193.step1.purchase.json, TD-TC-016193.step2.timeout-reversal.json<br>TC-016194 → TD-TC-016194.step1.purchase.json, TD-TC-016194.step2.timeout-reversal.json<br>TC-016198 → TD-TC-016198.step1.purchase.json, TD-TC-016198.step2.timeout-reversal.json<br>TC-016199 → TD-TC-016199.step1.purchase.json, TD-TC-016199.step2.timeout-reversal.json, TD-TC-016199.step3.timeout-reversal.json<br>TC-016200 → TD-TC-016200.step1.purchase.json, TD-TC-016200.step2.timeout-reversal.json<br>TC-016201 → TD-TC-016201.step1.purchase.json, TD-TC-016201.step2.timeout-reversal.json<br>TC-016202 → TD-TC-016202.step1.purchase.json, TD-TC-016202.step2.timeout-reversal.json<br>TC-016203 → TD-TC-016203.step1.purchase.json, TD-TC-016203.step2.timeout-reversal.json, TD-TC-016203.step3.timeout-reversal.json, TD-TC-016203.step4.timeout-reversal.json<br>TC-016221 → TD-TC-016221.step1.purchase.json, TD-TC-016221.step2.timeout-reversal.json<br>TC-016222 → TD-TC-016222.step1.purchase.json, TD-TC-016222.step2.timeout-reversal.json<br>TC-016226 → TD-TC-016226.step1.purchase.json, TD-TC-016226.step2.timeout-reversal.json<br>TC-016227 → TD-TC-016227.step1.purchase.json, TD-TC-016227.step2.timeout-reversal.json, TD-TC-016227.step3.timeout-reversal.json<br>TC-016228 → TD-TC-016228.step1.purchase.json, TD-TC-016228.step2.timeout-reversal.json<br>TC-016229 → TD-TC-016229.step1.purchase.json, TD-TC-016229.step2.timeout-reversal.json<br>TC-016230 → TD-TC-016230.step1.purchase.json, TD-TC-016230.step2.timeout-reversal.json<br>TC-016231 → TD-TC-016231.step1.purchase.json, TD-TC-016231.step2.timeout-reversal.json, TD-TC-016231.step3.timeout-reversal.json, TD-TC-016231.step4.timeout-reversal.json<br>TC-016249 → TD-TC-016249.step1.purchase.json, TD-TC-016249.step2.timeout-reversal.json<br>TC-016250 → TD-TC-016250.step1.purchase.json, TD-TC-016250.step2.timeout-reversal.json<br>TC-016254 → TD-TC-016254.step1.purchase.json, TD-TC-016254.step2.timeout-reversal.json<br>TC-016255 → TD-TC-016255.step1.purchase.json, TD-TC-016255.step2.timeout-reversal.json, TD-TC-016255.step3.timeout-reversal.json<br>TC-016256 → TD-TC-016256.step1.purchase.json, TD-TC-016256.step2.timeout-reversal.json<br>TC-016257 → TD-TC-016257.step1.purchase.json, TD-TC-016257.step2.timeout-reversal.json<br>TC-016258 → TD-TC-016258.step1.purchase.json, TD-TC-016258.step2.timeout-reversal.json<br>TC-016259 → TD-TC-016259.step1.purchase.json, TD-TC-016259.step2.timeout-reversal.json, TD-TC-016259.step3.timeout-reversal.json, TD-TC-016259.step4.timeout-reversal.json<br>TC-016277 → TD-TC-016277.step1.purchase.json, TD-TC-016277.step2.timeout-reversal.json<br>TC-016278 → TD-TC-016278.step1.purchase.json, TD-TC-016278.step2.timeout-reversal.json<br>TC-016281 → TD-TC-016281.step1.purchase.json, TD-TC-016281.step2.timeout-reversal.json<br>TC-016282 → TD-TC-016282.step1.purchase.json, TD-TC-016282.step2.timeout-reversal.json, TD-TC-016282.step3.timeout-reversal.json<br>TC-016283 → TD-TC-016283.step1.purchase.json, TD-TC-016283.step2.timeout-reversal.json<br>TC-016284 → TD-TC-016284.step1.purchase.json, TD-TC-016284.step2.timeout-reversal.json<br>TC-016285 → TD-TC-016285.step1.purchase.json, TD-TC-016285.step2.timeout-reversal.json<br>TC-016286 → TD-TC-016286.step1.purchase.json, TD-TC-016286.step2.timeout-reversal.json, TD-TC-016286.step3.timeout-reversal.json, TD-TC-016286.step4.timeout-reversal.json<br>TC-016306 → TD-TC-016306.step1.purchase.json, TD-TC-016306.step2.timeout-reversal.json<br>TC-016307 → TD-TC-016307.step1.purchase.json, TD-TC-016307.step2.timeout-reversal.json<br>TC-016311 → TD-TC-016311.step1.purchase.json, TD-TC-016311.step2.timeout-reversal.json<br>TC-016312 → TD-TC-016312.step1.purchase.json, TD-TC-016312.step2.timeout-reversal.json, TD-TC-016312.step3.timeout-reversal.json<br>TC-016313 → TD-TC-016313.step1.purchase.json, TD-TC-016313.step2.timeout-reversal.json<br>TC-016314 → TD-TC-016314.step1.purchase.json, TD-TC-016314.step2.timeout-reversal.json<br>TC-016315 → TD-TC-016315.step1.purchase.json, TD-TC-016315.step2.timeout-reversal.json<br>TC-016316 → TD-TC-016316.step1.purchase.json, TD-TC-016316.step2.timeout-reversal.json, TD-TC-016316.step3.timeout-reversal.json, TD-TC-016316.step4.timeout-reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '0930' (September 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3009'; the file repeats '0930', which read as YYMM is month '30' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 3009 (expiry as YYMM in the follow-on)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/star_pinless_debit/STAR_PINless_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016094** (BR11_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-016094.step1.purchase.json`, `TD-TC-016094.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-016094.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5532850622405045`**<br>• **Card Discretionary Block Data** = **`0930`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`160941`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-016094.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5532850622405045`**<br>• **Card Discretionary Block Data** = **`0930`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '0930' (September 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3009'; the file repeats '0930', which read as YYMM is month '30' - not a valid month. ❌<br>• **Actual** = `0930` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `3009` - the expiry as YYMM (the original's MMYY `0930` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 3009 (expiry as YYMM in the follow-on)<br><br>**Check by hand:** step 2, [TD-TC-016094.step2.timeout-reversal.json line 15](<../../../../30_11_11_full_run/star_pinless_debit/test_data/TD-TC-016094.step2.timeout-reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**20 TCs** (Main)<br>TC-016112 → TD-TC-016112.json<br>TC-016143 → TD-TC-016143.json<br>TC-016171 → TD-TC-016171.json<br>TC-016176 → TD-TC-016176.json<br>TC-016178 → TD-TC-016178.json<br>TC-016180 → TD-TC-016180.json<br>TC-016208 → TD-TC-016208.json<br>TC-016236 → TD-TC-016236.json<br>TC-016264 → TD-TC-016264.json<br>TC-016291 → TD-TC-016291.json<br>TC-016321 → TD-TC-016321.json<br>TC-016326 → TD-TC-016326.json<br>TC-016330 → TD-TC-016330.json<br>TC-016333 → TD-TC-016333.json<br>TC-016336 → TD-TC-016336.json<br>TC-016339 → TD-TC-016339.json<br>TC-016342 → TD-TC-016342.json<br>TC-016345 → TD-TC-016345.json<br>TC-016348 → TD-TC-016348.json<br>TC-016388 → TD-TC-016388.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>'0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** Card Type of the STAR PINless debit card (not BUYPASS fleet 001)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/star_pinless_debit/STAR_PINless_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016112** (BR11_TS1_TC33)<br>**Name:** *"BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** Response / oracle check: Purchase/Capture → declined (issuer decline)<br>**File:** `TD-TC-016112.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ❌<br>• **Account Number** = **`5111272281344689`**<br>• **Card Discretionary Block Data** = **`300720176180867`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`161121`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** '0001' has Card Type '001', not 020 (Credit). ❌<br>• **Actual** = `0001` ❌<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** Card Type of the STAR PINless debit card (not BUYPASS fleet 001)<br><br>**Check by hand:** step 1, [TD-TC-016112.json line 10](<../../../../30_11_11_full_run/star_pinless_debit/test_data/TD-TC-016112.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**174 TCs** (Main)<br>TC-016082 → TD-TC-016082.json<br>TC-016083 → TD-TC-016083.json<br>TC-016084 → TD-TC-016084.json<br>TC-016085 → TD-TC-016085.json<br>TC-016086 → TD-TC-016086.json<br>TC-016087 → TD-TC-016087.json<br>TC-016088 → TD-TC-016088.json<br>TC-016089 → TD-TC-016089.json<br>TC-016090 → TD-TC-016090.json<br>TC-016091 → TD-TC-016091.json<br>TC-016092 → TD-TC-016092.json<br>TC-016093 → TD-TC-016093.json<br>TC-016096 → TD-TC-016096.json<br>TC-016097 → TD-TC-016097.json<br>TC-016098 → TD-TC-016098.json<br>TC-016106 → TD-TC-016106.json<br>TC-016107 → TD-TC-016107.json<br>TC-016108 → TD-TC-016108.json<br>TC-016109 → TD-TC-016109.json<br>TC-016110 → TD-TC-016110.json<br>TC-016111 → TD-TC-016111.json<br>TC-016113 → TD-TC-016113.json<br>TC-016114 → TD-TC-016114.json<br>TC-016115 → TD-TC-016115.json<br>TC-016116 → TD-TC-016116.json<br>TC-016117 → TD-TC-016117.json<br>TC-016118 → TD-TC-016118.json<br>TC-016119 → TD-TC-016119.json<br>TC-016120 → TD-TC-016120.json<br>TC-016121 → TD-TC-016121.json<br>TC-016122 → TD-TC-016122.json<br>TC-016123 → TD-TC-016123.json<br>TC-016124 → TD-TC-016124.json<br>TC-016125 → TD-TC-016125.json<br>TC-016128 → TD-TC-016128.json<br>TC-016129 → TD-TC-016129.json<br>TC-016130 → TD-TC-016130.json<br>TC-016131 → TD-TC-016131.json<br>TC-016139 → TD-TC-016139.json<br>TC-016140 → TD-TC-016140.json<br>TC-016141 → TD-TC-016141.json<br>TC-016142 → TD-TC-016142.json<br>TC-016144 → TD-TC-016144.json<br>TC-016145 → TD-TC-016145.json<br>TC-016147 → TD-TC-016147.json<br>TC-016148 → TD-TC-016148.json<br>TC-016149 → TD-TC-016149.json<br>TC-016150 → TD-TC-016150.json<br>TC-016152 → TD-TC-016152.json<br>TC-016153 → TD-TC-016153.json<br>TC-016154 → TD-TC-016154.json<br>TC-016155 → TD-TC-016155.json<br>TC-016158 → TD-TC-016158.json<br>TC-016160 → TD-TC-016160.json<br>TC-016168 → TD-TC-016168.json<br>TC-016169 → TD-TC-016169.json<br>TC-016170 → TD-TC-016170.json<br>TC-016173 → TD-TC-016173.json<br>TC-016174 → TD-TC-016174.json<br>TC-016175 → TD-TC-016175.json<br>TC-016177 → TD-TC-016177.json<br>TC-016179 → TD-TC-016179.json<br>TC-016181 → TD-TC-016181.json<br>TC-016182 → TD-TC-016182.json<br>TC-016184 → TD-TC-016184.json<br>TC-016185 → TD-TC-016185.json<br>TC-016186 → TD-TC-016186.json<br>TC-016187 → TD-TC-016187.json<br>TC-016189 → TD-TC-016189.json<br>TC-016190 → TD-TC-016190.json<br>TC-016191 → TD-TC-016191.json<br>TC-016192 → TD-TC-016192.json<br>TC-016195 → TD-TC-016195.json<br>TC-016197 → TD-TC-016197.json<br>TC-016205 → TD-TC-016205.json<br>TC-016206 → TD-TC-016206.json<br>TC-016207 → TD-TC-016207.json<br>TC-016210 → TD-TC-016210.json<br>TC-016212 → TD-TC-016212.json<br>TC-016213 → TD-TC-016213.json<br>TC-016214 → TD-TC-016214.json<br>TC-016215 → TD-TC-016215.json<br>TC-016217 → TD-TC-016217.json<br>TC-016218 → TD-TC-016218.json<br>TC-016219 → TD-TC-016219.json<br>TC-016220 → TD-TC-016220.json<br>TC-016223 → TD-TC-016223.json<br>TC-016225 → TD-TC-016225.json<br>TC-016233 → TD-TC-016233.json<br>TC-016234 → TD-TC-016234.json<br>TC-016235 → TD-TC-016235.json<br>TC-016238 → TD-TC-016238.json<br>TC-016240 → TD-TC-016240.json<br>TC-016241 → TD-TC-016241.json<br>TC-016242 → TD-TC-016242.json<br>TC-016243 → TD-TC-016243.json<br>TC-016245 → TD-TC-016245.json<br>TC-016246 → TD-TC-016246.json<br>TC-016247 → TD-TC-016247.json<br>TC-016248 → TD-TC-016248.json<br>TC-016251 → TD-TC-016251.json<br>TC-016253 → TD-TC-016253.json<br>TC-016261 → TD-TC-016261.json<br>TC-016262 → TD-TC-016262.json<br>TC-016263 → TD-TC-016263.json<br>TC-016266 → TD-TC-016266.json<br>TC-016268 → TD-TC-016268.json<br>TC-016269 → TD-TC-016269.json<br>TC-016270 → TD-TC-016270.json<br>TC-016271 → TD-TC-016271.json<br>TC-016273 → TD-TC-016273.json<br>TC-016274 → TD-TC-016274.json<br>TC-016275 → TD-TC-016275.json<br>TC-016276 → TD-TC-016276.json<br>TC-016279 → TD-TC-016279.json<br>TC-016280 → TD-TC-016280.json<br>TC-016288 → TD-TC-016288.json<br>TC-016289 → TD-TC-016289.json<br>TC-016293 → TD-TC-016293.json<br>TC-016294 → TD-TC-016294.json<br>TC-016295 → TD-TC-016295.json<br>TC-016297 → TD-TC-016297.json<br>TC-016298 → TD-TC-016298.json<br>TC-016299 → TD-TC-016299.json<br>TC-016300 → TD-TC-016300.json<br>TC-016302 → TD-TC-016302.json<br>TC-016303 → TD-TC-016303.json<br>TC-016304 → TD-TC-016304.json<br>TC-016305 → TD-TC-016305.json<br>TC-016308 → TD-TC-016308.json<br>TC-016310 → TD-TC-016310.json<br>TC-016318 → TD-TC-016318.json<br>TC-016319 → TD-TC-016319.json<br>TC-016320 → TD-TC-016320.json<br>TC-016323 → TD-TC-016323.json<br>TC-016325 → TD-TC-016325.json<br>TC-016327 → TD-TC-016327.json<br>TC-016329 → TD-TC-016329.json<br>TC-016331 → TD-TC-016331.json<br>TC-016334 → TD-TC-016334.json<br>TC-016337 → TD-TC-016337.json<br>TC-016340 → TD-TC-016340.json<br>TC-016343 → TD-TC-016343.json<br>TC-016346 → TD-TC-016346.json<br>TC-016349 → TD-TC-016349.json<br>TC-016350 → TD-TC-016350.json<br>TC-016351 → TD-TC-016351.json<br>TC-016352 → TD-TC-016352.json<br>TC-016353 → TD-TC-016353.json<br>TC-016354 → TD-TC-016354.json<br>TC-016355 → TD-TC-016355.json<br>TC-016356 → TD-TC-016356.json<br>TC-016357 → TD-TC-016357.json<br>TC-016358 → TD-TC-016358.json<br>TC-016359 → TD-TC-016359.json<br>TC-016360 → TD-TC-016360.json<br>TC-016361 → TD-TC-016361.json<br>TC-016362 → TD-TC-016362.json<br>TC-016363 → TD-TC-016363.json<br>TC-016364 → TD-TC-016364.json<br>TC-016365 → TD-TC-016365.json<br>TC-016366 → TD-TC-016366.json<br>TC-016367 → TD-TC-016367.json<br>TC-016368 → TD-TC-016368.json<br>TC-016369 → TD-TC-016369.json<br>TC-016370 → TD-TC-016370.json<br>TC-016371 → TD-TC-016371.json<br>TC-016372 → TD-TC-016372.json<br>TC-016373 → TD-TC-016373.json<br>TC-016374 → TD-TC-016374.json<br>TC-016375 → TD-TC-016375.json<br>TC-016376 → TD-TC-016376.json<br>TC-016377 → TD-TC-016377.json<br>TC-016378 → TD-TC-016378.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>'0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** Card Type for a STAR PINless debit card (validator: 020)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/star_pinless_debit/STAR_PINless_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016082** (BR11_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-016082.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ❌<br>• **Account Number** = **`5533769022256650`**<br>• **Card Discretionary Block Data** = **`29082010075718467812`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`160821`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** '0001' has Card Type '001', not 020 (Credit). ❌<br>• **Actual** = `0001` ❌<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** Card Type for a STAR PINless debit card (validator: 020)<br><br>**Check by hand:** step 1, [TD-TC-016082.json line 10](<../../../../30_11_11_full_run/star_pinless_debit/test_data/TD-TC-016082.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**6 TCs** (Main)<br>TC-016277 → TD-TC-016277.step1.purchase.json, TD-TC-016277.step2.timeout-reversal.json<br>TC-016278 → TD-TC-016278.step1.purchase.json, TD-TC-016278.step2.timeout-reversal.json<br>TC-016282 → TD-TC-016282.step1.purchase.json, TD-TC-016282.step2.timeout-reversal.json, TD-TC-016282.step3.timeout-reversal.json<br>TC-016283 → TD-TC-016283.step1.purchase.json, TD-TC-016283.step2.timeout-reversal.json<br>TC-016291 → TD-TC-016291.json<br>TC-016345 → TD-TC-016345.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/star_pinless_debit/STAR_PINless_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016277** (BR11_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-016277.step1.purchase.json`, `TD-TC-016277.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-016277.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5567216208958229`**<br>• **Card Discretionary Block Data** = **`0328`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`162771`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-016277.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5567216208958229`**<br>• **Card Discretionary Block Data** = **`0328`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-016277.step1.purchase.json line 27](<../../../../30_11_11_full_run/star_pinless_debit/test_data/TD-TC-016277.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**54 TCs** (Main)<br>TC-016095 → TD-TC-016095.step1.purchase.json, TD-TC-016095.step2.timeout-reversal.json<br>TC-016099 → TD-TC-016099.step1.purchase.json, TD-TC-016099.step2.timeout-reversal.json<br>TC-016100 → TD-TC-016100.step1.purchase.json, TD-TC-016100.step2.timeout-reversal.json, TD-TC-016100.step3.timeout-reversal.json<br>TC-016101 → TD-TC-016101.step1.purchase.json, TD-TC-016101.step2.timeout-reversal.json<br>TC-016102 → TD-TC-016102.step1.purchase.json, TD-TC-016102.step2.timeout-reversal.json<br>TC-016103 → TD-TC-016103.step1.purchase.json, TD-TC-016103.step2.timeout-reversal.json<br>TC-016104 → TD-TC-016104.step1.purchase.json, TD-TC-016104.step2.timeout-reversal.json, TD-TC-016104.step3.timeout-reversal.json, TD-TC-016104.step4.timeout-reversal.json<br>TC-016105 → TD-TC-016105.step1.purchase.json, TD-TC-016105.step2.totals.json<br>TC-016126 → TD-TC-016126.step1.purchase.json, TD-TC-016126.step2.timeout-reversal.json<br>TC-016127 → TD-TC-016127.step1.purchase.json, TD-TC-016127.step2.timeout-reversal.json<br>TC-016132 → TD-TC-016132.step1.purchase.json, TD-TC-016132.step2.timeout-reversal.json<br>TC-016133 → TD-TC-016133.step1.purchase.json, TD-TC-016133.step2.timeout-reversal.json, TD-TC-016133.step3.timeout-reversal.json<br>TC-016134 → TD-TC-016134.step1.purchase.json, TD-TC-016134.step2.timeout-reversal.json<br>TC-016135 → TD-TC-016135.step1.purchase.json, TD-TC-016135.step2.timeout-reversal.json<br>TC-016136 → TD-TC-016136.step1.purchase.json, TD-TC-016136.step2.timeout-reversal.json<br>TC-016137 → TD-TC-016137.step1.purchase.json, TD-TC-016137.step2.timeout-reversal.json, TD-TC-016137.step3.timeout-reversal.json, TD-TC-016137.step4.timeout-reversal.json<br>TC-016138 → TD-TC-016138.step1.purchase.json, TD-TC-016138.step2.totals.json<br>TC-016156 → TD-TC-016156.step1.purchase.json, TD-TC-016156.step2.timeout-reversal.json<br>TC-016157 → TD-TC-016157.step1.purchase.json, TD-TC-016157.step2.timeout-reversal.json<br>TC-016161 → TD-TC-016161.step1.purchase.json, TD-TC-016161.step2.timeout-reversal.json<br>TC-016162 → TD-TC-016162.step1.purchase.json, TD-TC-016162.step2.timeout-reversal.json, TD-TC-016162.step3.timeout-reversal.json<br>TC-016163 → TD-TC-016163.step1.purchase.json, TD-TC-016163.step2.timeout-reversal.json<br>TC-016164 → TD-TC-016164.step1.purchase.json, TD-TC-016164.step2.timeout-reversal.json<br>TC-016165 → TD-TC-016165.step1.purchase.json, TD-TC-016165.step2.timeout-reversal.json<br>TC-016166 → TD-TC-016166.step1.purchase.json, TD-TC-016166.step2.timeout-reversal.json, TD-TC-016166.step3.timeout-reversal.json, TD-TC-016166.step4.timeout-reversal.json<br>TC-016167 → TD-TC-016167.step1.purchase.json, TD-TC-016167.step2.totals.json<br>TC-016193 → TD-TC-016193.step1.purchase.json, TD-TC-016193.step2.timeout-reversal.json<br>TC-016194 → TD-TC-016194.step1.purchase.json, TD-TC-016194.step2.timeout-reversal.json<br>TC-016198 → TD-TC-016198.step1.purchase.json, TD-TC-016198.step2.timeout-reversal.json<br>TC-016199 → TD-TC-016199.step1.purchase.json, TD-TC-016199.step2.timeout-reversal.json, TD-TC-016199.step3.timeout-reversal.json<br>TC-016200 → TD-TC-016200.step1.purchase.json, TD-TC-016200.step2.timeout-reversal.json<br>TC-016201 → TD-TC-016201.step1.purchase.json, TD-TC-016201.step2.timeout-reversal.json<br>TC-016202 → TD-TC-016202.step1.purchase.json, TD-TC-016202.step2.timeout-reversal.json<br>TC-016203 → TD-TC-016203.step1.purchase.json, TD-TC-016203.step2.timeout-reversal.json, TD-TC-016203.step3.timeout-reversal.json, TD-TC-016203.step4.timeout-reversal.json<br>TC-016204 → TD-TC-016204.step1.purchase.json, TD-TC-016204.step2.totals.json<br>TC-016306 → TD-TC-016306.step1.purchase.json, TD-TC-016306.step2.timeout-reversal.json<br>TC-016307 → TD-TC-016307.step1.purchase.json, TD-TC-016307.step2.timeout-reversal.json<br>TC-016311 → TD-TC-016311.step1.purchase.json, TD-TC-016311.step2.timeout-reversal.json<br>TC-016312 → TD-TC-016312.step1.purchase.json, TD-TC-016312.step2.timeout-reversal.json, TD-TC-016312.step3.timeout-reversal.json<br>TC-016313 → TD-TC-016313.step1.purchase.json, TD-TC-016313.step2.timeout-reversal.json<br>TC-016314 → TD-TC-016314.step1.purchase.json, TD-TC-016314.step2.timeout-reversal.json<br>TC-016315 → TD-TC-016315.step1.purchase.json, TD-TC-016315.step2.timeout-reversal.json<br>TC-016316 → TD-TC-016316.step1.purchase.json, TD-TC-016316.step2.timeout-reversal.json, TD-TC-016316.step3.timeout-reversal.json, TD-TC-016316.step4.timeout-reversal.json<br>TC-016317 → TD-TC-016317.step1.purchase.json, TD-TC-016317.step2.totals.json<br>TC-016324 → TD-TC-016324.step1.return.json, TD-TC-016324.step2.totals.json<br>TC-016328 → TD-TC-016328.step1.return.json, TD-TC-016328.step2.totals.json<br>TC-016332 → TD-TC-016332.step1.return.json, TD-TC-016332.step2.totals.json<br>TC-016335 → TD-TC-016335.step1.return.json, TD-TC-016335.step2.totals.json<br>TC-016347 → TD-TC-016347.step1.return.json, TD-TC-016347.step2.totals.json<br>TC-016379 → TD-TC-016379.json<br>TC-016380 → TD-TC-016380.json<br>TC-016381 → TD-TC-016381.json<br>TC-016384 → TD-TC-016384.json<br>TC-016385 → TD-TC-016385.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card read from the chip or stripe, but the card data is only an MMYY expiry)<br>`D-13`

</td>
<td align="left" valign="top">

**Card read from the chip or stripe, but the card data is only an MMYY expiry.**<br><br>**What the checker reports:** '1127' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-016094.<br><br>**Fix:** A value that meets: AN, variable length 51.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=79>)<br>
**ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=80>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/star_pinless_debit/STAR_PINless_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016095** (BR11_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-016095.step1.purchase.json`, `TD-TC-016095.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-016095.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5533655496573029`**<br>• **Card Discretionary Block Data** = **`1127`** ⚠️<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`160951`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-016095.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5533655496573029`**<br>• **Card Discretionary Block Data** = **`1127`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`160951`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '1127' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. ⚠️<br>• **Actual** = `1127` ⚠️<br>• **Expected** = `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.<br><br>**Corrected version.** A value that meets: AN, variable length 51.<br><br>**Check by hand:** step 1, [TD-TC-016095.step1.purchase.json line 15](<../../../../30_11_11_full_run/star_pinless_debit/test_data/TD-TC-016095.step1.purchase.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-016266 → TD-TC-016266.json<br>TC-016268 → TD-TC-016268.json<br>TC-016269 → TD-TC-016269.json<br>TC-016270 → TD-TC-016270.json<br>TC-016271 → TD-TC-016271.json<br>TC-016273 → TD-TC-016273.json<br>TC-016274 → TD-TC-016274.json<br>TC-016275 → TD-TC-016275.json<br>TC-016276 → TD-TC-016276.json<br>TC-016279 → TD-TC-016279.json<br>TC-016280 → TD-TC-016280.json<br>TC-016281 → TD-TC-016281.step1.purchase.json, TD-TC-016281.step2.timeout-reversal.json<br>TC-016284 → TD-TC-016284.step1.purchase.json, TD-TC-016284.step2.timeout-reversal.json<br>TC-016285 → TD-TC-016285.step1.purchase.json, TD-TC-016285.step2.timeout-reversal.json<br>TC-016286 → TD-TC-016286.step1.purchase.json, TD-TC-016286.step2.timeout-reversal.json, TD-TC-016286.step3.timeout-reversal.json, TD-TC-016286.step4.timeout-reversal.json<br>TC-016287 → TD-TC-016287.step1.purchase.json, TD-TC-016287.step2.totals.json<br>TC-016288 → TD-TC-016288.json<br>TC-016289 → TD-TC-016289.json<br>TC-016293 → TD-TC-016293.json<br>TC-016294 → TD-TC-016294.json<br>TC-016343 → TD-TC-016343.json<br>TC-016344 → TD-TC-016344.step1.return.json, TD-TC-016344.step2.totals.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/star_pinless_debit/STAR_PINless_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016266** (BR11_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-016266.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5562402119587522`**<br>• **Card Discretionary Block Data** = **`0232`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`162661`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-016266.json line 58](<../../../../30_11_11_full_run/star_pinless_debit/test_data/TD-TC-016266.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-016177 → TD-TC-016177.json<br>TC-016179 → TD-TC-016179.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/star_pinless_debit/STAR_PINless_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016177** (BR11_TS3_TC29)<br>**Name:** *"BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-016177.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5569575407234684`**<br>• **Card Discretionary Block Data** = **`2911`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`161771`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a reversal. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-016177.json line 23](<../../../../30_11_11_full_run/star_pinless_debit/test_data/TD-TC-016177.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**67 TCs** (Main)<br>TC-016099 → TD-TC-016099.step1.purchase.json, TD-TC-016099.step2.timeout-reversal.json<br>TC-016100 → TD-TC-016100.step1.purchase.json, TD-TC-016100.step2.timeout-reversal.json, TD-TC-016100.step3.timeout-reversal.json<br>TC-016102 → TD-TC-016102.step1.purchase.json, TD-TC-016102.step2.timeout-reversal.json<br>TC-016103 → TD-TC-016103.step1.purchase.json, TD-TC-016103.step2.timeout-reversal.json<br>TC-016104 → TD-TC-016104.step1.purchase.json, TD-TC-016104.step2.timeout-reversal.json, TD-TC-016104.step3.timeout-reversal.json, TD-TC-016104.step4.timeout-reversal.json<br>TC-016132 → TD-TC-016132.step1.purchase.json, TD-TC-016132.step2.timeout-reversal.json<br>TC-016133 → TD-TC-016133.step1.purchase.json, TD-TC-016133.step2.timeout-reversal.json, TD-TC-016133.step3.timeout-reversal.json<br>TC-016135 → TD-TC-016135.step1.purchase.json, TD-TC-016135.step2.timeout-reversal.json<br>TC-016136 → TD-TC-016136.step1.purchase.json, TD-TC-016136.step2.timeout-reversal.json<br>TC-016137 → TD-TC-016137.step1.purchase.json, TD-TC-016137.step2.timeout-reversal.json, TD-TC-016137.step3.timeout-reversal.json, TD-TC-016137.step4.timeout-reversal.json<br>TC-016161 → TD-TC-016161.step1.purchase.json, TD-TC-016161.step2.timeout-reversal.json<br>TC-016162 → TD-TC-016162.step1.purchase.json, TD-TC-016162.step2.timeout-reversal.json, TD-TC-016162.step3.timeout-reversal.json<br>TC-016164 → TD-TC-016164.step1.purchase.json, TD-TC-016164.step2.timeout-reversal.json<br>TC-016165 → TD-TC-016165.step1.purchase.json, TD-TC-016165.step2.timeout-reversal.json<br>TC-016166 → TD-TC-016166.step1.purchase.json, TD-TC-016166.step2.timeout-reversal.json, TD-TC-016166.step3.timeout-reversal.json, TD-TC-016166.step4.timeout-reversal.json<br>TC-016179 → TD-TC-016179.json<br>TC-016181 → TD-TC-016181.json<br>TC-016198 → TD-TC-016198.step1.purchase.json, TD-TC-016198.step2.timeout-reversal.json<br>TC-016199 → TD-TC-016199.step1.purchase.json, TD-TC-016199.step2.timeout-reversal.json, TD-TC-016199.step3.timeout-reversal.json<br>TC-016201 → TD-TC-016201.step1.purchase.json, TD-TC-016201.step2.timeout-reversal.json<br>TC-016202 → TD-TC-016202.step1.purchase.json, TD-TC-016202.step2.timeout-reversal.json<br>TC-016203 → TD-TC-016203.step1.purchase.json, TD-TC-016203.step2.timeout-reversal.json, TD-TC-016203.step3.timeout-reversal.json, TD-TC-016203.step4.timeout-reversal.json<br>TC-016226 → TD-TC-016226.step1.purchase.json, TD-TC-016226.step2.timeout-reversal.json<br>TC-016227 → TD-TC-016227.step1.purchase.json, TD-TC-016227.step2.timeout-reversal.json, TD-TC-016227.step3.timeout-reversal.json<br>TC-016229 → TD-TC-016229.step1.purchase.json, TD-TC-016229.step2.timeout-reversal.json<br>TC-016230 → TD-TC-016230.step1.purchase.json, TD-TC-016230.step2.timeout-reversal.json<br>TC-016231 → TD-TC-016231.step1.purchase.json, TD-TC-016231.step2.timeout-reversal.json, TD-TC-016231.step3.timeout-reversal.json, TD-TC-016231.step4.timeout-reversal.json<br>TC-016254 → TD-TC-016254.step1.purchase.json, TD-TC-016254.step2.timeout-reversal.json<br>TC-016255 → TD-TC-016255.step1.purchase.json, TD-TC-016255.step2.timeout-reversal.json, TD-TC-016255.step3.timeout-reversal.json<br>TC-016257 → TD-TC-016257.step1.purchase.json, TD-TC-016257.step2.timeout-reversal.json<br>TC-016258 → TD-TC-016258.step1.purchase.json, TD-TC-016258.step2.timeout-reversal.json<br>TC-016259 → TD-TC-016259.step1.purchase.json, TD-TC-016259.step2.timeout-reversal.json, TD-TC-016259.step3.timeout-reversal.json, TD-TC-016259.step4.timeout-reversal.json<br>TC-016281 → TD-TC-016281.step1.purchase.json, TD-TC-016281.step2.timeout-reversal.json<br>TC-016282 → TD-TC-016282.step1.purchase.json, TD-TC-016282.step2.timeout-reversal.json, TD-TC-016282.step3.timeout-reversal.json<br>TC-016284 → TD-TC-016284.step1.purchase.json, TD-TC-016284.step2.timeout-reversal.json<br>TC-016285 → TD-TC-016285.step1.purchase.json, TD-TC-016285.step2.timeout-reversal.json<br>TC-016286 → TD-TC-016286.step1.purchase.json, TD-TC-016286.step2.timeout-reversal.json, TD-TC-016286.step3.timeout-reversal.json, TD-TC-016286.step4.timeout-reversal.json<br>TC-016311 → TD-TC-016311.step1.purchase.json, TD-TC-016311.step2.timeout-reversal.json<br>TC-016312 → TD-TC-016312.step1.purchase.json, TD-TC-016312.step2.timeout-reversal.json, TD-TC-016312.step3.timeout-reversal.json<br>TC-016314 → TD-TC-016314.step1.purchase.json, TD-TC-016314.step2.timeout-reversal.json<br>TC-016315 → TD-TC-016315.step1.purchase.json, TD-TC-016315.step2.timeout-reversal.json<br>TC-016316 → TD-TC-016316.step1.purchase.json, TD-TC-016316.step2.timeout-reversal.json, TD-TC-016316.step3.timeout-reversal.json, TD-TC-016316.step4.timeout-reversal.json<br>TC-016323 → TD-TC-016323.json<br>TC-016324 → TD-TC-016324.step1.return.json, TD-TC-016324.step2.totals.json<br>TC-016325 → TD-TC-016325.json<br>TC-016327 → TD-TC-016327.json<br>TC-016328 → TD-TC-016328.step1.return.json, TD-TC-016328.step2.totals.json<br>TC-016329 → TD-TC-016329.json<br>TC-016331 → TD-TC-016331.json<br>TC-016332 → TD-TC-016332.step1.return.json, TD-TC-016332.step2.totals.json<br>TC-016334 → TD-TC-016334.json<br>TC-016335 → TD-TC-016335.step1.return.json, TD-TC-016335.step2.totals.json<br>TC-016337 → TD-TC-016337.json<br>TC-016338 → TD-TC-016338.step1.return.json, TD-TC-016338.step2.totals.json<br>TC-016340 → TD-TC-016340.json<br>TC-016341 → TD-TC-016341.step1.return.json, TD-TC-016341.step2.totals.json<br>TC-016343 → TD-TC-016343.json<br>TC-016344 → TD-TC-016344.step1.return.json, TD-TC-016344.step2.totals.json<br>TC-016346 → TD-TC-016346.json<br>TC-016347 → TD-TC-016347.step1.return.json, TD-TC-016347.step2.totals.json<br>TC-016365 → TD-TC-016365.json<br>TC-016366 → TD-TC-016366.json<br>TC-016367 → TD-TC-016367.json<br>TC-016368 → TD-TC-016368.json<br>TC-016369 → TD-TC-016369.json<br>TC-016370 → TD-TC-016370.json<br>TC-016371 → TD-TC-016371.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-016177.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/star_pinless_debit/STAR_PINless_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016099** (BR11_TS1_TC20)<br>**Name:** *"BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]"*<br>**Goal:** Valid flow: Purchase/Capture → Time-out Reversal<br>**File:** `TD-TC-016099.step1.purchase.json`, `TD-TC-016099.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-016099.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5565788963271602`**<br>• **Card Discretionary Block Data** = **`0731`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`160991`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-016099.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5565788963271602`**<br>• **Card Discretionary Block Data** = **`0731`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`160991`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 18](<../../../../30_11_11_full_run/star_pinless_debit/test_cases/test_cases.jsonl#L18>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**31 TCs** (Main)<br>TC-016083 → TD-TC-016083.json<br>TC-016089 → TD-TC-016089.json<br>TC-016090 → TD-TC-016090.json<br>TC-016096 → TD-TC-016096.json<br>TC-016115 → TD-TC-016115.json<br>TC-016121 → TD-TC-016121.json<br>TC-016122 → TD-TC-016122.json<br>TC-016128 → TD-TC-016128.json<br>TC-016145 → TD-TC-016145.json<br>TC-016152 → TD-TC-016152.json<br>TC-016158 → TD-TC-016158.json<br>TC-016182 → TD-TC-016182.json<br>TC-016189 → TD-TC-016189.json<br>TC-016195 → TD-TC-016195.json<br>TC-016210 → TD-TC-016210.json<br>TC-016217 → TD-TC-016217.json<br>TC-016223 → TD-TC-016223.json<br>TC-016238 → TD-TC-016238.json<br>TC-016245 → TD-TC-016245.json<br>TC-016251 → TD-TC-016251.json<br>TC-016266 → TD-TC-016266.json<br>TC-016273 → TD-TC-016273.json<br>TC-016279 → TD-TC-016279.json<br>TC-016295 → TD-TC-016295.json<br>TC-016302 → TD-TC-016302.json<br>TC-016308 → TD-TC-016308.json<br>TC-016379 → TD-TC-016379.json<br>TC-016380 → TD-TC-016380.json<br>TC-016381 → TD-TC-016381.json<br>TC-016384 → TD-TC-016384.json<br>TC-016385 → TD-TC-016385.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/star_pinless_debit/STAR_PINless_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016083** (BR11_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-016083.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5533769022256650`**<br>• **Card Discretionary Block Data** = **`29082010075718467812`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`160831`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/star_pinless_debit/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-016388 → TD-TC-016388.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/star_pinless_debit/STAR_PINless_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016388** (BR11_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-016388.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5533656390491870`**<br>• **Card Discretionary Block Data** = **`32082018093020463412`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`163881`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 280](<../../../../30_11_11_full_run/star_pinless_debit/test_cases/test_cases.jsonl#L280>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**Main**<br>`TC-016266`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of response Table 039 (I-049/26).**<br><br>Worklist main A4 (30-11): opened TD-TC-016266/016268/016269.json; response-side rule, cannot be certified from the request.<br><br>**Action:** Table 039 returned only when request had I-049/26<br><br>**Recorded review:** `ff25b7c8`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/star_pinless_debit/STAR_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016266** (BR11_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-016266.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `response Table 039 (I-049/26)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C, no I-049/26` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A4 (30-11): opened TD-TC-016266/016268/016269.json; response-side rule, cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 039 returned only when request had I-049/26

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-016266`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of response Table 045 (I-049/27).**<br><br>Worklist main A5 (30-11): opened TD-TC-016266/016268/016269.json; response-side rule, cannot be certified from the request.<br><br>**Action:** Table 045 returned only if I-049/27 = Y<br><br>**Recorded review:** `5c6c2864`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/star_pinless_debit/STAR_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016266** (BR11_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-016266.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `response Table 045 (I-049/27)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C, no I-049/27` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A5 (30-11): opened TD-TC-016266/016268/016269.json; response-side rule, cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 045 returned only if I-049/27 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-016094`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '='.**<br><br>Worklist main C3 (30-11): opened TD-TC-016094.step1.purchase.json; chip read (T005 051) carries only an MMYY expiry - precedent: D-13 expiry-only card data on chip/stripe tests is NEEDS_SME.<br><br>**Action:** Track 2 equivalent discretionary data for a chip read<br><br>**Recorded review:** `f11f2582`; **NEEDS_SME**; confidence `low`; rules read: ELEM-A-RULE-010<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/star_pinless_debit/STAR_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016094** (BR11_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-016094.step1.purchase.json`, `TD-TC-016094.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 1 Segment 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0930 with Table 005 entry mode 051 (chip)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): opened TD-TC-016094.step1.purchase.json; chip read (T005 051) carries only an MMYY expiry - precedent: D-13 expiry-only card data on chip/stripe tests is NEEDS_SME. ⚠️<br><br>**Step 4: Action.** Track 2 equivalent discretionary data for a chip read

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-016178`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TC-016178 and its TD; the premise rests on Mail/Phone Reversal being absent from the PINless POS Debit supported list (quoted in TC-016177 open items) while the validator cites the credit list - whether omission means decline is for BUYPASS/SME.<br><br>**Action:** a negative premise ATL105 states<br><br>**Recorded review:** `155f11ac`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/star_pinless_debit/STAR_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016178** (BR11_TS3_TC30)<br>**Name:** *"BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 STAR PINless POS Debit card (transaction not supported) → declined<br>**File:** `TD-TC-016178.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (Transaction Type C) on a STAR PINless POS Debit card expected declined` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TC-016178 and its TD; the premise rests on Mail/Phone Reversal being absent from the PINless POS Debit supported list (quoted in TC-016177 open items) while the validator cites the credit list - whether omission means decline is for BUYPASS/SME. ⚠️<br><br>**Step 4: Action.** a negative premise ATL105 states

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-016177`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened TC-016177 (Purchase Reversal, support to confirm); several acceptable codes without a stated host setup - precedent C-04: NEEDS_SME.<br><br>**Action:** one expected Response Code<br><br>**Recorded review:** `a820d422`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/star_pinless_debit/STAR_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016177** (BR11_TS3_TC29)<br>**Name:** *"BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-016177.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC-016177 (Purchase Reversal, support to confirm); several acceptable codes without a stated host setup - precedent C-04: NEEDS_SME. ⚠️<br><br>**Step 4: Action.** one expected Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-016266`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TD-TC-016266.json; no compendium rule fixes the expiry format for entry mode 10 (ELEM-A-RULE-036 covers manually keyed cards), so it stays an SME point.<br><br>**Action:** expiry format for stored credentials to confirm<br><br>**Recorded review:** `a6d51ccb`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/star_pinless_debit/STAR_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016266** (BR11_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-016266.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `0232 with T005 101` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TD-TC-016266.json; no compendium rule fixes the expiry format for entry mode 10 (ELEM-A-RULE-036 covers manually keyed cards), so it stays an SME point. ⚠️<br><br>**Step 4: Action.** expiry format for stored credentials to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-016324`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C9 (30-11): opened TD-TC-016324 step1/step2 and sidecar; the return makes the net amount negative and ATL105 states no sign for totals amounts, so BUYPASS must confirm.<br><br>**Action:** representation of a negative net after a Merchandise Return<br><br>**Recorded review:** `74072c14`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/star_pinless_debit/STAR_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016324** (BR11_TS9_TC3)<br>**Name:** *"BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-016324.step1.return.json`, `TD-TC-016324.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Segment 105 totals`<br><br>**Step 2: What the test data sends / setup.** `CC count 00001, amount 00000000, grand total 00000000 (declared stand-ins)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TD-TC-016324 step1/step2 and sidecar; the return makes the net amount negative and ATL105 states no sign for totals amounts, so BUYPASS must confirm. ⚠️<br><br>**Step 4: Action.** representation of a negative net after a Merchandise Return

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-016127 → TD-TC-016127.step1.purchase.json, TD-TC-016127.step2.timeout-reversal.json<br>TC-016157 → TD-TC-016157.step1.purchase.json, TD-TC-016157.step2.timeout-reversal.json<br>TC-016194 → TD-TC-016194.step1.purchase.json, TD-TC-016194.step2.timeout-reversal.json<br>TC-016222 → TD-TC-016222.step1.purchase.json, TD-TC-016222.step2.timeout-reversal.json<br>TC-016250 → TD-TC-016250.step1.purchase.json, TD-TC-016250.step2.timeout-reversal.json<br>TC-016278 → TD-TC-016278.step1.purchase.json, TD-TC-016278.step2.timeout-reversal.json<br>TC-016307 → TD-TC-016307.step1.purchase.json, TD-TC-016307.step2.timeout-reversal.json<br>TC-016387 → TD-TC-016387.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/star_pinless_debit/STAR_PINless_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016127** (BR11_TS2_TC16)<br>**Name:** *"BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-016127.step1.purchase.json`, `TD-TC-016127.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-016127.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-016095`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): opened TD-TC-016095 step1/step2; the different Terminal Identifier is the deliberate negative value of the test and a generated environment value (part D ba_dev_filter C-07), not a test data defect.<br><br>**Conclusion:** a different terminal for the negative test<br><br>**Recorded review:** `3bda6d70`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/star_pinless_debit/STAR_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016095** (BR11_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-016095.step1.purchase.json`, `TD-TC-016095.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1 JX41894821001)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TD-TC-016095 step1/step2; the different Terminal Identifier is the deliberate negative value of the test and a generated environment value (part D ba_dev_filter C-07), not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** a different terminal for the negative test

</td>
</tr>
</tbody>
</table>
