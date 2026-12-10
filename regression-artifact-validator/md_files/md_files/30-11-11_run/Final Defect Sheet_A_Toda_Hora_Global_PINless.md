# Run Set 30-11-2026: Defect Sheet (A Toda Hora Global PINless, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/a_toda_hora_global_pinless_debit/test_cases/test_cases.jsonl>) (279 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/a_toda_hora_global_pinless_debit/test_data>) (383 files)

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

**Main:** `atl105-full-generated-96e8cce1fc`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `a_toda_hora_global_pinless_debit:main:20261130-221609-d056e8` (status `finalized`)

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

**Main:** [A_Toda_Hora_Global_PINless_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Demo_Sheet.md>) · easy-read: [A_Toda_Hora_Global_PINless_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Sheet_Easy_Read.md>)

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

Generated from the finalized batch(es) `a_toda_hora_global_pinless_debit@20261130-221609-d056e8`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**64 TCs** (Main)<br>TC-040075 → TD-TC-040075.step1.purchase.json, TD-TC-040075.step2.timeout-reversal.json<br>TC-040076 → TD-TC-040076.step1.purchase.json, TD-TC-040076.step2.timeout-reversal.json<br>TC-040080 → TD-TC-040080.step1.purchase.json, TD-TC-040080.step2.timeout-reversal.json<br>TC-040081 → TD-TC-040081.step1.purchase.json, TD-TC-040081.step2.timeout-reversal.json, TD-TC-040081.step3.timeout-reversal.json<br>TC-040082 → TD-TC-040082.step1.purchase.json, TD-TC-040082.step2.timeout-reversal.json<br>TC-040083 → TD-TC-040083.step1.purchase.json, TD-TC-040083.step2.timeout-reversal.json<br>TC-040084 → TD-TC-040084.step1.purchase.json, TD-TC-040084.step2.timeout-reversal.json<br>TC-040085 → TD-TC-040085.step1.purchase.json, TD-TC-040085.step2.timeout-reversal.json, TD-TC-040085.step3.timeout-reversal.json, TD-TC-040085.step4.timeout-reversal.json<br>TC-040107 → TD-TC-040107.step1.purchase.json, TD-TC-040107.step2.timeout-reversal.json<br>TC-040108 → TD-TC-040108.step1.purchase.json, TD-TC-040108.step2.timeout-reversal.json<br>TC-040113 → TD-TC-040113.step1.purchase.json, TD-TC-040113.step2.timeout-reversal.json<br>TC-040114 → TD-TC-040114.step1.purchase.json, TD-TC-040114.step2.timeout-reversal.json, TD-TC-040114.step3.timeout-reversal.json<br>TC-040115 → TD-TC-040115.step1.purchase.json, TD-TC-040115.step2.timeout-reversal.json<br>TC-040116 → TD-TC-040116.step1.purchase.json, TD-TC-040116.step2.timeout-reversal.json<br>TC-040117 → TD-TC-040117.step1.purchase.json, TD-TC-040117.step2.timeout-reversal.json<br>TC-040118 → TD-TC-040118.step1.purchase.json, TD-TC-040118.step2.timeout-reversal.json, TD-TC-040118.step3.timeout-reversal.json, TD-TC-040118.step4.timeout-reversal.json<br>TC-040137 → TD-TC-040137.step1.purchase.json, TD-TC-040137.step2.timeout-reversal.json<br>TC-040138 → TD-TC-040138.step1.purchase.json, TD-TC-040138.step2.timeout-reversal.json<br>TC-040142 → TD-TC-040142.step1.purchase.json, TD-TC-040142.step2.timeout-reversal.json<br>TC-040143 → TD-TC-040143.step1.purchase.json, TD-TC-040143.step2.timeout-reversal.json, TD-TC-040143.step3.timeout-reversal.json<br>TC-040144 → TD-TC-040144.step1.purchase.json, TD-TC-040144.step2.timeout-reversal.json<br>TC-040145 → TD-TC-040145.step1.purchase.json, TD-TC-040145.step2.timeout-reversal.json<br>TC-040146 → TD-TC-040146.step1.purchase.json, TD-TC-040146.step2.timeout-reversal.json<br>TC-040147 → TD-TC-040147.step1.purchase.json, TD-TC-040147.step2.timeout-reversal.json, TD-TC-040147.step3.timeout-reversal.json, TD-TC-040147.step4.timeout-reversal.json<br>TC-040174 → TD-TC-040174.step1.purchase.json, TD-TC-040174.step2.timeout-reversal.json<br>TC-040175 → TD-TC-040175.step1.purchase.json, TD-TC-040175.step2.timeout-reversal.json<br>TC-040179 → TD-TC-040179.step1.purchase.json, TD-TC-040179.step2.timeout-reversal.json<br>TC-040180 → TD-TC-040180.step1.purchase.json, TD-TC-040180.step2.timeout-reversal.json, TD-TC-040180.step3.timeout-reversal.json<br>TC-040181 → TD-TC-040181.step1.purchase.json, TD-TC-040181.step2.timeout-reversal.json<br>TC-040182 → TD-TC-040182.step1.purchase.json, TD-TC-040182.step2.timeout-reversal.json<br>TC-040183 → TD-TC-040183.step1.purchase.json, TD-TC-040183.step2.timeout-reversal.json<br>TC-040184 → TD-TC-040184.step1.purchase.json, TD-TC-040184.step2.timeout-reversal.json, TD-TC-040184.step3.timeout-reversal.json, TD-TC-040184.step4.timeout-reversal.json<br>TC-040202 → TD-TC-040202.step1.purchase.json, TD-TC-040202.step2.timeout-reversal.json<br>TC-040203 → TD-TC-040203.step1.purchase.json, TD-TC-040203.step2.timeout-reversal.json<br>TC-040207 → TD-TC-040207.step1.purchase.json, TD-TC-040207.step2.timeout-reversal.json<br>TC-040208 → TD-TC-040208.step1.purchase.json, TD-TC-040208.step2.timeout-reversal.json, TD-TC-040208.step3.timeout-reversal.json<br>TC-040209 → TD-TC-040209.step1.purchase.json, TD-TC-040209.step2.timeout-reversal.json<br>TC-040210 → TD-TC-040210.step1.purchase.json, TD-TC-040210.step2.timeout-reversal.json<br>TC-040211 → TD-TC-040211.step1.purchase.json, TD-TC-040211.step2.timeout-reversal.json<br>TC-040212 → TD-TC-040212.step1.purchase.json, TD-TC-040212.step2.timeout-reversal.json, TD-TC-040212.step3.timeout-reversal.json, TD-TC-040212.step4.timeout-reversal.json<br>TC-040230 → TD-TC-040230.step1.purchase.json, TD-TC-040230.step2.timeout-reversal.json<br>TC-040231 → TD-TC-040231.step1.purchase.json, TD-TC-040231.step2.timeout-reversal.json<br>TC-040235 → TD-TC-040235.step1.purchase.json, TD-TC-040235.step2.timeout-reversal.json<br>TC-040236 → TD-TC-040236.step1.purchase.json, TD-TC-040236.step2.timeout-reversal.json, TD-TC-040236.step3.timeout-reversal.json<br>TC-040237 → TD-TC-040237.step1.purchase.json, TD-TC-040237.step2.timeout-reversal.json<br>TC-040238 → TD-TC-040238.step1.purchase.json, TD-TC-040238.step2.timeout-reversal.json<br>TC-040239 → TD-TC-040239.step1.purchase.json, TD-TC-040239.step2.timeout-reversal.json<br>TC-040240 → TD-TC-040240.step1.purchase.json, TD-TC-040240.step2.timeout-reversal.json, TD-TC-040240.step3.timeout-reversal.json, TD-TC-040240.step4.timeout-reversal.json<br>TC-040258 → TD-TC-040258.step1.purchase.json, TD-TC-040258.step2.timeout-reversal.json<br>TC-040259 → TD-TC-040259.step1.purchase.json, TD-TC-040259.step2.timeout-reversal.json<br>TC-040262 → TD-TC-040262.step1.purchase.json, TD-TC-040262.step2.timeout-reversal.json<br>TC-040263 → TD-TC-040263.step1.purchase.json, TD-TC-040263.step2.timeout-reversal.json, TD-TC-040263.step3.timeout-reversal.json<br>TC-040264 → TD-TC-040264.step1.purchase.json, TD-TC-040264.step2.timeout-reversal.json<br>TC-040265 → TD-TC-040265.step1.purchase.json, TD-TC-040265.step2.timeout-reversal.json<br>TC-040266 → TD-TC-040266.step1.purchase.json, TD-TC-040266.step2.timeout-reversal.json<br>TC-040267 → TD-TC-040267.step1.purchase.json, TD-TC-040267.step2.timeout-reversal.json, TD-TC-040267.step3.timeout-reversal.json, TD-TC-040267.step4.timeout-reversal.json<br>TC-040286 → TD-TC-040286.step1.purchase.json, TD-TC-040286.step2.timeout-reversal.json<br>TC-040287 → TD-TC-040287.step1.purchase.json, TD-TC-040287.step2.timeout-reversal.json<br>TC-040291 → TD-TC-040291.step1.purchase.json, TD-TC-040291.step2.timeout-reversal.json<br>TC-040292 → TD-TC-040292.step1.purchase.json, TD-TC-040292.step2.timeout-reversal.json, TD-TC-040292.step3.timeout-reversal.json<br>TC-040293 → TD-TC-040293.step1.purchase.json, TD-TC-040293.step2.timeout-reversal.json<br>TC-040294 → TD-TC-040294.step1.purchase.json, TD-TC-040294.step2.timeout-reversal.json<br>TC-040295 → TD-TC-040295.step1.purchase.json, TD-TC-040295.step2.timeout-reversal.json<br>TC-040296 → TD-TC-040296.step1.purchase.json, TD-TC-040296.step2.timeout-reversal.json, TD-TC-040296.step3.timeout-reversal.json, TD-TC-040296.step4.timeout-reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '0229' (February 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2902'; the file repeats '0229', which read as YYMM is month '29' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 2902 (YYMM of the original's expiry)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040075** (BR69_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-040075.step1.purchase.json`, `TD-TC-040075.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-040075.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5568542211020569`**<br>• **Card Discretionary Block Data** = **`0229`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`400751`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-040075.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5568542211020569`**<br>• **Card Discretionary Block Data** = **`0229`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '0229' (February 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2902'; the file repeats '0229', which read as YYMM is month '29' - not a valid month. ❌<br>• **Actual** = `0229` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `2902` - the expiry as YYMM (the original's MMYY `0229` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 2902 (YYMM of the original's expiry)<br><br>**Check by hand:** step 2, [TD-TC-040075.step2.timeout-reversal.json line 15](<../../../../30_11_11_full_run/a_toda_hora_global_pinless_debit/test_data/TD-TC-040075.step2.timeout-reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**20 TCs** (Main)<br>TC-040093 → TD-TC-040093.json<br>TC-040124 → TD-TC-040124.json<br>TC-040152 → TD-TC-040152.json<br>TC-040157 → TD-TC-040157.json<br>TC-040159 → TD-TC-040159.json<br>TC-040161 → TD-TC-040161.json<br>TC-040189 → TD-TC-040189.json<br>TC-040217 → TD-TC-040217.json<br>TC-040245 → TD-TC-040245.json<br>TC-040272 → TD-TC-040272.json<br>TC-040301 → TD-TC-040301.json<br>TC-040306 → TD-TC-040306.json<br>TC-040310 → TD-TC-040310.json<br>TC-040313 → TD-TC-040313.json<br>TC-040316 → TD-TC-040316.json<br>TC-040319 → TD-TC-040319.json<br>TC-040322 → TD-TC-040322.json<br>TC-040325 → TD-TC-040325.json<br>TC-040328 → TD-TC-040328.json<br>TC-040368 → TD-TC-040368.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>'0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** a Card Type for this PINless debit card (other tests of the run send 020)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040093** (BR69_TS1_TC33)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** Response / oracle check: Purchase/Capture → declined (issuer decline)<br>**File:** `TD-TC-040093.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ❌<br>• **Account Number** = **`5131113605233305`**<br>• **Card Discretionary Block Data** = **`320720167734438`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`400931`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** '0001' has Card Type '001', not 020 (Credit). ❌<br>• **Actual** = `0001` ❌<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** a Card Type for this PINless debit card (other tests of the run send 020)<br><br>**Check by hand:** step 1, [TD-TC-040093.json line 10](<../../../../30_11_11_full_run/a_toda_hora_global_pinless_debit/test_data/TD-TC-040093.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**173 TCs** (Main)<br>TC-040063 → TD-TC-040063.json<br>TC-040064 → TD-TC-040064.json<br>TC-040065 → TD-TC-040065.json<br>TC-040066 → TD-TC-040066.json<br>TC-040067 → TD-TC-040067.json<br>TC-040068 → TD-TC-040068.json<br>TC-040069 → TD-TC-040069.json<br>TC-040070 → TD-TC-040070.json<br>TC-040071 → TD-TC-040071.json<br>TC-040072 → TD-TC-040072.json<br>TC-040073 → TD-TC-040073.json<br>TC-040074 → TD-TC-040074.json<br>TC-040077 → TD-TC-040077.json<br>TC-040078 → TD-TC-040078.json<br>TC-040079 → TD-TC-040079.json<br>TC-040087 → TD-TC-040087.json<br>TC-040088 → TD-TC-040088.json<br>TC-040089 → TD-TC-040089.json<br>TC-040090 → TD-TC-040090.json<br>TC-040091 → TD-TC-040091.json<br>TC-040092 → TD-TC-040092.json<br>TC-040094 → TD-TC-040094.json<br>TC-040095 → TD-TC-040095.json<br>TC-040096 → TD-TC-040096.json<br>TC-040097 → TD-TC-040097.json<br>TC-040098 → TD-TC-040098.json<br>TC-040099 → TD-TC-040099.json<br>TC-040100 → TD-TC-040100.json<br>TC-040101 → TD-TC-040101.json<br>TC-040102 → TD-TC-040102.json<br>TC-040103 → TD-TC-040103.json<br>TC-040104 → TD-TC-040104.json<br>TC-040105 → TD-TC-040105.json<br>TC-040106 → TD-TC-040106.json<br>TC-040109 → TD-TC-040109.json<br>TC-040110 → TD-TC-040110.json<br>TC-040111 → TD-TC-040111.json<br>TC-040112 → TD-TC-040112.json<br>TC-040120 → TD-TC-040120.json<br>TC-040121 → TD-TC-040121.json<br>TC-040122 → TD-TC-040122.json<br>TC-040123 → TD-TC-040123.json<br>TC-040125 → TD-TC-040125.json<br>TC-040126 → TD-TC-040126.json<br>TC-040128 → TD-TC-040128.json<br>TC-040129 → TD-TC-040129.json<br>TC-040130 → TD-TC-040130.json<br>TC-040131 → TD-TC-040131.json<br>TC-040133 → TD-TC-040133.json<br>TC-040134 → TD-TC-040134.json<br>TC-040135 → TD-TC-040135.json<br>TC-040136 → TD-TC-040136.json<br>TC-040139 → TD-TC-040139.json<br>TC-040141 → TD-TC-040141.json<br>TC-040149 → TD-TC-040149.json<br>TC-040150 → TD-TC-040150.json<br>TC-040151 → TD-TC-040151.json<br>TC-040154 → TD-TC-040154.json<br>TC-040155 → TD-TC-040155.json<br>TC-040156 → TD-TC-040156.json<br>TC-040158 → TD-TC-040158.json<br>TC-040160 → TD-TC-040160.json<br>TC-040162 → TD-TC-040162.json<br>TC-040163 → TD-TC-040163.json<br>TC-040165 → TD-TC-040165.json<br>TC-040166 → TD-TC-040166.json<br>TC-040167 → TD-TC-040167.json<br>TC-040168 → TD-TC-040168.json<br>TC-040170 → TD-TC-040170.json<br>TC-040171 → TD-TC-040171.json<br>TC-040172 → TD-TC-040172.json<br>TC-040173 → TD-TC-040173.json<br>TC-040176 → TD-TC-040176.json<br>TC-040178 → TD-TC-040178.json<br>TC-040186 → TD-TC-040186.json<br>TC-040187 → TD-TC-040187.json<br>TC-040188 → TD-TC-040188.json<br>TC-040191 → TD-TC-040191.json<br>TC-040193 → TD-TC-040193.json<br>TC-040194 → TD-TC-040194.json<br>TC-040195 → TD-TC-040195.json<br>TC-040196 → TD-TC-040196.json<br>TC-040198 → TD-TC-040198.json<br>TC-040199 → TD-TC-040199.json<br>TC-040200 → TD-TC-040200.json<br>TC-040201 → TD-TC-040201.json<br>TC-040204 → TD-TC-040204.json<br>TC-040206 → TD-TC-040206.json<br>TC-040214 → TD-TC-040214.json<br>TC-040215 → TD-TC-040215.json<br>TC-040216 → TD-TC-040216.json<br>TC-040219 → TD-TC-040219.json<br>TC-040221 → TD-TC-040221.json<br>TC-040222 → TD-TC-040222.json<br>TC-040223 → TD-TC-040223.json<br>TC-040224 → TD-TC-040224.json<br>TC-040226 → TD-TC-040226.json<br>TC-040227 → TD-TC-040227.json<br>TC-040228 → TD-TC-040228.json<br>TC-040229 → TD-TC-040229.json<br>TC-040232 → TD-TC-040232.json<br>TC-040234 → TD-TC-040234.json<br>TC-040242 → TD-TC-040242.json<br>TC-040243 → TD-TC-040243.json<br>TC-040244 → TD-TC-040244.json<br>TC-040247 → TD-TC-040247.json<br>TC-040249 → TD-TC-040249.json<br>TC-040250 → TD-TC-040250.json<br>TC-040251 → TD-TC-040251.json<br>TC-040252 → TD-TC-040252.json<br>TC-040254 → TD-TC-040254.json<br>TC-040255 → TD-TC-040255.json<br>TC-040256 → TD-TC-040256.json<br>TC-040257 → TD-TC-040257.json<br>TC-040260 → TD-TC-040260.json<br>TC-040261 → TD-TC-040261.json<br>TC-040269 → TD-TC-040269.json<br>TC-040270 → TD-TC-040270.json<br>TC-040274 → TD-TC-040274.json<br>TC-040275 → TD-TC-040275.json<br>TC-040277 → TD-TC-040277.json<br>TC-040278 → TD-TC-040278.json<br>TC-040279 → TD-TC-040279.json<br>TC-040280 → TD-TC-040280.json<br>TC-040282 → TD-TC-040282.json<br>TC-040283 → TD-TC-040283.json<br>TC-040284 → TD-TC-040284.json<br>TC-040285 → TD-TC-040285.json<br>TC-040288 → TD-TC-040288.json<br>TC-040290 → TD-TC-040290.json<br>TC-040298 → TD-TC-040298.json<br>TC-040299 → TD-TC-040299.json<br>TC-040300 → TD-TC-040300.json<br>TC-040303 → TD-TC-040303.json<br>TC-040305 → TD-TC-040305.json<br>TC-040307 → TD-TC-040307.json<br>TC-040309 → TD-TC-040309.json<br>TC-040311 → TD-TC-040311.json<br>TC-040314 → TD-TC-040314.json<br>TC-040317 → TD-TC-040317.json<br>TC-040320 → TD-TC-040320.json<br>TC-040323 → TD-TC-040323.json<br>TC-040326 → TD-TC-040326.json<br>TC-040329 → TD-TC-040329.json<br>TC-040330 → TD-TC-040330.json<br>TC-040331 → TD-TC-040331.json<br>TC-040332 → TD-TC-040332.json<br>TC-040333 → TD-TC-040333.json<br>TC-040334 → TD-TC-040334.json<br>TC-040335 → TD-TC-040335.json<br>TC-040336 → TD-TC-040336.json<br>TC-040337 → TD-TC-040337.json<br>TC-040338 → TD-TC-040338.json<br>TC-040339 → TD-TC-040339.json<br>TC-040340 → TD-TC-040340.json<br>TC-040341 → TD-TC-040341.json<br>TC-040342 → TD-TC-040342.json<br>TC-040343 → TD-TC-040343.json<br>TC-040344 → TD-TC-040344.json<br>TC-040345 → TD-TC-040345.json<br>TC-040346 → TD-TC-040346.json<br>TC-040347 → TD-TC-040347.json<br>TC-040348 → TD-TC-040348.json<br>TC-040349 → TD-TC-040349.json<br>TC-040350 → TD-TC-040350.json<br>TC-040351 → TD-TC-040351.json<br>TC-040352 → TD-TC-040352.json<br>TC-040353 → TD-TC-040353.json<br>TC-040354 → TD-TC-040354.json<br>TC-040355 → TD-TC-040355.json<br>TC-040356 → TD-TC-040356.json<br>TC-040357 → TD-TC-040357.json<br>TC-040358 → TD-TC-040358.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>'0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** a debit/credit Card Type for this PINless debit card, not the fleet type<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040063** (BR69_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-040063.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ❌<br>• **Account Number** = **`5533190151226663`**<br>• **Card Discretionary Block Data** = **`29032012864368190112`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`400631`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** '0001' has Card Type '001', not 020 (Credit). ❌<br>• **Actual** = `0001` ❌<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** a debit/credit Card Type for this PINless debit card, not the fleet type<br><br>**Check by hand:** step 1, [TD-TC-040063.json line 10](<../../../../30_11_11_full_run/a_toda_hora_global_pinless_debit/test_data/TD-TC-040063.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**6 TCs** (Main)<br>TC-040258 → TD-TC-040258.step1.purchase.json, TD-TC-040258.step2.timeout-reversal.json<br>TC-040259 → TD-TC-040259.step1.purchase.json, TD-TC-040259.step2.timeout-reversal.json<br>TC-040263 → TD-TC-040263.step1.purchase.json, TD-TC-040263.step2.timeout-reversal.json, TD-TC-040263.step3.timeout-reversal.json<br>TC-040264 → TD-TC-040264.step1.purchase.json, TD-TC-040264.step2.timeout-reversal.json<br>TC-040272 → TD-TC-040272.json<br>TC-040325 → TD-TC-040325.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040258** (BR69_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-040258.step1.purchase.json`, `TD-TC-040258.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-040258.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5568681773139944`**<br>• **Card Discretionary Block Data** = **`0931`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`402581`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-040258.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5568681773139944`**<br>• **Card Discretionary Block Data** = **`0931`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-040258.step1.purchase.json line 27](<../../../../30_11_11_full_run/a_toda_hora_global_pinless_debit/test_data/TD-TC-040258.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**54 TCs** (Main)<br>TC-040076 → TD-TC-040076.step1.purchase.json, TD-TC-040076.step2.timeout-reversal.json<br>TC-040080 → TD-TC-040080.step1.purchase.json, TD-TC-040080.step2.timeout-reversal.json<br>TC-040081 → TD-TC-040081.step1.purchase.json, TD-TC-040081.step2.timeout-reversal.json, TD-TC-040081.step3.timeout-reversal.json<br>TC-040082 → TD-TC-040082.step1.purchase.json, TD-TC-040082.step2.timeout-reversal.json<br>TC-040083 → TD-TC-040083.step1.purchase.json, TD-TC-040083.step2.timeout-reversal.json<br>TC-040084 → TD-TC-040084.step1.purchase.json, TD-TC-040084.step2.timeout-reversal.json<br>TC-040085 → TD-TC-040085.step1.purchase.json, TD-TC-040085.step2.timeout-reversal.json, TD-TC-040085.step3.timeout-reversal.json, TD-TC-040085.step4.timeout-reversal.json<br>TC-040086 → TD-TC-040086.step1.purchase.json, TD-TC-040086.step2.totals.json<br>TC-040107 → TD-TC-040107.step1.purchase.json, TD-TC-040107.step2.timeout-reversal.json<br>TC-040108 → TD-TC-040108.step1.purchase.json, TD-TC-040108.step2.timeout-reversal.json<br>TC-040113 → TD-TC-040113.step1.purchase.json, TD-TC-040113.step2.timeout-reversal.json<br>TC-040114 → TD-TC-040114.step1.purchase.json, TD-TC-040114.step2.timeout-reversal.json, TD-TC-040114.step3.timeout-reversal.json<br>TC-040115 → TD-TC-040115.step1.purchase.json, TD-TC-040115.step2.timeout-reversal.json<br>TC-040116 → TD-TC-040116.step1.purchase.json, TD-TC-040116.step2.timeout-reversal.json<br>TC-040117 → TD-TC-040117.step1.purchase.json, TD-TC-040117.step2.timeout-reversal.json<br>TC-040118 → TD-TC-040118.step1.purchase.json, TD-TC-040118.step2.timeout-reversal.json, TD-TC-040118.step3.timeout-reversal.json, TD-TC-040118.step4.timeout-reversal.json<br>TC-040119 → TD-TC-040119.step1.purchase.json, TD-TC-040119.step2.totals.json<br>TC-040137 → TD-TC-040137.step1.purchase.json, TD-TC-040137.step2.timeout-reversal.json<br>TC-040138 → TD-TC-040138.step1.purchase.json, TD-TC-040138.step2.timeout-reversal.json<br>TC-040142 → TD-TC-040142.step1.purchase.json, TD-TC-040142.step2.timeout-reversal.json<br>TC-040143 → TD-TC-040143.step1.purchase.json, TD-TC-040143.step2.timeout-reversal.json, TD-TC-040143.step3.timeout-reversal.json<br>TC-040144 → TD-TC-040144.step1.purchase.json, TD-TC-040144.step2.timeout-reversal.json<br>TC-040145 → TD-TC-040145.step1.purchase.json, TD-TC-040145.step2.timeout-reversal.json<br>TC-040146 → TD-TC-040146.step1.purchase.json, TD-TC-040146.step2.timeout-reversal.json<br>TC-040147 → TD-TC-040147.step1.purchase.json, TD-TC-040147.step2.timeout-reversal.json, TD-TC-040147.step3.timeout-reversal.json, TD-TC-040147.step4.timeout-reversal.json<br>TC-040148 → TD-TC-040148.step1.purchase.json, TD-TC-040148.step2.totals.json<br>TC-040174 → TD-TC-040174.step1.purchase.json, TD-TC-040174.step2.timeout-reversal.json<br>TC-040175 → TD-TC-040175.step1.purchase.json, TD-TC-040175.step2.timeout-reversal.json<br>TC-040179 → TD-TC-040179.step1.purchase.json, TD-TC-040179.step2.timeout-reversal.json<br>TC-040180 → TD-TC-040180.step1.purchase.json, TD-TC-040180.step2.timeout-reversal.json, TD-TC-040180.step3.timeout-reversal.json<br>TC-040181 → TD-TC-040181.step1.purchase.json, TD-TC-040181.step2.timeout-reversal.json<br>TC-040182 → TD-TC-040182.step1.purchase.json, TD-TC-040182.step2.timeout-reversal.json<br>TC-040183 → TD-TC-040183.step1.purchase.json, TD-TC-040183.step2.timeout-reversal.json<br>TC-040184 → TD-TC-040184.step1.purchase.json, TD-TC-040184.step2.timeout-reversal.json, TD-TC-040184.step3.timeout-reversal.json, TD-TC-040184.step4.timeout-reversal.json<br>TC-040185 → TD-TC-040185.step1.purchase.json, TD-TC-040185.step2.totals.json<br>TC-040286 → TD-TC-040286.step1.purchase.json, TD-TC-040286.step2.timeout-reversal.json<br>TC-040287 → TD-TC-040287.step1.purchase.json, TD-TC-040287.step2.timeout-reversal.json<br>TC-040291 → TD-TC-040291.step1.purchase.json, TD-TC-040291.step2.timeout-reversal.json<br>TC-040292 → TD-TC-040292.step1.purchase.json, TD-TC-040292.step2.timeout-reversal.json, TD-TC-040292.step3.timeout-reversal.json<br>TC-040293 → TD-TC-040293.step1.purchase.json, TD-TC-040293.step2.timeout-reversal.json<br>TC-040294 → TD-TC-040294.step1.purchase.json, TD-TC-040294.step2.timeout-reversal.json<br>TC-040295 → TD-TC-040295.step1.purchase.json, TD-TC-040295.step2.timeout-reversal.json<br>TC-040296 → TD-TC-040296.step1.purchase.json, TD-TC-040296.step2.timeout-reversal.json, TD-TC-040296.step3.timeout-reversal.json, TD-TC-040296.step4.timeout-reversal.json<br>TC-040297 → TD-TC-040297.step1.purchase.json, TD-TC-040297.step2.totals.json<br>TC-040304 → TD-TC-040304.step1.return.json, TD-TC-040304.step2.totals.json<br>TC-040308 → TD-TC-040308.step1.return.json, TD-TC-040308.step2.totals.json<br>TC-040312 → TD-TC-040312.step1.return.json, TD-TC-040312.step2.totals.json<br>TC-040315 → TD-TC-040315.step1.return.json, TD-TC-040315.step2.totals.json<br>TC-040327 → TD-TC-040327.step1.return.json, TD-TC-040327.step2.totals.json<br>TC-040359 → TD-TC-040359.json<br>TC-040360 → TD-TC-040360.json<br>TC-040361 → TD-TC-040361.json<br>TC-040364 → TD-TC-040364.json<br>TC-040365 → TD-TC-040365.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card read from the chip or stripe, but the card data is only an MMYY expiry)<br>`D-13`

</td>
<td align="left" valign="top">

**Card read from the chip or stripe, but the card data is only an MMYY expiry.**<br><br>**What the checker reports:** '1129' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-040075.<br><br>**Fix:** A value that meets: AN, variable length 51.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=79>)<br>
**ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=80>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040076** (BR69_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-040076.step1.purchase.json`, `TD-TC-040076.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-040076.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5569928859227336`**<br>• **Card Discretionary Block Data** = **`1129`** ⚠️<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`400761`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-040076.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5569928859227336`**<br>• **Card Discretionary Block Data** = **`1129`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`400761`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '1129' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. ⚠️<br>• **Actual** = `1129` ⚠️<br>• **Expected** = `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.<br><br>**Corrected version.** A value that meets: AN, variable length 51.<br><br>**Check by hand:** step 1, [TD-TC-040076.step1.purchase.json line 15](<../../../../30_11_11_full_run/a_toda_hora_global_pinless_debit/test_data/TD-TC-040076.step1.purchase.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**21 TCs** (Main)<br>TC-040247 → TD-TC-040247.json<br>TC-040249 → TD-TC-040249.json<br>TC-040250 → TD-TC-040250.json<br>TC-040251 → TD-TC-040251.json<br>TC-040252 → TD-TC-040252.json<br>TC-040254 → TD-TC-040254.json<br>TC-040255 → TD-TC-040255.json<br>TC-040256 → TD-TC-040256.json<br>TC-040257 → TD-TC-040257.json<br>TC-040260 → TD-TC-040260.json<br>TC-040261 → TD-TC-040261.json<br>TC-040262 → TD-TC-040262.step1.purchase.json, TD-TC-040262.step2.timeout-reversal.json<br>TC-040265 → TD-TC-040265.step1.purchase.json, TD-TC-040265.step2.timeout-reversal.json<br>TC-040266 → TD-TC-040266.step1.purchase.json, TD-TC-040266.step2.timeout-reversal.json<br>TC-040267 → TD-TC-040267.step1.purchase.json, TD-TC-040267.step2.timeout-reversal.json, TD-TC-040267.step3.timeout-reversal.json, TD-TC-040267.step4.timeout-reversal.json<br>TC-040268 → TD-TC-040268.step1.purchase.json, TD-TC-040268.step2.totals.json<br>TC-040269 → TD-TC-040269.json<br>TC-040270 → TD-TC-040270.json<br>TC-040274 → TD-TC-040274.json<br>TC-040323 → TD-TC-040323.json<br>TC-040324 → TD-TC-040324.step1.return.json, TD-TC-040324.step2.totals.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040247** (BR69_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-040247.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560971835213011`**<br>• **Card Discretionary Block Data** = **`0532`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`402471`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-040247.json line 58](<../../../../30_11_11_full_run/a_toda_hora_global_pinless_debit/test_data/TD-TC-040247.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-040158 → TD-TC-040158.json<br>TC-040160 → TD-TC-040160.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040158** (BR69_TS3_TC29)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-040158.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5565892393644782`**<br>• **Card Discretionary Block Data** = **`3009`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`401581`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a reversal. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-040158.json line 23](<../../../../30_11_11_full_run/a_toda_hora_global_pinless_debit/test_data/TD-TC-040158.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**67 TCs** (Main)<br>TC-040080 → TD-TC-040080.step1.purchase.json, TD-TC-040080.step2.timeout-reversal.json<br>TC-040081 → TD-TC-040081.step1.purchase.json, TD-TC-040081.step2.timeout-reversal.json, TD-TC-040081.step3.timeout-reversal.json<br>TC-040083 → TD-TC-040083.step1.purchase.json, TD-TC-040083.step2.timeout-reversal.json<br>TC-040084 → TD-TC-040084.step1.purchase.json, TD-TC-040084.step2.timeout-reversal.json<br>TC-040085 → TD-TC-040085.step1.purchase.json, TD-TC-040085.step2.timeout-reversal.json, TD-TC-040085.step3.timeout-reversal.json, TD-TC-040085.step4.timeout-reversal.json<br>TC-040113 → TD-TC-040113.step1.purchase.json, TD-TC-040113.step2.timeout-reversal.json<br>TC-040114 → TD-TC-040114.step1.purchase.json, TD-TC-040114.step2.timeout-reversal.json, TD-TC-040114.step3.timeout-reversal.json<br>TC-040116 → TD-TC-040116.step1.purchase.json, TD-TC-040116.step2.timeout-reversal.json<br>TC-040117 → TD-TC-040117.step1.purchase.json, TD-TC-040117.step2.timeout-reversal.json<br>TC-040118 → TD-TC-040118.step1.purchase.json, TD-TC-040118.step2.timeout-reversal.json, TD-TC-040118.step3.timeout-reversal.json, TD-TC-040118.step4.timeout-reversal.json<br>TC-040142 → TD-TC-040142.step1.purchase.json, TD-TC-040142.step2.timeout-reversal.json<br>TC-040143 → TD-TC-040143.step1.purchase.json, TD-TC-040143.step2.timeout-reversal.json, TD-TC-040143.step3.timeout-reversal.json<br>TC-040145 → TD-TC-040145.step1.purchase.json, TD-TC-040145.step2.timeout-reversal.json<br>TC-040146 → TD-TC-040146.step1.purchase.json, TD-TC-040146.step2.timeout-reversal.json<br>TC-040147 → TD-TC-040147.step1.purchase.json, TD-TC-040147.step2.timeout-reversal.json, TD-TC-040147.step3.timeout-reversal.json, TD-TC-040147.step4.timeout-reversal.json<br>TC-040160 → TD-TC-040160.json<br>TC-040162 → TD-TC-040162.json<br>TC-040179 → TD-TC-040179.step1.purchase.json, TD-TC-040179.step2.timeout-reversal.json<br>TC-040180 → TD-TC-040180.step1.purchase.json, TD-TC-040180.step2.timeout-reversal.json, TD-TC-040180.step3.timeout-reversal.json<br>TC-040182 → TD-TC-040182.step1.purchase.json, TD-TC-040182.step2.timeout-reversal.json<br>TC-040183 → TD-TC-040183.step1.purchase.json, TD-TC-040183.step2.timeout-reversal.json<br>TC-040184 → TD-TC-040184.step1.purchase.json, TD-TC-040184.step2.timeout-reversal.json, TD-TC-040184.step3.timeout-reversal.json, TD-TC-040184.step4.timeout-reversal.json<br>TC-040207 → TD-TC-040207.step1.purchase.json, TD-TC-040207.step2.timeout-reversal.json<br>TC-040208 → TD-TC-040208.step1.purchase.json, TD-TC-040208.step2.timeout-reversal.json, TD-TC-040208.step3.timeout-reversal.json<br>TC-040210 → TD-TC-040210.step1.purchase.json, TD-TC-040210.step2.timeout-reversal.json<br>TC-040211 → TD-TC-040211.step1.purchase.json, TD-TC-040211.step2.timeout-reversal.json<br>TC-040212 → TD-TC-040212.step1.purchase.json, TD-TC-040212.step2.timeout-reversal.json, TD-TC-040212.step3.timeout-reversal.json, TD-TC-040212.step4.timeout-reversal.json<br>TC-040235 → TD-TC-040235.step1.purchase.json, TD-TC-040235.step2.timeout-reversal.json<br>TC-040236 → TD-TC-040236.step1.purchase.json, TD-TC-040236.step2.timeout-reversal.json, TD-TC-040236.step3.timeout-reversal.json<br>TC-040238 → TD-TC-040238.step1.purchase.json, TD-TC-040238.step2.timeout-reversal.json<br>TC-040239 → TD-TC-040239.step1.purchase.json, TD-TC-040239.step2.timeout-reversal.json<br>TC-040240 → TD-TC-040240.step1.purchase.json, TD-TC-040240.step2.timeout-reversal.json, TD-TC-040240.step3.timeout-reversal.json, TD-TC-040240.step4.timeout-reversal.json<br>TC-040262 → TD-TC-040262.step1.purchase.json, TD-TC-040262.step2.timeout-reversal.json<br>TC-040263 → TD-TC-040263.step1.purchase.json, TD-TC-040263.step2.timeout-reversal.json, TD-TC-040263.step3.timeout-reversal.json<br>TC-040265 → TD-TC-040265.step1.purchase.json, TD-TC-040265.step2.timeout-reversal.json<br>TC-040266 → TD-TC-040266.step1.purchase.json, TD-TC-040266.step2.timeout-reversal.json<br>TC-040267 → TD-TC-040267.step1.purchase.json, TD-TC-040267.step2.timeout-reversal.json, TD-TC-040267.step3.timeout-reversal.json, TD-TC-040267.step4.timeout-reversal.json<br>TC-040291 → TD-TC-040291.step1.purchase.json, TD-TC-040291.step2.timeout-reversal.json<br>TC-040292 → TD-TC-040292.step1.purchase.json, TD-TC-040292.step2.timeout-reversal.json, TD-TC-040292.step3.timeout-reversal.json<br>TC-040294 → TD-TC-040294.step1.purchase.json, TD-TC-040294.step2.timeout-reversal.json<br>TC-040295 → TD-TC-040295.step1.purchase.json, TD-TC-040295.step2.timeout-reversal.json<br>TC-040296 → TD-TC-040296.step1.purchase.json, TD-TC-040296.step2.timeout-reversal.json, TD-TC-040296.step3.timeout-reversal.json, TD-TC-040296.step4.timeout-reversal.json<br>TC-040303 → TD-TC-040303.json<br>TC-040304 → TD-TC-040304.step1.return.json, TD-TC-040304.step2.totals.json<br>TC-040305 → TD-TC-040305.json<br>TC-040307 → TD-TC-040307.json<br>TC-040308 → TD-TC-040308.step1.return.json, TD-TC-040308.step2.totals.json<br>TC-040309 → TD-TC-040309.json<br>TC-040311 → TD-TC-040311.json<br>TC-040312 → TD-TC-040312.step1.return.json, TD-TC-040312.step2.totals.json<br>TC-040314 → TD-TC-040314.json<br>TC-040315 → TD-TC-040315.step1.return.json, TD-TC-040315.step2.totals.json<br>TC-040317 → TD-TC-040317.json<br>TC-040318 → TD-TC-040318.step1.return.json, TD-TC-040318.step2.totals.json<br>TC-040320 → TD-TC-040320.json<br>TC-040321 → TD-TC-040321.step1.return.json, TD-TC-040321.step2.totals.json<br>TC-040323 → TD-TC-040323.json<br>TC-040324 → TD-TC-040324.step1.return.json, TD-TC-040324.step2.totals.json<br>TC-040326 → TD-TC-040326.json<br>TC-040327 → TD-TC-040327.step1.return.json, TD-TC-040327.step2.totals.json<br>TC-040345 → TD-TC-040345.json<br>TC-040346 → TD-TC-040346.json<br>TC-040347 → TD-TC-040347.json<br>TC-040348 → TD-TC-040348.json<br>TC-040349 → TD-TC-040349.json<br>TC-040350 → TD-TC-040350.json<br>TC-040351 → TD-TC-040351.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-040158.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040080** (BR69_TS1_TC20)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]"*<br>**Goal:** Valid flow: Purchase/Capture → Time-out Reversal<br>**File:** `TD-TC-040080.step1.purchase.json`, `TD-TC-040080.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-040080.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5565222876385580`**<br>• **Card Discretionary Block Data** = **`0130`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`400801`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-040080.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5565222876385580`**<br>• **Card Discretionary Block Data** = **`0130`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`400801`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 18](<../../../../30_11_11_full_run/a_toda_hora_global_pinless_debit/test_cases/test_cases.jsonl#L18>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**31 TCs** (Main)<br>TC-040064 → TD-TC-040064.json<br>TC-040070 → TD-TC-040070.json<br>TC-040071 → TD-TC-040071.json<br>TC-040077 → TD-TC-040077.json<br>TC-040096 → TD-TC-040096.json<br>TC-040102 → TD-TC-040102.json<br>TC-040103 → TD-TC-040103.json<br>TC-040109 → TD-TC-040109.json<br>TC-040126 → TD-TC-040126.json<br>TC-040133 → TD-TC-040133.json<br>TC-040139 → TD-TC-040139.json<br>TC-040163 → TD-TC-040163.json<br>TC-040170 → TD-TC-040170.json<br>TC-040176 → TD-TC-040176.json<br>TC-040191 → TD-TC-040191.json<br>TC-040198 → TD-TC-040198.json<br>TC-040204 → TD-TC-040204.json<br>TC-040219 → TD-TC-040219.json<br>TC-040226 → TD-TC-040226.json<br>TC-040232 → TD-TC-040232.json<br>TC-040247 → TD-TC-040247.json<br>TC-040254 → TD-TC-040254.json<br>TC-040260 → TD-TC-040260.json<br>TC-040275 → TD-TC-040275.json<br>TC-040282 → TD-TC-040282.json<br>TC-040288 → TD-TC-040288.json<br>TC-040359 → TD-TC-040359.json<br>TC-040360 → TD-TC-040360.json<br>TC-040361 → TD-TC-040361.json<br>TC-040364 → TD-TC-040364.json<br>TC-040365 → TD-TC-040365.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040064** (BR69_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-040064.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5533190151226663`**<br>• **Card Discretionary Block Data** = **`29032012864368190112`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`400641`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/a_toda_hora_global_pinless_debit/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-040368 → TD-TC-040368.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040368** (BR69_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-040368.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5561309105546761`**<br>• **Card Discretionary Block Data** = **`30022015213203924612`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`403681`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 279](<../../../../30_11_11_full_run/a_toda_hora_global_pinless_debit/test_cases/test_cases.jsonl#L279>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**Main**<br>`TC-040063`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 102 → ProductCode / Segment 111 Table 078.**<br><br>Worklist main A1 (30-11): Opened TD-TC-040063/64/65.json: non-fuel product 400 in Seg 102 and no Table 078; the rule is written for Fleet EMV programs (especially MasterCard Enhanced Fleet) and does not say whether a PINless POS Debit request must carry Table 078 - SME to confirm.<br><br>**Action:** Table 078 sub-table 14 measurement code for Non-Fuel products where required<br><br>**Recorded review:** `40e5453d`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-B-RULE-140<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040063** (BR69_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-040063.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 102 → ProductCode / Segment 111 Table 078`<br><br>**Step 2: What the test data sends / setup.** `Seg 102 product 400 (Appendix F: General merchandise), no Table 078 in Seg 111` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A1 (30-11): Opened TD-TC-040063/64/65.json: non-fuel product 400 in Seg 102 and no Table 078; the rule is written for Fleet EMV programs (especially MasterCard Enhanced Fleet) and does not say whether a PINless POS Debit request must carry Table 078 - SME to confirm. ⚠️<br><br>**Step 4: Action.** Table 078 sub-table 14 measurement code for Non-Fuel products where required

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-040064`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 102 → ProductCode / Segment 111 Table 078.**<br><br>Same as TC-040063: Worklist main A1 (30-11): Opened TD-TC-040063/64/65.json: non-fuel product 400 in Seg 102 and no Table 078; the rule is written for Fleet EMV programs (especially MasterCard Enhanced Fleet) and does not say whether a PINless POS Debit request must carry Table 078 - SME to confirm.<br><br>**Action:** Table 078 sub-table 14 measurement code for Non-Fuel products where required<br><br>**Recorded review:** `ee0617a5`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-B-RULE-140<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040064** (BR69_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-040064.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 102 → ProductCode / Segment 111 Table 078`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-040063: Worklist main A1 (30-11): Opened TD-TC-040063/64/65.json: non-fuel product 400 in Seg 102 and no Table 078; the rule is written for Fleet EMV programs (especially MasterCard Enhanced Fleet) and does not say whether a PINless POS Debit request must carry Table 078 - SME to confirm. ⚠️<br><br>**Step 4: Action.** Table 078 sub-table 14 measurement code for Non-Fuel products where required

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-040065`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 102 → ProductCode / Segment 111 Table 078.**<br><br>Same as TC-040063: Worklist main A1 (30-11): Opened TD-TC-040063/64/65.json: non-fuel product 400 in Seg 102 and no Table 078; the rule is written for Fleet EMV programs (especially MasterCard Enhanced Fleet) and does not say whether a PINless POS Debit request must carry Table 078 - SME to confirm.<br><br>**Action:** Table 078 sub-table 14 measurement code for Non-Fuel products where required<br><br>**Recorded review:** `fb7fe130`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-B-RULE-140<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040065** (BR69_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-040065.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 102 → ProductCode / Segment 111 Table 078`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-040063: Worklist main A1 (30-11): Opened TD-TC-040063/64/65.json: non-fuel product 400 in Seg 102 and no Table 078; the rule is written for Fleet EMV programs (especially MasterCard Enhanced Fleet) and does not say whether a PINless POS Debit request must carry Table 078 - SME to confirm. ⚠️<br><br>**Step 4: Action.** Table 078 sub-table 14 measurement code for Non-Fuel products where required

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-040247`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 034 (response).**<br><br>Worklist main A8 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `3eb4405e`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040247** (BR69_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-040247.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 034 (response)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-040249`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 034 (response).**<br><br>Same as TC-040247: Worklist main A8 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `c5e685e4`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040249** (BR69_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-040249.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 034 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-040247: Worklist main A8 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-040250`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 034 (response).**<br><br>Same as TC-040247: Worklist main A8 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `1696279d`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040250** (BR69_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-040250.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 034 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-040247: Worklist main A8 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-040247`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 038 (response).**<br><br>Worklist main A9 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `fcb16af9`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040247** (BR69_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-040247.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 038 (response)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-040249`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 038 (response).**<br><br>Same as TC-040247: Worklist main A9 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `bedab70c`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040249** (BR69_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-040249.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 038 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-040247: Worklist main A9 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-040250`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 038 (response).**<br><br>Same as TC-040247: Worklist main A9 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `1f464e4e`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040250** (BR69_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-040250.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 038 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-040247: Worklist main A9 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-040247`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 039 (response).**<br><br>Worklist main A10 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `5107d412`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040247** (BR69_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-040247.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 039 (response)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-040249`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 039 (response).**<br><br>Same as TC-040247: Worklist main A10 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `dc0241da`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040249** (BR69_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-040249.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 039 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-040247: Worklist main A10 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-040250`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 039 (response).**<br><br>Same as TC-040247: Worklist main A10 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `8da66cd9`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040250** (BR69_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-040250.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 039 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-040247: Worklist main A10 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-040247`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 044 (response).**<br><br>Worklist main A11 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `b76de5e4`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040247** (BR69_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-040247.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 044 (response)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-040249`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 044 (response).**<br><br>Same as TC-040247: Worklist main A11 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `cac49f01`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040249** (BR69_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-040249.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 044 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-040247: Worklist main A11 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-040250`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 044 (response).**<br><br>Same as TC-040247: Worklist main A11 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `5fbed05d`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040250** (BR69_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-040250.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 044 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-040247: Worklist main A11 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-040247`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 045 (response).**<br><br>Worklist main A12 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `0d2ffb33`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040247** (BR69_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-040247.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 045 (response)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-040249`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 045 (response).**<br><br>Same as TC-040247: Worklist main A12 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `8d11b5a8`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040249** (BR69_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-040249.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 045 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-040247: Worklist main A12 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-040250`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 045 (response).**<br><br>Same as TC-040247: Worklist main A12 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `b4fc4aa2`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040250** (BR69_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-040250.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 045 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-040247: Worklist main A12 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

**Main**<br>`TC-040247`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 046 (response).**<br><br>Worklist main A13 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `cf8fae58`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040247** (BR69_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-040247.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 046 (response)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

30

</td>
<td align="left" valign="top">

**Main**<br>`TC-040249`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 046 (response).**<br><br>Same as TC-040247: Worklist main A13 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `07820c59`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040249** (BR69_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-040249.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 046 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-040247: Worklist main A13 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

31

</td>
<td align="left" valign="top">

**Main**<br>`TC-040250`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 046 (response).**<br><br>Same as TC-040247: Worklist main A13 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `b53d677b`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040250** (BR69_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-040250.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 046 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-040247: Worklist main A13 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

32

</td>
<td align="left" valign="top">

**Main**<br>`TC-040247`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 047 (response).**<br><br>Worklist main A14 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `ec9770a5`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040247** (BR69_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-040247.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 047 (response)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A14 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

33

</td>
<td align="left" valign="top">

**Main**<br>`TC-040249`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 047 (response).**<br><br>Same as TC-040247: Worklist main A14 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `0e3ede56`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040249** (BR69_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-040249.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 047 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-040247: Worklist main A14 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

34

</td>
<td align="left" valign="top">

**Main**<br>`TC-040250`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 047 (response).**<br><br>Same as TC-040247: Worklist main A14 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `5c771e4a`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040250** (BR69_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-040250.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 047 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-040247: Worklist main A14 (30-11): Opened TD-TC-040247/040249/040250.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

35

</td>
<td align="left" valign="top">

**Main**<br>`TC-040075`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '='.**<br><br>Worklist main C3 (30-11): Opened step 1: chip-read purchase whose Card Discretionary Block Data is only an MMYY expiry; per precedent D-13 expiry-only card data on chip/stripe tests is for the SME.<br><br>**Action:** track/chip card data after the field separator<br><br>**Recorded review:** `eabd8b26`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-A-RULE-010<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040075** (BR69_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-040075.step1.purchase.json`, `TD-TC-040075.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-040075.step1.purchase.json → Seg 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0229 (expiry only, EMV contact chip, Table 005 = 051)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): Opened step 1: chip-read purchase whose Card Discretionary Block Data is only an MMYY expiry; per precedent D-13 expiry-only card data on chip/stripe tests is for the SME. ⚠️<br><br>**Step 4: Action.** track/chip card data after the field separator

</td>
</tr>
<tr>
<td align="left" valign="top">

36

</td>
<td align="left" valign="top">

**Main**<br>`TC-040158`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): Opened TC-040158: several Response Codes accepted with no stated host setup and an open SME question on support for Purchase Reversal (precedent C-04 → NEEDS_SME).<br><br>**Action:** one expected Response Code<br><br>**Recorded review:** `6a8f144a`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040158** (BR69_TS3_TC29)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-040158.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2 (no host setup stated; open SME question on Purchase Reversal support)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): Opened TC-040158: several Response Codes accepted with no stated host setup and an open SME question on support for Purchase Reversal (precedent C-04 → NEEDS_SME). ⚠️<br><br>**Step 4: Action.** one expected Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

37

</td>
<td align="left" valign="top">

**Main**<br>`TC-040247`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): Opened TD-TC-040247.json: COF entry mode 10 with expiry 0532; no compendium rule fixes the expiry format for stored credentials (S-xx precedent → NEEDS_SME).<br><br>**Action:** expiry format for entry mode 10<br><br>**Recorded review:** `0d76e9c7`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040247** (BR69_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-040247.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-040247.json → Seg 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0532 (Table 005 = 101, COF)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): Opened TD-TC-040247.json: COF entry mode 10 with expiry 0532; no compendium rule fixes the expiry format for stored credentials (S-xx precedent → NEEDS_SME). ⚠️<br><br>**Step 4: Action.** expiry format for entry mode 10

</td>
</tr>
<tr>
<td align="left" valign="top">

38

</td>
<td align="left" valign="top">

**Main**<br>`TC-040304`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C9 (30-11): Opened both steps: the return gives +count/-amount, and ATL105 defines no sign for a negative totals amount; the sidecar declares the totals as awaiting values - SME to confirm the representation.<br><br>**Action:** net -1500 for the CC bucket, sign not defined<br><br>**Recorded review:** `b324f99e`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040304** (BR69_TS9_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-040304.step1.return.json`, `TD-TC-040304.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-040304.step2.totals.json → Totals Data Segment`<br><br>**Step 2: What the test data sends / setup.** `CC count 00001, amount 00000000, grand total 00000000 after an approved 1500 Merchandise Return` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): Opened both steps: the return gives +count/-amount, and ATL105 defines no sign for a negative totals amount; the sidecar declares the totals as awaiting values - SME to confirm the representation. ⚠️<br><br>**Step 4: Action.** net -1500 for the CC bucket, sign not defined

</td>
</tr>
<tr>
<td align="left" valign="top">

39

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-040108 → TD-TC-040108.step1.purchase.json, TD-TC-040108.step2.timeout-reversal.json<br>TC-040138 → TD-TC-040138.step1.purchase.json, TD-TC-040138.step2.timeout-reversal.json<br>TC-040175 → TD-TC-040175.step1.purchase.json, TD-TC-040175.step2.timeout-reversal.json<br>TC-040203 → TD-TC-040203.step1.purchase.json, TD-TC-040203.step2.timeout-reversal.json<br>TC-040231 → TD-TC-040231.step1.purchase.json, TD-TC-040231.step2.timeout-reversal.json<br>TC-040259 → TD-TC-040259.step1.purchase.json, TD-TC-040259.step2.timeout-reversal.json<br>TC-040287 → TD-TC-040287.step1.purchase.json, TD-TC-040287.step2.timeout-reversal.json<br>TC-040367 → TD-TC-040367.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040108** (BR69_TS2_TC16)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-040108.step1.purchase.json`, `TD-TC-040108.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-040108.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

40

</td>
<td align="left" valign="top">

**Main**<br>`TC-040159`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): Opened TC-040159 and TD-TC-040159.json; spec-find shows ATL105 2026-3 PDF p.104 (10-27) lists the only POS transactions supported for PINless POS Debit (Purchase, Merchandise Return\Refund, Time-out Reversal), so the 'not supported' premise does rest on ATL105 text.<br><br>**Conclusion:** premise stated in ATL105<br><br>**Recorded review:** `e9290b73`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040159** (BR69_TS3_TC30)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 A Toda Hora Global PINless POS Debit card (transaction not supported) → declined<br>**File:** `TD-TC-040159.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (Transaction Type C) on a PINless POS Debit card → declined` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): Opened TC-040159 and TD-TC-040159.json; spec-find shows ATL105 2026-3 PDF p.104 (10-27) lists the only POS transactions supported for PINless POS Debit (Purchase, Merchandise Return\Refund, Time-out Reversal), so the 'not supported' premise does rest on ATL105 text.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** premise stated in ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

41

</td>
<td align="left" valign="top">

**Main**<br>`TC-040076`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): Opened both steps: step 2 changes only the Terminal Identifier (generated placeholder); part D decision (ba_dev_filter C-07) classes the generated 'different terminal' as an environment value, not a test data defect.<br><br>**Conclusion:** a second real terminal of the merchant<br><br>**Recorded review:** `08d66408`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_pinless_debit/A_Toda_Hora_Global_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040076** (BR69_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-040076.step1.purchase.json`, `TD-TC-040076.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-040076.step2.timeout-reversal.json → Seg 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): Opened both steps: step 2 changes only the Terminal Identifier (generated placeholder); part D decision (ba_dev_filter C-07) classes the generated 'different terminal' as an environment value, not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** a second real terminal of the merchant

</td>
</tr>
</tbody>
</table>
