# Run Set 30-11-2026: Defect Sheet (Maestro Direct PINless, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/maestro_direct_pinless_debit/test_cases/test_cases.jsonl>) (288 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/maestro_direct_pinless_debit/test_data>) (392 files)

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

**Main:** `atl105-full-generated-db31569dd2`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `maestro_direct_pinless_debit:main:20261130-222436-676dc5` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** BLOCKED 4 · FAIL 283 · REVIEW 1

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [Maestro_Direct_PINless_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/maestro_direct_pinless_debit/Maestro_Direct_PINless_Defect_Demo_Sheet.md>) · easy-read: [Maestro_Direct_PINless_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/maestro_direct_pinless_debit/Maestro_Direct_PINless_Defect_Sheet_Easy_Read.md>)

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

24-25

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

Recorded rejected findings (2 results)

</td>
<td align="left" valign="top">

24-25

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

6 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 5 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `maestro_direct_pinless_debit@20261130-222436-676dc5`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**64 TCs** (Main)<br>TC-029080 → TD-TC-029080.step1.purchase.json, TD-TC-029080.step2.timeout-reversal.json<br>TC-029081 → TD-TC-029081.step1.purchase.json, TD-TC-029081.step2.timeout-reversal.json<br>TC-029086 → TD-TC-029086.step1.purchase.json, TD-TC-029086.step2.timeout-reversal.json<br>TC-029087 → TD-TC-029087.step1.purchase.json, TD-TC-029087.step2.timeout-reversal.json, TD-TC-029087.step3.timeout-reversal.json<br>TC-029088 → TD-TC-029088.step1.purchase.json, TD-TC-029088.step2.timeout-reversal.json<br>TC-029089 → TD-TC-029089.step1.purchase.json, TD-TC-029089.step2.timeout-reversal.json<br>TC-029090 → TD-TC-029090.step1.purchase.json, TD-TC-029090.step2.timeout-reversal.json<br>TC-029091 → TD-TC-029091.step1.purchase.json, TD-TC-029091.step2.timeout-reversal.json, TD-TC-029091.step3.timeout-reversal.json, TD-TC-029091.step4.timeout-reversal.json<br>TC-029114 → TD-TC-029114.step1.purchase.json, TD-TC-029114.step2.timeout-reversal.json<br>TC-029115 → TD-TC-029115.step1.purchase.json, TD-TC-029115.step2.timeout-reversal.json<br>TC-029121 → TD-TC-029121.step1.purchase.json, TD-TC-029121.step2.timeout-reversal.json<br>TC-029122 → TD-TC-029122.step1.purchase.json, TD-TC-029122.step2.timeout-reversal.json, TD-TC-029122.step3.timeout-reversal.json<br>TC-029123 → TD-TC-029123.step1.purchase.json, TD-TC-029123.step2.timeout-reversal.json<br>TC-029124 → TD-TC-029124.step1.purchase.json, TD-TC-029124.step2.timeout-reversal.json<br>TC-029125 → TD-TC-029125.step1.purchase.json, TD-TC-029125.step2.timeout-reversal.json<br>TC-029126 → TD-TC-029126.step1.purchase.json, TD-TC-029126.step2.timeout-reversal.json, TD-TC-029126.step3.timeout-reversal.json, TD-TC-029126.step4.timeout-reversal.json<br>TC-029146 → TD-TC-029146.step1.purchase.json, TD-TC-029146.step2.timeout-reversal.json<br>TC-029147 → TD-TC-029147.step1.purchase.json, TD-TC-029147.step2.timeout-reversal.json<br>TC-029152 → TD-TC-029152.step1.purchase.json, TD-TC-029152.step2.timeout-reversal.json<br>TC-029153 → TD-TC-029153.step1.purchase.json, TD-TC-029153.step2.timeout-reversal.json, TD-TC-029153.step3.timeout-reversal.json<br>TC-029154 → TD-TC-029154.step1.purchase.json, TD-TC-029154.step2.timeout-reversal.json<br>TC-029155 → TD-TC-029155.step1.purchase.json, TD-TC-029155.step2.timeout-reversal.json<br>TC-029156 → TD-TC-029156.step1.purchase.json, TD-TC-029156.step2.timeout-reversal.json<br>TC-029157 → TD-TC-029157.step1.purchase.json, TD-TC-029157.step2.timeout-reversal.json, TD-TC-029157.step3.timeout-reversal.json, TD-TC-029157.step4.timeout-reversal.json<br>TC-029185 → TD-TC-029185.step1.purchase.json, TD-TC-029185.step2.timeout-reversal.json<br>TC-029186 → TD-TC-029186.step1.purchase.json, TD-TC-029186.step2.timeout-reversal.json<br>TC-029191 → TD-TC-029191.step1.purchase.json, TD-TC-029191.step2.timeout-reversal.json<br>TC-029192 → TD-TC-029192.step1.purchase.json, TD-TC-029192.step2.timeout-reversal.json, TD-TC-029192.step3.timeout-reversal.json<br>TC-029193 → TD-TC-029193.step1.purchase.json, TD-TC-029193.step2.timeout-reversal.json<br>TC-029194 → TD-TC-029194.step1.purchase.json, TD-TC-029194.step2.timeout-reversal.json<br>TC-029195 → TD-TC-029195.step1.purchase.json, TD-TC-029195.step2.timeout-reversal.json<br>TC-029196 → TD-TC-029196.step1.purchase.json, TD-TC-029196.step2.timeout-reversal.json, TD-TC-029196.step3.timeout-reversal.json, TD-TC-029196.step4.timeout-reversal.json<br>TC-029215 → TD-TC-029215.step1.purchase.json, TD-TC-029215.step2.timeout-reversal.json<br>TC-029216 → TD-TC-029216.step1.purchase.json, TD-TC-029216.step2.timeout-reversal.json<br>TC-029221 → TD-TC-029221.step1.purchase.json, TD-TC-029221.step2.timeout-reversal.json<br>TC-029222 → TD-TC-029222.step1.purchase.json, TD-TC-029222.step2.timeout-reversal.json, TD-TC-029222.step3.timeout-reversal.json<br>TC-029223 → TD-TC-029223.step1.purchase.json, TD-TC-029223.step2.timeout-reversal.json<br>TC-029224 → TD-TC-029224.step1.purchase.json, TD-TC-029224.step2.timeout-reversal.json<br>TC-029225 → TD-TC-029225.step1.purchase.json, TD-TC-029225.step2.timeout-reversal.json<br>TC-029226 → TD-TC-029226.step1.purchase.json, TD-TC-029226.step2.timeout-reversal.json, TD-TC-029226.step3.timeout-reversal.json, TD-TC-029226.step4.timeout-reversal.json<br>TC-029245 → TD-TC-029245.step1.purchase.json, TD-TC-029245.step2.timeout-reversal.json<br>TC-029246 → TD-TC-029246.step1.purchase.json, TD-TC-029246.step2.timeout-reversal.json<br>TC-029251 → TD-TC-029251.step1.purchase.json, TD-TC-029251.step2.timeout-reversal.json<br>TC-029252 → TD-TC-029252.step1.purchase.json, TD-TC-029252.step2.timeout-reversal.json, TD-TC-029252.step3.timeout-reversal.json<br>TC-029253 → TD-TC-029253.step1.purchase.json, TD-TC-029253.step2.timeout-reversal.json<br>TC-029254 → TD-TC-029254.step1.purchase.json, TD-TC-029254.step2.timeout-reversal.json<br>TC-029255 → TD-TC-029255.step1.purchase.json, TD-TC-029255.step2.timeout-reversal.json<br>TC-029256 → TD-TC-029256.step1.purchase.json, TD-TC-029256.step2.timeout-reversal.json, TD-TC-029256.step3.timeout-reversal.json, TD-TC-029256.step4.timeout-reversal.json<br>TC-029275 → TD-TC-029275.step1.purchase.json, TD-TC-029275.step2.timeout-reversal.json<br>TC-029276 → TD-TC-029276.step1.purchase.json, TD-TC-029276.step2.timeout-reversal.json<br>TC-029279 → TD-TC-029279.step1.purchase.json, TD-TC-029279.step2.timeout-reversal.json<br>TC-029280 → TD-TC-029280.step1.purchase.json, TD-TC-029280.step2.timeout-reversal.json, TD-TC-029280.step3.timeout-reversal.json<br>TC-029281 → TD-TC-029281.step1.purchase.json, TD-TC-029281.step2.timeout-reversal.json<br>TC-029282 → TD-TC-029282.step1.purchase.json, TD-TC-029282.step2.timeout-reversal.json<br>TC-029283 → TD-TC-029283.step1.purchase.json, TD-TC-029283.step2.timeout-reversal.json<br>TC-029284 → TD-TC-029284.step1.purchase.json, TD-TC-029284.step2.timeout-reversal.json, TD-TC-029284.step3.timeout-reversal.json, TD-TC-029284.step4.timeout-reversal.json<br>TC-029304 → TD-TC-029304.step1.purchase.json, TD-TC-029304.step2.timeout-reversal.json<br>TC-029305 → TD-TC-029305.step1.purchase.json, TD-TC-029305.step2.timeout-reversal.json<br>TC-029310 → TD-TC-029310.step1.purchase.json, TD-TC-029310.step2.timeout-reversal.json<br>TC-029311 → TD-TC-029311.step1.purchase.json, TD-TC-029311.step2.timeout-reversal.json, TD-TC-029311.step3.timeout-reversal.json<br>TC-029312 → TD-TC-029312.step1.purchase.json, TD-TC-029312.step2.timeout-reversal.json<br>TC-029313 → TD-TC-029313.step1.purchase.json, TD-TC-029313.step2.timeout-reversal.json<br>TC-029314 → TD-TC-029314.step1.purchase.json, TD-TC-029314.step2.timeout-reversal.json<br>TC-029315 → TD-TC-029315.step1.purchase.json, TD-TC-029315.step2.timeout-reversal.json, TD-TC-029315.step3.timeout-reversal.json, TD-TC-029315.step4.timeout-reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '1231' (December 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3112'; the file repeats '1231', which read as YYMM is month '31' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** follow-on expiry YYMM (3112)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/maestro_direct_pinless_debit/Maestro_Direct_PINless_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029080** (BR41_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-029080.step1.purchase.json`, `TD-TC-029080.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-029080.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5560842539253423`**<br>• **Card Discretionary Block Data** = **`1231`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`290801`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-029080.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5560842539253423`**<br>• **Card Discretionary Block Data** = **`1231`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '1231' (December 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3112'; the file repeats '1231', which read as YYMM is month '31' - not a valid month. ❌<br>• **Actual** = `1231` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `3112` - the expiry as YYMM (the original's MMYY `1231` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** follow-on expiry YYMM (3112)<br><br>**Check by hand:** step 2, [TD-TC-029080.step2.timeout-reversal.json line 15](<../../../../30_11_11_full_run/maestro_direct_pinless_debit/test_data/TD-TC-029080.step2.timeout-reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**20 TCs** (Main)<br>TC-029099 → TD-TC-029099.json<br>TC-029132 → TD-TC-029132.json<br>TC-029162 → TD-TC-029162.json<br>TC-029167 → TD-TC-029167.json<br>TC-029169 → TD-TC-029169.json<br>TC-029171 → TD-TC-029171.json<br>TC-029201 → TD-TC-029201.json<br>TC-029231 → TD-TC-029231.json<br>TC-029261 → TD-TC-029261.json<br>TC-029289 → TD-TC-029289.json<br>TC-029320 → TD-TC-029320.json<br>TC-029325 → TD-TC-029325.json<br>TC-029329 → TD-TC-029329.json<br>TC-029332 → TD-TC-029332.json<br>TC-029335 → TD-TC-029335.json<br>TC-029338 → TD-TC-029338.json<br>TC-029341 → TD-TC-029341.json<br>TC-029344 → TD-TC-029344.json<br>TC-029347 → TD-TC-029347.json<br>TC-029387 → TD-TC-029387.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>'0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** card type of the PINless debit card (not a fleet card type)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/maestro_direct_pinless_debit/Maestro_Direct_PINless_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029099** (BR41_TS1_TC35)<br>**Name:** *"BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** Response / oracle check: Purchase/Capture → declined (issuer decline)<br>**File:** `TD-TC-029099.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ❌<br>• **Account Number** = **`5158016397111571`**<br>• **Card Discretionary Block Data** = **`320720106842641`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`290991`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** '0001' has Card Type '001', not 020 (Credit). ❌<br>• **Actual** = `0001` ❌<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** card type of the PINless debit card (not a fleet card type)<br><br>**Check by hand:** step 1, [TD-TC-029099.json line 10](<../../../../30_11_11_full_run/maestro_direct_pinless_debit/test_data/TD-TC-029099.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**182 TCs** (Main)<br>TC-029067 → TD-TC-029067.json<br>TC-029068 → TD-TC-029068.json<br>TC-029069 → TD-TC-029069.json<br>TC-029070 → TD-TC-029070.json<br>TC-029071 → TD-TC-029071.json<br>TC-029072 → TD-TC-029072.json<br>TC-029073 → TD-TC-029073.json<br>TC-029074 → TD-TC-029074.json<br>TC-029075 → TD-TC-029075.json<br>TC-029076 → TD-TC-029076.json<br>TC-029077 → TD-TC-029077.json<br>TC-029078 → TD-TC-029078.json<br>TC-029079 → TD-TC-029079.json<br>TC-029082 → TD-TC-029082.json<br>TC-029083 → TD-TC-029083.json<br>TC-029084 → TD-TC-029084.json<br>TC-029085 → TD-TC-029085.json<br>TC-029093 → TD-TC-029093.json<br>TC-029094 → TD-TC-029094.json<br>TC-029095 → TD-TC-029095.json<br>TC-029096 → TD-TC-029096.json<br>TC-029097 → TD-TC-029097.json<br>TC-029098 → TD-TC-029098.json<br>TC-029100 → TD-TC-029100.json<br>TC-029101 → TD-TC-029101.json<br>TC-029102 → TD-TC-029102.json<br>TC-029103 → TD-TC-029103.json<br>TC-029104 → TD-TC-029104.json<br>TC-029105 → TD-TC-029105.json<br>TC-029106 → TD-TC-029106.json<br>TC-029107 → TD-TC-029107.json<br>TC-029108 → TD-TC-029108.json<br>TC-029109 → TD-TC-029109.json<br>TC-029110 → TD-TC-029110.json<br>TC-029111 → TD-TC-029111.json<br>TC-029112 → TD-TC-029112.json<br>TC-029113 → TD-TC-029113.json<br>TC-029116 → TD-TC-029116.json<br>TC-029117 → TD-TC-029117.json<br>TC-029118 → TD-TC-029118.json<br>TC-029119 → TD-TC-029119.json<br>TC-029120 → TD-TC-029120.json<br>TC-029128 → TD-TC-029128.json<br>TC-029129 → TD-TC-029129.json<br>TC-029130 → TD-TC-029130.json<br>TC-029131 → TD-TC-029131.json<br>TC-029133 → TD-TC-029133.json<br>TC-029134 → TD-TC-029134.json<br>TC-029136 → TD-TC-029136.json<br>TC-029137 → TD-TC-029137.json<br>TC-029138 → TD-TC-029138.json<br>TC-029139 → TD-TC-029139.json<br>TC-029141 → TD-TC-029141.json<br>TC-029142 → TD-TC-029142.json<br>TC-029143 → TD-TC-029143.json<br>TC-029144 → TD-TC-029144.json<br>TC-029148 → TD-TC-029148.json<br>TC-029149 → TD-TC-029149.json<br>TC-029151 → TD-TC-029151.json<br>TC-029159 → TD-TC-029159.json<br>TC-029160 → TD-TC-029160.json<br>TC-029161 → TD-TC-029161.json<br>TC-029164 → TD-TC-029164.json<br>TC-029165 → TD-TC-029165.json<br>TC-029166 → TD-TC-029166.json<br>TC-029168 → TD-TC-029168.json<br>TC-029170 → TD-TC-029170.json<br>TC-029172 → TD-TC-029172.json<br>TC-029173 → TD-TC-029173.json<br>TC-029175 → TD-TC-029175.json<br>TC-029176 → TD-TC-029176.json<br>TC-029177 → TD-TC-029177.json<br>TC-029178 → TD-TC-029178.json<br>TC-029180 → TD-TC-029180.json<br>TC-029181 → TD-TC-029181.json<br>TC-029182 → TD-TC-029182.json<br>TC-029183 → TD-TC-029183.json<br>TC-029187 → TD-TC-029187.json<br>TC-029188 → TD-TC-029188.json<br>TC-029190 → TD-TC-029190.json<br>TC-029198 → TD-TC-029198.json<br>TC-029199 → TD-TC-029199.json<br>TC-029200 → TD-TC-029200.json<br>TC-029203 → TD-TC-029203.json<br>TC-029205 → TD-TC-029205.json<br>TC-029206 → TD-TC-029206.json<br>TC-029207 → TD-TC-029207.json<br>TC-029208 → TD-TC-029208.json<br>TC-029210 → TD-TC-029210.json<br>TC-029211 → TD-TC-029211.json<br>TC-029212 → TD-TC-029212.json<br>TC-029213 → TD-TC-029213.json<br>TC-029217 → TD-TC-029217.json<br>TC-029218 → TD-TC-029218.json<br>TC-029220 → TD-TC-029220.json<br>TC-029228 → TD-TC-029228.json<br>TC-029229 → TD-TC-029229.json<br>TC-029230 → TD-TC-029230.json<br>TC-029233 → TD-TC-029233.json<br>TC-029235 → TD-TC-029235.json<br>TC-029236 → TD-TC-029236.json<br>TC-029237 → TD-TC-029237.json<br>TC-029238 → TD-TC-029238.json<br>TC-029240 → TD-TC-029240.json<br>TC-029241 → TD-TC-029241.json<br>TC-029242 → TD-TC-029242.json<br>TC-029243 → TD-TC-029243.json<br>TC-029247 → TD-TC-029247.json<br>TC-029248 → TD-TC-029248.json<br>TC-029250 → TD-TC-029250.json<br>TC-029258 → TD-TC-029258.json<br>TC-029259 → TD-TC-029259.json<br>TC-029260 → TD-TC-029260.json<br>TC-029263 → TD-TC-029263.json<br>TC-029265 → TD-TC-029265.json<br>TC-029266 → TD-TC-029266.json<br>TC-029267 → TD-TC-029267.json<br>TC-029268 → TD-TC-029268.json<br>TC-029270 → TD-TC-029270.json<br>TC-029271 → TD-TC-029271.json<br>TC-029272 → TD-TC-029272.json<br>TC-029273 → TD-TC-029273.json<br>TC-029277 → TD-TC-029277.json<br>TC-029278 → TD-TC-029278.json<br>TC-029286 → TD-TC-029286.json<br>TC-029287 → TD-TC-029287.json<br>TC-029291 → TD-TC-029291.json<br>TC-029292 → TD-TC-029292.json<br>TC-029294 → TD-TC-029294.json<br>TC-029295 → TD-TC-029295.json<br>TC-029296 → TD-TC-029296.json<br>TC-029297 → TD-TC-029297.json<br>TC-029299 → TD-TC-029299.json<br>TC-029300 → TD-TC-029300.json<br>TC-029301 → TD-TC-029301.json<br>TC-029302 → TD-TC-029302.json<br>TC-029306 → TD-TC-029306.json<br>TC-029307 → TD-TC-029307.json<br>TC-029309 → TD-TC-029309.json<br>TC-029317 → TD-TC-029317.json<br>TC-029318 → TD-TC-029318.json<br>TC-029319 → TD-TC-029319.json<br>TC-029322 → TD-TC-029322.json<br>TC-029324 → TD-TC-029324.json<br>TC-029326 → TD-TC-029326.json<br>TC-029328 → TD-TC-029328.json<br>TC-029330 → TD-TC-029330.json<br>TC-029333 → TD-TC-029333.json<br>TC-029336 → TD-TC-029336.json<br>TC-029339 → TD-TC-029339.json<br>TC-029342 → TD-TC-029342.json<br>TC-029345 → TD-TC-029345.json<br>TC-029348 → TD-TC-029348.json<br>TC-029349 → TD-TC-029349.json<br>TC-029350 → TD-TC-029350.json<br>TC-029351 → TD-TC-029351.json<br>TC-029352 → TD-TC-029352.json<br>TC-029353 → TD-TC-029353.json<br>TC-029354 → TD-TC-029354.json<br>TC-029355 → TD-TC-029355.json<br>TC-029356 → TD-TC-029356.json<br>TC-029357 → TD-TC-029357.json<br>TC-029358 → TD-TC-029358.json<br>TC-029359 → TD-TC-029359.json<br>TC-029360 → TD-TC-029360.json<br>TC-029361 → TD-TC-029361.json<br>TC-029362 → TD-TC-029362.json<br>TC-029363 → TD-TC-029363.json<br>TC-029364 → TD-TC-029364.json<br>TC-029365 → TD-TC-029365.json<br>TC-029366 → TD-TC-029366.json<br>TC-029367 → TD-TC-029367.json<br>TC-029368 → TD-TC-029368.json<br>TC-029369 → TD-TC-029369.json<br>TC-029370 → TD-TC-029370.json<br>TC-029371 → TD-TC-029371.json<br>TC-029372 → TD-TC-029372.json<br>TC-029373 → TD-TC-029373.json<br>TC-029374 → TD-TC-029374.json<br>TC-029375 → TD-TC-029375.json<br>TC-029376 → TD-TC-029376.json<br>TC-029377 → TD-TC-029377.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>'0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** card type of the PINless debit card (not a fleet card type)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/maestro_direct_pinless_debit/Maestro_Direct_PINless_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029067** (BR41_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-029067.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ❌<br>• **Account Number** = **`5560871424938491`**<br>• **Card Discretionary Block Data** = **`30082014565831551712`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`290671`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** '0001' has Card Type '001', not 020 (Credit). ❌<br>• **Actual** = `0001` ❌<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** card type of the PINless debit card (not a fleet card type)<br><br>**Check by hand:** step 1, [TD-TC-029067.json line 10](<../../../../30_11_11_full_run/maestro_direct_pinless_debit/test_data/TD-TC-029067.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**6 TCs** (Main)<br>TC-029275 → TD-TC-029275.step1.purchase.json, TD-TC-029275.step2.timeout-reversal.json<br>TC-029276 → TD-TC-029276.step1.purchase.json, TD-TC-029276.step2.timeout-reversal.json<br>TC-029280 → TD-TC-029280.step1.purchase.json, TD-TC-029280.step2.timeout-reversal.json, TD-TC-029280.step3.timeout-reversal.json<br>TC-029281 → TD-TC-029281.step1.purchase.json, TD-TC-029281.step2.timeout-reversal.json<br>TC-029289 → TD-TC-029289.json<br>TC-029344 → TD-TC-029344.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/maestro_direct_pinless_debit/Maestro_Direct_PINless_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029275** (BR41_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-029275.step1.purchase.json`, `TD-TC-029275.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-029275.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5532478867180022`**<br>• **Card Discretionary Block Data** = **`0631`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`292751`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-029275.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5532478867180022`**<br>• **Card Discretionary Block Data** = **`0631`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-029275.step1.purchase.json line 27](<../../../../30_11_11_full_run/maestro_direct_pinless_debit/test_data/TD-TC-029275.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**54 TCs** (Main)<br>TC-029081 → TD-TC-029081.step1.purchase.json, TD-TC-029081.step2.timeout-reversal.json<br>TC-029086 → TD-TC-029086.step1.purchase.json, TD-TC-029086.step2.timeout-reversal.json<br>TC-029087 → TD-TC-029087.step1.purchase.json, TD-TC-029087.step2.timeout-reversal.json, TD-TC-029087.step3.timeout-reversal.json<br>TC-029088 → TD-TC-029088.step1.purchase.json, TD-TC-029088.step2.timeout-reversal.json<br>TC-029089 → TD-TC-029089.step1.purchase.json, TD-TC-029089.step2.timeout-reversal.json<br>TC-029090 → TD-TC-029090.step1.purchase.json, TD-TC-029090.step2.timeout-reversal.json<br>TC-029091 → TD-TC-029091.step1.purchase.json, TD-TC-029091.step2.timeout-reversal.json, TD-TC-029091.step3.timeout-reversal.json, TD-TC-029091.step4.timeout-reversal.json<br>TC-029092 → TD-TC-029092.step1.purchase.json, TD-TC-029092.step2.totals.json<br>TC-029114 → TD-TC-029114.step1.purchase.json, TD-TC-029114.step2.timeout-reversal.json<br>TC-029115 → TD-TC-029115.step1.purchase.json, TD-TC-029115.step2.timeout-reversal.json<br>TC-029121 → TD-TC-029121.step1.purchase.json, TD-TC-029121.step2.timeout-reversal.json<br>TC-029122 → TD-TC-029122.step1.purchase.json, TD-TC-029122.step2.timeout-reversal.json, TD-TC-029122.step3.timeout-reversal.json<br>TC-029123 → TD-TC-029123.step1.purchase.json, TD-TC-029123.step2.timeout-reversal.json<br>TC-029124 → TD-TC-029124.step1.purchase.json, TD-TC-029124.step2.timeout-reversal.json<br>TC-029125 → TD-TC-029125.step1.purchase.json, TD-TC-029125.step2.timeout-reversal.json<br>TC-029126 → TD-TC-029126.step1.purchase.json, TD-TC-029126.step2.timeout-reversal.json, TD-TC-029126.step3.timeout-reversal.json, TD-TC-029126.step4.timeout-reversal.json<br>TC-029127 → TD-TC-029127.step1.purchase.json, TD-TC-029127.step2.totals.json<br>TC-029146 → TD-TC-029146.step1.purchase.json, TD-TC-029146.step2.timeout-reversal.json<br>TC-029147 → TD-TC-029147.step1.purchase.json, TD-TC-029147.step2.timeout-reversal.json<br>TC-029152 → TD-TC-029152.step1.purchase.json, TD-TC-029152.step2.timeout-reversal.json<br>TC-029153 → TD-TC-029153.step1.purchase.json, TD-TC-029153.step2.timeout-reversal.json, TD-TC-029153.step3.timeout-reversal.json<br>TC-029154 → TD-TC-029154.step1.purchase.json, TD-TC-029154.step2.timeout-reversal.json<br>TC-029155 → TD-TC-029155.step1.purchase.json, TD-TC-029155.step2.timeout-reversal.json<br>TC-029156 → TD-TC-029156.step1.purchase.json, TD-TC-029156.step2.timeout-reversal.json<br>TC-029157 → TD-TC-029157.step1.purchase.json, TD-TC-029157.step2.timeout-reversal.json, TD-TC-029157.step3.timeout-reversal.json, TD-TC-029157.step4.timeout-reversal.json<br>TC-029158 → TD-TC-029158.step1.purchase.json, TD-TC-029158.step2.totals.json<br>TC-029185 → TD-TC-029185.step1.purchase.json, TD-TC-029185.step2.timeout-reversal.json<br>TC-029186 → TD-TC-029186.step1.purchase.json, TD-TC-029186.step2.timeout-reversal.json<br>TC-029191 → TD-TC-029191.step1.purchase.json, TD-TC-029191.step2.timeout-reversal.json<br>TC-029192 → TD-TC-029192.step1.purchase.json, TD-TC-029192.step2.timeout-reversal.json, TD-TC-029192.step3.timeout-reversal.json<br>TC-029193 → TD-TC-029193.step1.purchase.json, TD-TC-029193.step2.timeout-reversal.json<br>TC-029194 → TD-TC-029194.step1.purchase.json, TD-TC-029194.step2.timeout-reversal.json<br>TC-029195 → TD-TC-029195.step1.purchase.json, TD-TC-029195.step2.timeout-reversal.json<br>TC-029196 → TD-TC-029196.step1.purchase.json, TD-TC-029196.step2.timeout-reversal.json, TD-TC-029196.step3.timeout-reversal.json, TD-TC-029196.step4.timeout-reversal.json<br>TC-029197 → TD-TC-029197.step1.purchase.json, TD-TC-029197.step2.totals.json<br>TC-029304 → TD-TC-029304.step1.purchase.json, TD-TC-029304.step2.timeout-reversal.json<br>TC-029305 → TD-TC-029305.step1.purchase.json, TD-TC-029305.step2.timeout-reversal.json<br>TC-029310 → TD-TC-029310.step1.purchase.json, TD-TC-029310.step2.timeout-reversal.json<br>TC-029311 → TD-TC-029311.step1.purchase.json, TD-TC-029311.step2.timeout-reversal.json, TD-TC-029311.step3.timeout-reversal.json<br>TC-029312 → TD-TC-029312.step1.purchase.json, TD-TC-029312.step2.timeout-reversal.json<br>TC-029313 → TD-TC-029313.step1.purchase.json, TD-TC-029313.step2.timeout-reversal.json<br>TC-029314 → TD-TC-029314.step1.purchase.json, TD-TC-029314.step2.timeout-reversal.json<br>TC-029315 → TD-TC-029315.step1.purchase.json, TD-TC-029315.step2.timeout-reversal.json, TD-TC-029315.step3.timeout-reversal.json, TD-TC-029315.step4.timeout-reversal.json<br>TC-029316 → TD-TC-029316.step1.purchase.json, TD-TC-029316.step2.totals.json<br>TC-029323 → TD-TC-029323.step1.return.json, TD-TC-029323.step2.totals.json<br>TC-029327 → TD-TC-029327.step1.return.json, TD-TC-029327.step2.totals.json<br>TC-029331 → TD-TC-029331.step1.return.json, TD-TC-029331.step2.totals.json<br>TC-029334 → TD-TC-029334.step1.return.json, TD-TC-029334.step2.totals.json<br>TC-029346 → TD-TC-029346.step1.return.json, TD-TC-029346.step2.totals.json<br>TC-029378 → TD-TC-029378.json<br>TC-029379 → TD-TC-029379.json<br>TC-029380 → TD-TC-029380.json<br>TC-029383 → TD-TC-029383.json<br>TC-029384 → TD-TC-029384.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card read from the chip or stripe, but the card data is only an MMYY expiry)<br>`D-13`

</td>
<td align="left" valign="top">

**Card read from the chip or stripe, but the card data is only an MMYY expiry.**<br><br>**What the checker reports:** '0332' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-029080.<br><br>**Fix:** A value that meets: AN, variable length 51.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=79>)<br>
**ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=80>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/maestro_direct_pinless_debit/Maestro_Direct_PINless_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029081** (BR41_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-029081.step1.purchase.json`, `TD-TC-029081.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-029081.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5561340506750884`**<br>• **Card Discretionary Block Data** = **`0332`** ⚠️<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`290811`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-029081.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5561340506750884`**<br>• **Card Discretionary Block Data** = **`0332`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`290811`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0332' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. ⚠️<br>• **Actual** = `0332` ⚠️<br>• **Expected** = `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.<br><br>**Corrected version.** A value that meets: AN, variable length 51.<br><br>**Check by hand:** step 1, [TD-TC-029081.step1.purchase.json line 15](<../../../../30_11_11_full_run/maestro_direct_pinless_debit/test_data/TD-TC-029081.step1.purchase.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**21 TCs** (Main)<br>TC-029263 → TD-TC-029263.json<br>TC-029265 → TD-TC-029265.json<br>TC-029266 → TD-TC-029266.json<br>TC-029267 → TD-TC-029267.json<br>TC-029268 → TD-TC-029268.json<br>TC-029270 → TD-TC-029270.json<br>TC-029271 → TD-TC-029271.json<br>TC-029272 → TD-TC-029272.json<br>TC-029273 → TD-TC-029273.json<br>TC-029277 → TD-TC-029277.json<br>TC-029278 → TD-TC-029278.json<br>TC-029279 → TD-TC-029279.step1.purchase.json, TD-TC-029279.step2.timeout-reversal.json<br>TC-029282 → TD-TC-029282.step1.purchase.json, TD-TC-029282.step2.timeout-reversal.json<br>TC-029283 → TD-TC-029283.step1.purchase.json, TD-TC-029283.step2.timeout-reversal.json<br>TC-029284 → TD-TC-029284.step1.purchase.json, TD-TC-029284.step2.timeout-reversal.json, TD-TC-029284.step3.timeout-reversal.json, TD-TC-029284.step4.timeout-reversal.json<br>TC-029285 → TD-TC-029285.step1.purchase.json, TD-TC-029285.step2.totals.json<br>TC-029286 → TD-TC-029286.json<br>TC-029287 → TD-TC-029287.json<br>TC-029291 → TD-TC-029291.json<br>TC-029342 → TD-TC-029342.json<br>TC-029343 → TD-TC-029343.step1.return.json, TD-TC-029343.step2.totals.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/maestro_direct_pinless_debit/Maestro_Direct_PINless_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029263** (BR41_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-029263.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5567161367022856`**<br>• **Card Discretionary Block Data** = **`0228`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`292631`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-029263.json line 58](<../../../../30_11_11_full_run/maestro_direct_pinless_debit/test_data/TD-TC-029263.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-029168 → TD-TC-029168.json<br>TC-029170 → TD-TC-029170.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/maestro_direct_pinless_debit/Maestro_Direct_PINless_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029168** (BR41_TS3_TC30)<br>**Name:** *"BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-029168.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5562239886872665`**<br>• **Card Discretionary Block Data** = **`2803`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`291681`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a reversal. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-029168.json line 23](<../../../../30_11_11_full_run/maestro_direct_pinless_debit/test_data/TD-TC-029168.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**67 TCs** (Main)<br>TC-029086 → TD-TC-029086.step1.purchase.json, TD-TC-029086.step2.timeout-reversal.json<br>TC-029087 → TD-TC-029087.step1.purchase.json, TD-TC-029087.step2.timeout-reversal.json, TD-TC-029087.step3.timeout-reversal.json<br>TC-029089 → TD-TC-029089.step1.purchase.json, TD-TC-029089.step2.timeout-reversal.json<br>TC-029090 → TD-TC-029090.step1.purchase.json, TD-TC-029090.step2.timeout-reversal.json<br>TC-029091 → TD-TC-029091.step1.purchase.json, TD-TC-029091.step2.timeout-reversal.json, TD-TC-029091.step3.timeout-reversal.json, TD-TC-029091.step4.timeout-reversal.json<br>TC-029121 → TD-TC-029121.step1.purchase.json, TD-TC-029121.step2.timeout-reversal.json<br>TC-029122 → TD-TC-029122.step1.purchase.json, TD-TC-029122.step2.timeout-reversal.json, TD-TC-029122.step3.timeout-reversal.json<br>TC-029124 → TD-TC-029124.step1.purchase.json, TD-TC-029124.step2.timeout-reversal.json<br>TC-029125 → TD-TC-029125.step1.purchase.json, TD-TC-029125.step2.timeout-reversal.json<br>TC-029126 → TD-TC-029126.step1.purchase.json, TD-TC-029126.step2.timeout-reversal.json, TD-TC-029126.step3.timeout-reversal.json, TD-TC-029126.step4.timeout-reversal.json<br>TC-029152 → TD-TC-029152.step1.purchase.json, TD-TC-029152.step2.timeout-reversal.json<br>TC-029153 → TD-TC-029153.step1.purchase.json, TD-TC-029153.step2.timeout-reversal.json, TD-TC-029153.step3.timeout-reversal.json<br>TC-029155 → TD-TC-029155.step1.purchase.json, TD-TC-029155.step2.timeout-reversal.json<br>TC-029156 → TD-TC-029156.step1.purchase.json, TD-TC-029156.step2.timeout-reversal.json<br>TC-029157 → TD-TC-029157.step1.purchase.json, TD-TC-029157.step2.timeout-reversal.json, TD-TC-029157.step3.timeout-reversal.json, TD-TC-029157.step4.timeout-reversal.json<br>TC-029170 → TD-TC-029170.json<br>TC-029172 → TD-TC-029172.json<br>TC-029191 → TD-TC-029191.step1.purchase.json, TD-TC-029191.step2.timeout-reversal.json<br>TC-029192 → TD-TC-029192.step1.purchase.json, TD-TC-029192.step2.timeout-reversal.json, TD-TC-029192.step3.timeout-reversal.json<br>TC-029194 → TD-TC-029194.step1.purchase.json, TD-TC-029194.step2.timeout-reversal.json<br>TC-029195 → TD-TC-029195.step1.purchase.json, TD-TC-029195.step2.timeout-reversal.json<br>TC-029196 → TD-TC-029196.step1.purchase.json, TD-TC-029196.step2.timeout-reversal.json, TD-TC-029196.step3.timeout-reversal.json, TD-TC-029196.step4.timeout-reversal.json<br>TC-029221 → TD-TC-029221.step1.purchase.json, TD-TC-029221.step2.timeout-reversal.json<br>TC-029222 → TD-TC-029222.step1.purchase.json, TD-TC-029222.step2.timeout-reversal.json, TD-TC-029222.step3.timeout-reversal.json<br>TC-029224 → TD-TC-029224.step1.purchase.json, TD-TC-029224.step2.timeout-reversal.json<br>TC-029225 → TD-TC-029225.step1.purchase.json, TD-TC-029225.step2.timeout-reversal.json<br>TC-029226 → TD-TC-029226.step1.purchase.json, TD-TC-029226.step2.timeout-reversal.json, TD-TC-029226.step3.timeout-reversal.json, TD-TC-029226.step4.timeout-reversal.json<br>TC-029251 → TD-TC-029251.step1.purchase.json, TD-TC-029251.step2.timeout-reversal.json<br>TC-029252 → TD-TC-029252.step1.purchase.json, TD-TC-029252.step2.timeout-reversal.json, TD-TC-029252.step3.timeout-reversal.json<br>TC-029254 → TD-TC-029254.step1.purchase.json, TD-TC-029254.step2.timeout-reversal.json<br>TC-029255 → TD-TC-029255.step1.purchase.json, TD-TC-029255.step2.timeout-reversal.json<br>TC-029256 → TD-TC-029256.step1.purchase.json, TD-TC-029256.step2.timeout-reversal.json, TD-TC-029256.step3.timeout-reversal.json, TD-TC-029256.step4.timeout-reversal.json<br>TC-029279 → TD-TC-029279.step1.purchase.json, TD-TC-029279.step2.timeout-reversal.json<br>TC-029280 → TD-TC-029280.step1.purchase.json, TD-TC-029280.step2.timeout-reversal.json, TD-TC-029280.step3.timeout-reversal.json<br>TC-029282 → TD-TC-029282.step1.purchase.json, TD-TC-029282.step2.timeout-reversal.json<br>TC-029283 → TD-TC-029283.step1.purchase.json, TD-TC-029283.step2.timeout-reversal.json<br>TC-029284 → TD-TC-029284.step1.purchase.json, TD-TC-029284.step2.timeout-reversal.json, TD-TC-029284.step3.timeout-reversal.json, TD-TC-029284.step4.timeout-reversal.json<br>TC-029310 → TD-TC-029310.step1.purchase.json, TD-TC-029310.step2.timeout-reversal.json<br>TC-029311 → TD-TC-029311.step1.purchase.json, TD-TC-029311.step2.timeout-reversal.json, TD-TC-029311.step3.timeout-reversal.json<br>TC-029313 → TD-TC-029313.step1.purchase.json, TD-TC-029313.step2.timeout-reversal.json<br>TC-029314 → TD-TC-029314.step1.purchase.json, TD-TC-029314.step2.timeout-reversal.json<br>TC-029315 → TD-TC-029315.step1.purchase.json, TD-TC-029315.step2.timeout-reversal.json, TD-TC-029315.step3.timeout-reversal.json, TD-TC-029315.step4.timeout-reversal.json<br>TC-029322 → TD-TC-029322.json<br>TC-029323 → TD-TC-029323.step1.return.json, TD-TC-029323.step2.totals.json<br>TC-029324 → TD-TC-029324.json<br>TC-029326 → TD-TC-029326.json<br>TC-029327 → TD-TC-029327.step1.return.json, TD-TC-029327.step2.totals.json<br>TC-029328 → TD-TC-029328.json<br>TC-029330 → TD-TC-029330.json<br>TC-029331 → TD-TC-029331.step1.return.json, TD-TC-029331.step2.totals.json<br>TC-029333 → TD-TC-029333.json<br>TC-029334 → TD-TC-029334.step1.return.json, TD-TC-029334.step2.totals.json<br>TC-029336 → TD-TC-029336.json<br>TC-029337 → TD-TC-029337.step1.return.json, TD-TC-029337.step2.totals.json<br>TC-029339 → TD-TC-029339.json<br>TC-029340 → TD-TC-029340.step1.return.json, TD-TC-029340.step2.totals.json<br>TC-029342 → TD-TC-029342.json<br>TC-029343 → TD-TC-029343.step1.return.json, TD-TC-029343.step2.totals.json<br>TC-029345 → TD-TC-029345.json<br>TC-029346 → TD-TC-029346.step1.return.json, TD-TC-029346.step2.totals.json<br>TC-029364 → TD-TC-029364.json<br>TC-029365 → TD-TC-029365.json<br>TC-029366 → TD-TC-029366.json<br>TC-029367 → TD-TC-029367.json<br>TC-029368 → TD-TC-029368.json<br>TC-029369 → TD-TC-029369.json<br>TC-029370 → TD-TC-029370.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-029168.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/maestro_direct_pinless_debit/Maestro_Direct_PINless_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029086** (BR41_TS1_TC22)<br>**Name:** *"BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]"*<br>**Goal:** Valid flow: Purchase/Capture → Time-out Reversal<br>**File:** `TD-TC-029086.step1.purchase.json`, `TD-TC-029086.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-029086.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5532688875839639`**<br>• **Card Discretionary Block Data** = **`0231`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`290861`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-029086.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5532688875839639`**<br>• **Card Discretionary Block Data** = **`0231`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`290861`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 20](<../../../../30_11_11_full_run/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L20>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**33 TCs** (Main)<br>TC-029068 → TD-TC-029068.json<br>TC-029074 → TD-TC-029074.json<br>TC-029075 → TD-TC-029075.json<br>TC-029079 → TD-TC-029079.json<br>TC-029082 → TD-TC-029082.json<br>TC-029102 → TD-TC-029102.json<br>TC-029108 → TD-TC-029108.json<br>TC-029109 → TD-TC-029109.json<br>TC-029113 → TD-TC-029113.json<br>TC-029116 → TD-TC-029116.json<br>TC-029134 → TD-TC-029134.json<br>TC-029141 → TD-TC-029141.json<br>TC-029148 → TD-TC-029148.json<br>TC-029173 → TD-TC-029173.json<br>TC-029180 → TD-TC-029180.json<br>TC-029187 → TD-TC-029187.json<br>TC-029203 → TD-TC-029203.json<br>TC-029210 → TD-TC-029210.json<br>TC-029217 → TD-TC-029217.json<br>TC-029233 → TD-TC-029233.json<br>TC-029240 → TD-TC-029240.json<br>TC-029247 → TD-TC-029247.json<br>TC-029263 → TD-TC-029263.json<br>TC-029270 → TD-TC-029270.json<br>TC-029277 → TD-TC-029277.json<br>TC-029292 → TD-TC-029292.json<br>TC-029299 → TD-TC-029299.json<br>TC-029306 → TD-TC-029306.json<br>TC-029378 → TD-TC-029378.json<br>TC-029379 → TD-TC-029379.json<br>TC-029380 → TD-TC-029380.json<br>TC-029383 → TD-TC-029383.json<br>TC-029384 → TD-TC-029384.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/maestro_direct_pinless_debit/Maestro_Direct_PINless_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029068** (BR41_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-029068.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560871424938491`**<br>• **Card Discretionary Block Data** = **`30082014565831551712`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`290681`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-029387 → TD-TC-029387.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/maestro_direct_pinless_debit/Maestro_Direct_PINless_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029387** (BR41_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-029387.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560983511699868`**<br>• **Card Discretionary Block Data** = **`27042015636323646012`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`293871`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 288](<../../../../30_11_11_full_run/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L288>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**Main**<br>`TC-029067`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 102 non-fuel product / Seg 111 Table 078 sub-table 14.**<br><br>Worklist main A1 (30-11): opened TD-TC-029067/068/069 and `code F 400`: a non-fuel product is in DS 102 without Table 078; the rule's scope for a PINless debit (non-fleet) card is not stated<br><br>**Action:** Table 078/14 measurement code for non-fuel products (scope: 'especially MasterCard Enhanced Fleet EMV')<br><br>**Recorded review:** `4b8ea209`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-B-RULE-140<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/maestro_direct_pinless_debit/Maestro_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029067** (BR41_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-029067.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 102 non-fuel product / Seg 111 Table 078 sub-table 14`<br><br>**Step 2: What the test data sends / setup.** `Seg 102 ProductCode 400 (general merchandise), no Table 078` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A1 (30-11): opened TD-TC-029067/068/069 and `code F 400`: a non-fuel product is in DS 102 without Table 078; the rule's scope for a PINless debit (non-fleet) card is not stated ⚠️<br><br>**Step 4: Action.** Table 078/14 measurement code for non-fuel products (scope: 'especially MasterCard Enhanced Fleet EMV')

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-029263`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A8 (30-11): opened TD-TC-029263, TD-TC-029265, TD-TC-029266; Rule governs data returned in a response (K-table); cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `ca38b494`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/maestro_direct_pinless_debit/Maestro_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029263** (BR41_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-029263.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-029263/265/266 send T049 '021C' (sub-table 02 = C) only` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): opened TD-TC-029263, TD-TC-029265, TD-TC-029266; Rule governs data returned in a response (K-table); cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-029263`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A9 (30-11): opened TD-TC-029263, TD-TC-029265, TD-TC-029266; Rule governs data returned in a response (K-table); cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `71ad957a`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/maestro_direct_pinless_debit/Maestro_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029263** (BR41_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-029263.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-029263/265/266 send T049 '021C' (sub-table 02 = C) only` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): opened TD-TC-029263, TD-TC-029265, TD-TC-029266; Rule governs data returned in a response (K-table); cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-029263`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A10 (30-11): opened TD-TC-029263, TD-TC-029265, TD-TC-029266; Rule governs data returned in a response (K-table); cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `f0784165`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/maestro_direct_pinless_debit/Maestro_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029263** (BR41_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-029263.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-029263/265/266 send T049 '021C' (sub-table 02 = C) only` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): opened TD-TC-029263, TD-TC-029265, TD-TC-029266; Rule governs data returned in a response (K-table); cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-029263`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A11 (30-11): opened TD-TC-029263, TD-TC-029265, TD-TC-029266; Rule governs data returned in a response (K-table); cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `2dc7332d`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/maestro_direct_pinless_debit/Maestro_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029263** (BR41_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-029263.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-029263/265/266 send T049 '021C' (sub-table 02 = C) only` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): opened TD-TC-029263, TD-TC-029265, TD-TC-029266; Rule governs data returned in a response (K-table); cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-029263`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A12 (30-11): opened TD-TC-029263, TD-TC-029265, TD-TC-029266; Rule governs data returned in a response (K-table); cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `5eee7dd2`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/maestro_direct_pinless_debit/Maestro_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029263** (BR41_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-029263.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-029263/265/266 send T049 '021C' (sub-table 02 = C) only` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): opened TD-TC-029263, TD-TC-029265, TD-TC-029266; Rule governs data returned in a response (K-table); cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-029263`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A13 (30-11): opened TD-TC-029263, TD-TC-029265, TD-TC-029266; Rule governs data returned in a response (K-table); cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `90a7502b`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/maestro_direct_pinless_debit/Maestro_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029263** (BR41_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-029263.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-029263/265/266 send T049 '021C' (sub-table 02 = C) only` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): opened TD-TC-029263, TD-TC-029265, TD-TC-029266; Rule governs data returned in a response (K-table); cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-029263`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A14 (30-11): opened TD-TC-029263, TD-TC-029265, TD-TC-029266; Rule governs data returned in a response (K-table); cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `20c888bf`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/maestro_direct_pinless_debit/Maestro_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029263** (BR41_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-029263.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-029263/265/266 send T049 '021C' (sub-table 02 = C) only` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A14 (30-11): opened TD-TC-029263, TD-TC-029265, TD-TC-029266; Rule governs data returned in a response (K-table); cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-029080`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '='.**<br><br>Worklist main C3 (30-11): opened TD-TC-029080.step1.purchase.json; expiry-only card data on a chip read (precedent D-13: NEEDS_SME)<br><br>**Action:** track 2 equivalent data<br><br>**Recorded review:** `d9f2e4ab`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/maestro_direct_pinless_debit/Maestro_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029080** (BR41_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-029080.step1.purchase.json`, `TD-TC-029080.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 1 Seg 100 → Card Discretionary Block Data`<br><br>**Step 2: What the test data sends / setup.** `1231 on EMV contact chip (Table 005 = 051)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): opened TD-TC-029080.step1.purchase.json; expiry-only card data on a chip read (precedent D-13: NEEDS_SME) ⚠️<br><br>**Step 4: Action.** track 2 equivalent data

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-029168`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened TC-029168 and TD-TC-029168.json; several acceptable codes without stated host setup (precedent C-04)<br><br>**Action:** one expected Response Code<br><br>**Recorded review:** `35d755f3`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/maestro_direct_pinless_debit/Maestro_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029168** (BR41_TS3_TC30)<br>**Name:** *"BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-029168.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code step 1`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC-029168 and TD-TC-029168.json; several acceptable codes without stated host setup (precedent C-04) ⚠️<br><br>**Step 4: Action.** one expected Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-029263`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TD-TC-029263.json (Table 005 = 101); no rule found that states the expiry format for entry mode 10 (S-xx precedent)<br><br>**Action:** BUYPASS to confirm expiry format for stored credentials<br><br>**Recorded review:** `fa13da06`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/maestro_direct_pinless_debit/Maestro_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029263** (BR41_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-029263.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 100 → Card Discretionary Block Data (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `0228` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TD-TC-029263.json (Table 005 = 101); no rule found that states the expiry format for entry mode 10 (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-029323`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C9 (30-11): opened TD-TC-029323 steps 1-2; negative net amount, ATL105 defines no sign for totals amounts (S-xx precedent)<br><br>**Action:** BUYPASS to confirm sign<br><br>**Recorded review:** `ded0efd2`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/maestro_direct_pinless_debit/Maestro_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029323** (BR41_TS9_TC3)<br>**Name:** *"BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-029323.step1.return.json`, `TD-TC-029323.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 105 Totals`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000 after Merchandise Return 1500` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TD-TC-029323 steps 1-2; negative net amount, ATL105 defines no sign for totals amounts (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm sign

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-029115 → TD-TC-029115.step1.purchase.json, TD-TC-029115.step2.timeout-reversal.json<br>TC-029147 → TD-TC-029147.step1.purchase.json, TD-TC-029147.step2.timeout-reversal.json<br>TC-029186 → TD-TC-029186.step1.purchase.json, TD-TC-029186.step2.timeout-reversal.json<br>TC-029216 → TD-TC-029216.step1.purchase.json, TD-TC-029216.step2.timeout-reversal.json<br>TC-029246 → TD-TC-029246.step1.purchase.json, TD-TC-029246.step2.timeout-reversal.json<br>TC-029276 → TD-TC-029276.step1.purchase.json, TD-TC-029276.step2.timeout-reversal.json<br>TC-029305 → TD-TC-029305.step1.purchase.json, TD-TC-029305.step2.timeout-reversal.json<br>TC-029386 → TD-TC-029386.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/maestro_direct_pinless_debit/Maestro_Direct_PINless_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029115** (BR41_TS2_TC17)<br>**Name:** *"BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-029115.step1.purchase.json`, `TD-TC-029115.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-029115.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-029169`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TD-TC-029169.json and spec p.104: Section 10.3.2 lists only Purchase, Merchandise Return\Refund and Time-out Reversal for PINless POS Debit, so the 'not supported' premise has an ATL105 basis<br><br>**Conclusion:** validator premise relies on the credit list (10.1.2)<br><br>**Recorded review:** `0530f631`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/maestro_direct_pinless_debit/Maestro_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029169** (BR41_TS3_TC31)<br>**Name:** *"BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Maestro Direct PINless POS Debit card (transaction not supported) → declined<br>**File:** `TD-TC-029169.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective / Prompt Code C (Mail/Phone Reversal)`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal on Maestro PINless POS Debit, expected decline` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TD-TC-029169.json and spec p.104: Section 10.3.2 lists only Purchase, Merchandise Return\Refund and Time-out Reversal for PINless POS Debit, so the 'not supported' premise has an ATL105 basis<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator premise relies on the credit list (10.1.2)

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-029081`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): opened TD-TC-029081 steps 1-2: the 'different terminal' is a generated environment value; part D decision [ba_dev_filter] C-07 says this is not a test data defect<br><br>**Conclusion:** second real terminal (environment value)<br><br>**Recorded review:** `8e2fb6d5`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/maestro_direct_pinless_debit/Maestro_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029081** (BR41_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-029081.step1.purchase.json`, `TD-TC-029081.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Seg 100 → Terminal Identifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TD-TC-029081 steps 1-2: the 'different terminal' is a generated environment value; part D decision [ba_dev_filter] C-07 says this is not a test data defect<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** second real terminal (environment value)

</td>
</tr>
</tbody>
</table>
