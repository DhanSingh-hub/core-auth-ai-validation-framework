# Run Set 30-11-2026: Defect Sheet (Accel PINless, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/accel_pinless_debit/test_cases/test_cases.jsonl>) (279 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/accel_pinless_debit/test_data>) (383 files)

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

**Main:** `atl105-full-generated-78ea30b40d`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `accel_pinless_debit:main:20261130-221649-0e3692` (status `finalized`)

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

**Main:** [Accel_PINless_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/accel_pinless_debit/Accel_PINless_Defect_Demo_Sheet.md>) · easy-read: [Accel_PINless_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/accel_pinless_debit/Accel_PINless_Defect_Sheet_Easy_Read.md>)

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

11-21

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

22-23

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (10 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

11-21

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (2 results)

</td>
<td align="left" valign="top">

22-23

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

9 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 5 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `accel_pinless_debit@20261130-221649-0e3692`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**64 TCs** (Main)<br>TC-019987 → TD-TC-019987.step1.purchase.json, TD-TC-019987.step2.timeout-reversal.json<br>TC-019988 → TD-TC-019988.step1.purchase.json, TD-TC-019988.step2.timeout-reversal.json<br>TC-019992 → TD-TC-019992.step1.purchase.json, TD-TC-019992.step2.timeout-reversal.json<br>TC-019993 → TD-TC-019993.step1.purchase.json, TD-TC-019993.step2.timeout-reversal.json, TD-TC-019993.step3.timeout-reversal.json<br>TC-019994 → TD-TC-019994.step1.purchase.json, TD-TC-019994.step2.timeout-reversal.json<br>TC-019995 → TD-TC-019995.step1.purchase.json, TD-TC-019995.step2.timeout-reversal.json<br>TC-019996 → TD-TC-019996.step1.purchase.json, TD-TC-019996.step2.timeout-reversal.json<br>TC-019997 → TD-TC-019997.step1.purchase.json, TD-TC-019997.step2.timeout-reversal.json, TD-TC-019997.step3.timeout-reversal.json, TD-TC-019997.step4.timeout-reversal.json<br>TC-020019 → TD-TC-020019.step1.purchase.json, TD-TC-020019.step2.timeout-reversal.json<br>TC-020020 → TD-TC-020020.step1.purchase.json, TD-TC-020020.step2.timeout-reversal.json<br>TC-020025 → TD-TC-020025.step1.purchase.json, TD-TC-020025.step2.timeout-reversal.json<br>TC-020026 → TD-TC-020026.step1.purchase.json, TD-TC-020026.step2.timeout-reversal.json, TD-TC-020026.step3.timeout-reversal.json<br>TC-020027 → TD-TC-020027.step1.purchase.json, TD-TC-020027.step2.timeout-reversal.json<br>TC-020028 → TD-TC-020028.step1.purchase.json, TD-TC-020028.step2.timeout-reversal.json<br>TC-020029 → TD-TC-020029.step1.purchase.json, TD-TC-020029.step2.timeout-reversal.json<br>TC-020030 → TD-TC-020030.step1.purchase.json, TD-TC-020030.step2.timeout-reversal.json, TD-TC-020030.step3.timeout-reversal.json, TD-TC-020030.step4.timeout-reversal.json<br>TC-020049 → TD-TC-020049.step1.purchase.json, TD-TC-020049.step2.timeout-reversal.json<br>TC-020050 → TD-TC-020050.step1.purchase.json, TD-TC-020050.step2.timeout-reversal.json<br>TC-020054 → TD-TC-020054.step1.purchase.json, TD-TC-020054.step2.timeout-reversal.json<br>TC-020055 → TD-TC-020055.step1.purchase.json, TD-TC-020055.step2.timeout-reversal.json, TD-TC-020055.step3.timeout-reversal.json<br>TC-020056 → TD-TC-020056.step1.purchase.json, TD-TC-020056.step2.timeout-reversal.json<br>TC-020057 → TD-TC-020057.step1.purchase.json, TD-TC-020057.step2.timeout-reversal.json<br>TC-020058 → TD-TC-020058.step1.purchase.json, TD-TC-020058.step2.timeout-reversal.json<br>TC-020059 → TD-TC-020059.step1.purchase.json, TD-TC-020059.step2.timeout-reversal.json, TD-TC-020059.step3.timeout-reversal.json, TD-TC-020059.step4.timeout-reversal.json<br>TC-020086 → TD-TC-020086.step1.purchase.json, TD-TC-020086.step2.timeout-reversal.json<br>TC-020087 → TD-TC-020087.step1.purchase.json, TD-TC-020087.step2.timeout-reversal.json<br>TC-020091 → TD-TC-020091.step1.purchase.json, TD-TC-020091.step2.timeout-reversal.json<br>TC-020092 → TD-TC-020092.step1.purchase.json, TD-TC-020092.step2.timeout-reversal.json, TD-TC-020092.step3.timeout-reversal.json<br>TC-020093 → TD-TC-020093.step1.purchase.json, TD-TC-020093.step2.timeout-reversal.json<br>TC-020094 → TD-TC-020094.step1.purchase.json, TD-TC-020094.step2.timeout-reversal.json<br>TC-020095 → TD-TC-020095.step1.purchase.json, TD-TC-020095.step2.timeout-reversal.json<br>TC-020096 → TD-TC-020096.step1.purchase.json, TD-TC-020096.step2.timeout-reversal.json, TD-TC-020096.step3.timeout-reversal.json, TD-TC-020096.step4.timeout-reversal.json<br>TC-020114 → TD-TC-020114.step1.purchase.json, TD-TC-020114.step2.timeout-reversal.json<br>TC-020115 → TD-TC-020115.step1.purchase.json, TD-TC-020115.step2.timeout-reversal.json<br>TC-020119 → TD-TC-020119.step1.purchase.json, TD-TC-020119.step2.timeout-reversal.json<br>TC-020120 → TD-TC-020120.step1.purchase.json, TD-TC-020120.step2.timeout-reversal.json, TD-TC-020120.step3.timeout-reversal.json<br>TC-020121 → TD-TC-020121.step1.purchase.json, TD-TC-020121.step2.timeout-reversal.json<br>TC-020122 → TD-TC-020122.step1.purchase.json, TD-TC-020122.step2.timeout-reversal.json<br>TC-020123 → TD-TC-020123.step1.purchase.json, TD-TC-020123.step2.timeout-reversal.json<br>TC-020124 → TD-TC-020124.step1.purchase.json, TD-TC-020124.step2.timeout-reversal.json, TD-TC-020124.step3.timeout-reversal.json, TD-TC-020124.step4.timeout-reversal.json<br>TC-020142 → TD-TC-020142.step1.purchase.json, TD-TC-020142.step2.timeout-reversal.json<br>TC-020143 → TD-TC-020143.step1.purchase.json, TD-TC-020143.step2.timeout-reversal.json<br>TC-020147 → TD-TC-020147.step1.purchase.json, TD-TC-020147.step2.timeout-reversal.json<br>TC-020148 → TD-TC-020148.step1.purchase.json, TD-TC-020148.step2.timeout-reversal.json, TD-TC-020148.step3.timeout-reversal.json<br>TC-020149 → TD-TC-020149.step1.purchase.json, TD-TC-020149.step2.timeout-reversal.json<br>TC-020150 → TD-TC-020150.step1.purchase.json, TD-TC-020150.step2.timeout-reversal.json<br>TC-020151 → TD-TC-020151.step1.purchase.json, TD-TC-020151.step2.timeout-reversal.json<br>TC-020152 → TD-TC-020152.step1.purchase.json, TD-TC-020152.step2.timeout-reversal.json, TD-TC-020152.step3.timeout-reversal.json, TD-TC-020152.step4.timeout-reversal.json<br>TC-020170 → TD-TC-020170.step1.purchase.json, TD-TC-020170.step2.timeout-reversal.json<br>TC-020171 → TD-TC-020171.step1.purchase.json, TD-TC-020171.step2.timeout-reversal.json<br>TC-020174 → TD-TC-020174.step1.purchase.json, TD-TC-020174.step2.timeout-reversal.json<br>TC-020175 → TD-TC-020175.step1.purchase.json, TD-TC-020175.step2.timeout-reversal.json, TD-TC-020175.step3.timeout-reversal.json<br>TC-020176 → TD-TC-020176.step1.purchase.json, TD-TC-020176.step2.timeout-reversal.json<br>TC-020177 → TD-TC-020177.step1.purchase.json, TD-TC-020177.step2.timeout-reversal.json<br>TC-020178 → TD-TC-020178.step1.purchase.json, TD-TC-020178.step2.timeout-reversal.json<br>TC-020179 → TD-TC-020179.step1.purchase.json, TD-TC-020179.step2.timeout-reversal.json, TD-TC-020179.step3.timeout-reversal.json, TD-TC-020179.step4.timeout-reversal.json<br>TC-020198 → TD-TC-020198.step1.purchase.json, TD-TC-020198.step2.timeout-reversal.json<br>TC-020199 → TD-TC-020199.step1.purchase.json, TD-TC-020199.step2.timeout-reversal.json<br>TC-020203 → TD-TC-020203.step1.purchase.json, TD-TC-020203.step2.timeout-reversal.json<br>TC-020204 → TD-TC-020204.step1.purchase.json, TD-TC-020204.step2.timeout-reversal.json, TD-TC-020204.step3.timeout-reversal.json<br>TC-020205 → TD-TC-020205.step1.purchase.json, TD-TC-020205.step2.timeout-reversal.json<br>TC-020206 → TD-TC-020206.step1.purchase.json, TD-TC-020206.step2.timeout-reversal.json<br>TC-020207 → TD-TC-020207.step1.purchase.json, TD-TC-020207.step2.timeout-reversal.json<br>TC-020208 → TD-TC-020208.step1.purchase.json, TD-TC-020208.step2.timeout-reversal.json, TD-TC-020208.step3.timeout-reversal.json, TD-TC-020208.step4.timeout-reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '0132' (January 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3201'; the file repeats '0132', which read as YYMM is month '32' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 3201 (YYMM of the original's expiry)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/accel_pinless_debit/Accel_PINless_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019987** (BR20_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-019987.step1.purchase.json`, `TD-TC-019987.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-019987.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5567696761891521`**<br>• **Card Discretionary Block Data** = **`0132`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`199871`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-019987.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5567696761891521`**<br>• **Card Discretionary Block Data** = **`0132`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '0132' (January 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3201'; the file repeats '0132', which read as YYMM is month '32' - not a valid month. ❌<br>• **Actual** = `0132` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `3201` - the expiry as YYMM (the original's MMYY `0132` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 3201 (YYMM of the original's expiry)<br><br>**Check by hand:** step 2, [TD-TC-019987.step2.timeout-reversal.json line 15](<../../../../30_11_11_full_run/accel_pinless_debit/test_data/TD-TC-019987.step2.timeout-reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**20 TCs** (Main)<br>TC-020005 → TD-TC-020005.json<br>TC-020036 → TD-TC-020036.json<br>TC-020064 → TD-TC-020064.json<br>TC-020069 → TD-TC-020069.json<br>TC-020071 → TD-TC-020071.json<br>TC-020073 → TD-TC-020073.json<br>TC-020101 → TD-TC-020101.json<br>TC-020129 → TD-TC-020129.json<br>TC-020157 → TD-TC-020157.json<br>TC-020184 → TD-TC-020184.json<br>TC-020213 → TD-TC-020213.json<br>TC-020218 → TD-TC-020218.json<br>TC-020222 → TD-TC-020222.json<br>TC-020225 → TD-TC-020225.json<br>TC-020228 → TD-TC-020228.json<br>TC-020231 → TD-TC-020231.json<br>TC-020234 → TD-TC-020234.json<br>TC-020237 → TD-TC-020237.json<br>TC-020240 → TD-TC-020240.json<br>TC-020280 → TD-TC-020280.json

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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/accel_pinless_debit/Accel_PINless_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020005** (BR20_TS1_TC33)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** Response / oracle check: Purchase/Capture → declined (issuer decline)<br>**File:** `TD-TC-020005.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ❌<br>• **Account Number** = **`5128362933502478`**<br>• **Card Discretionary Block Data** = **`290220158236171`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`200051`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** '0001' has Card Type '001', not 020 (Credit). ❌<br>• **Actual** = `0001` ❌<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** a Card Type for this PINless debit card (other tests of the run send 020)<br><br>**Check by hand:** step 1, [TD-TC-020005.json line 10](<../../../../30_11_11_full_run/accel_pinless_debit/test_data/TD-TC-020005.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**173 TCs** (Main)<br>TC-019975 → TD-TC-019975.json<br>TC-019976 → TD-TC-019976.json<br>TC-019977 → TD-TC-019977.json<br>TC-019978 → TD-TC-019978.json<br>TC-019979 → TD-TC-019979.json<br>TC-019980 → TD-TC-019980.json<br>TC-019981 → TD-TC-019981.json<br>TC-019982 → TD-TC-019982.json<br>TC-019983 → TD-TC-019983.json<br>TC-019984 → TD-TC-019984.json<br>TC-019985 → TD-TC-019985.json<br>TC-019986 → TD-TC-019986.json<br>TC-019989 → TD-TC-019989.json<br>TC-019990 → TD-TC-019990.json<br>TC-019991 → TD-TC-019991.json<br>TC-019999 → TD-TC-019999.json<br>TC-020000 → TD-TC-020000.json<br>TC-020001 → TD-TC-020001.json<br>TC-020002 → TD-TC-020002.json<br>TC-020003 → TD-TC-020003.json<br>TC-020004 → TD-TC-020004.json<br>TC-020006 → TD-TC-020006.json<br>TC-020007 → TD-TC-020007.json<br>TC-020008 → TD-TC-020008.json<br>TC-020009 → TD-TC-020009.json<br>TC-020010 → TD-TC-020010.json<br>TC-020011 → TD-TC-020011.json<br>TC-020012 → TD-TC-020012.json<br>TC-020013 → TD-TC-020013.json<br>TC-020014 → TD-TC-020014.json<br>TC-020015 → TD-TC-020015.json<br>TC-020016 → TD-TC-020016.json<br>TC-020017 → TD-TC-020017.json<br>TC-020018 → TD-TC-020018.json<br>TC-020021 → TD-TC-020021.json<br>TC-020022 → TD-TC-020022.json<br>TC-020023 → TD-TC-020023.json<br>TC-020024 → TD-TC-020024.json<br>TC-020032 → TD-TC-020032.json<br>TC-020033 → TD-TC-020033.json<br>TC-020034 → TD-TC-020034.json<br>TC-020035 → TD-TC-020035.json<br>TC-020037 → TD-TC-020037.json<br>TC-020038 → TD-TC-020038.json<br>TC-020040 → TD-TC-020040.json<br>TC-020041 → TD-TC-020041.json<br>TC-020042 → TD-TC-020042.json<br>TC-020043 → TD-TC-020043.json<br>TC-020045 → TD-TC-020045.json<br>TC-020046 → TD-TC-020046.json<br>TC-020047 → TD-TC-020047.json<br>TC-020048 → TD-TC-020048.json<br>TC-020051 → TD-TC-020051.json<br>TC-020053 → TD-TC-020053.json<br>TC-020061 → TD-TC-020061.json<br>TC-020062 → TD-TC-020062.json<br>TC-020063 → TD-TC-020063.json<br>TC-020066 → TD-TC-020066.json<br>TC-020067 → TD-TC-020067.json<br>TC-020068 → TD-TC-020068.json<br>TC-020070 → TD-TC-020070.json<br>TC-020072 → TD-TC-020072.json<br>TC-020074 → TD-TC-020074.json<br>TC-020075 → TD-TC-020075.json<br>TC-020077 → TD-TC-020077.json<br>TC-020078 → TD-TC-020078.json<br>TC-020079 → TD-TC-020079.json<br>TC-020080 → TD-TC-020080.json<br>TC-020082 → TD-TC-020082.json<br>TC-020083 → TD-TC-020083.json<br>TC-020084 → TD-TC-020084.json<br>TC-020085 → TD-TC-020085.json<br>TC-020088 → TD-TC-020088.json<br>TC-020090 → TD-TC-020090.json<br>TC-020098 → TD-TC-020098.json<br>TC-020099 → TD-TC-020099.json<br>TC-020100 → TD-TC-020100.json<br>TC-020103 → TD-TC-020103.json<br>TC-020105 → TD-TC-020105.json<br>TC-020106 → TD-TC-020106.json<br>TC-020107 → TD-TC-020107.json<br>TC-020108 → TD-TC-020108.json<br>TC-020110 → TD-TC-020110.json<br>TC-020111 → TD-TC-020111.json<br>TC-020112 → TD-TC-020112.json<br>TC-020113 → TD-TC-020113.json<br>TC-020116 → TD-TC-020116.json<br>TC-020118 → TD-TC-020118.json<br>TC-020126 → TD-TC-020126.json<br>TC-020127 → TD-TC-020127.json<br>TC-020128 → TD-TC-020128.json<br>TC-020131 → TD-TC-020131.json<br>TC-020133 → TD-TC-020133.json<br>TC-020134 → TD-TC-020134.json<br>TC-020135 → TD-TC-020135.json<br>TC-020136 → TD-TC-020136.json<br>TC-020138 → TD-TC-020138.json<br>TC-020139 → TD-TC-020139.json<br>TC-020140 → TD-TC-020140.json<br>TC-020141 → TD-TC-020141.json<br>TC-020144 → TD-TC-020144.json<br>TC-020146 → TD-TC-020146.json<br>TC-020154 → TD-TC-020154.json<br>TC-020155 → TD-TC-020155.json<br>TC-020156 → TD-TC-020156.json<br>TC-020159 → TD-TC-020159.json<br>TC-020161 → TD-TC-020161.json<br>TC-020162 → TD-TC-020162.json<br>TC-020163 → TD-TC-020163.json<br>TC-020164 → TD-TC-020164.json<br>TC-020166 → TD-TC-020166.json<br>TC-020167 → TD-TC-020167.json<br>TC-020168 → TD-TC-020168.json<br>TC-020169 → TD-TC-020169.json<br>TC-020172 → TD-TC-020172.json<br>TC-020173 → TD-TC-020173.json<br>TC-020181 → TD-TC-020181.json<br>TC-020182 → TD-TC-020182.json<br>TC-020186 → TD-TC-020186.json<br>TC-020187 → TD-TC-020187.json<br>TC-020189 → TD-TC-020189.json<br>TC-020190 → TD-TC-020190.json<br>TC-020191 → TD-TC-020191.json<br>TC-020192 → TD-TC-020192.json<br>TC-020194 → TD-TC-020194.json<br>TC-020195 → TD-TC-020195.json<br>TC-020196 → TD-TC-020196.json<br>TC-020197 → TD-TC-020197.json<br>TC-020200 → TD-TC-020200.json<br>TC-020202 → TD-TC-020202.json<br>TC-020210 → TD-TC-020210.json<br>TC-020211 → TD-TC-020211.json<br>TC-020212 → TD-TC-020212.json<br>TC-020215 → TD-TC-020215.json<br>TC-020217 → TD-TC-020217.json<br>TC-020219 → TD-TC-020219.json<br>TC-020221 → TD-TC-020221.json<br>TC-020223 → TD-TC-020223.json<br>TC-020226 → TD-TC-020226.json<br>TC-020229 → TD-TC-020229.json<br>TC-020232 → TD-TC-020232.json<br>TC-020235 → TD-TC-020235.json<br>TC-020238 → TD-TC-020238.json<br>TC-020241 → TD-TC-020241.json<br>TC-020242 → TD-TC-020242.json<br>TC-020243 → TD-TC-020243.json<br>TC-020244 → TD-TC-020244.json<br>TC-020245 → TD-TC-020245.json<br>TC-020246 → TD-TC-020246.json<br>TC-020247 → TD-TC-020247.json<br>TC-020248 → TD-TC-020248.json<br>TC-020249 → TD-TC-020249.json<br>TC-020250 → TD-TC-020250.json<br>TC-020251 → TD-TC-020251.json<br>TC-020252 → TD-TC-020252.json<br>TC-020253 → TD-TC-020253.json<br>TC-020254 → TD-TC-020254.json<br>TC-020255 → TD-TC-020255.json<br>TC-020256 → TD-TC-020256.json<br>TC-020257 → TD-TC-020257.json<br>TC-020258 → TD-TC-020258.json<br>TC-020259 → TD-TC-020259.json<br>TC-020260 → TD-TC-020260.json<br>TC-020261 → TD-TC-020261.json<br>TC-020262 → TD-TC-020262.json<br>TC-020263 → TD-TC-020263.json<br>TC-020264 → TD-TC-020264.json<br>TC-020265 → TD-TC-020265.json<br>TC-020266 → TD-TC-020266.json<br>TC-020267 → TD-TC-020267.json<br>TC-020268 → TD-TC-020268.json<br>TC-020269 → TD-TC-020269.json<br>TC-020270 → TD-TC-020270.json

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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/accel_pinless_debit/Accel_PINless_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019975** (BR20_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-019975.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ❌<br>• **Account Number** = **`5532405945153473`**<br>• **Card Discretionary Block Data** = **`27112010510471945712`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`199751`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** '0001' has Card Type '001', not 020 (Credit). ❌<br>• **Actual** = `0001` ❌<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** a debit/credit Card Type for this PINless debit card, not the fleet type<br><br>**Check by hand:** step 1, [TD-TC-019975.json line 10](<../../../../30_11_11_full_run/accel_pinless_debit/test_data/TD-TC-019975.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**6 TCs** (Main)<br>TC-020170 → TD-TC-020170.step1.purchase.json, TD-TC-020170.step2.timeout-reversal.json<br>TC-020171 → TD-TC-020171.step1.purchase.json, TD-TC-020171.step2.timeout-reversal.json<br>TC-020175 → TD-TC-020175.step1.purchase.json, TD-TC-020175.step2.timeout-reversal.json, TD-TC-020175.step3.timeout-reversal.json<br>TC-020176 → TD-TC-020176.step1.purchase.json, TD-TC-020176.step2.timeout-reversal.json<br>TC-020184 → TD-TC-020184.json<br>TC-020237 → TD-TC-020237.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/accel_pinless_debit/Accel_PINless_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020170** (BR20_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-020170.step1.purchase.json`, `TD-TC-020170.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-020170.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5532829851319804`**<br>• **Card Discretionary Block Data** = **`1228`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`201701`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-020170.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5532829851319804`**<br>• **Card Discretionary Block Data** = **`1228`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-020170.step1.purchase.json line 27](<../../../../30_11_11_full_run/accel_pinless_debit/test_data/TD-TC-020170.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**54 TCs** (Main)<br>TC-019988 → TD-TC-019988.step1.purchase.json, TD-TC-019988.step2.timeout-reversal.json<br>TC-019992 → TD-TC-019992.step1.purchase.json, TD-TC-019992.step2.timeout-reversal.json<br>TC-019993 → TD-TC-019993.step1.purchase.json, TD-TC-019993.step2.timeout-reversal.json, TD-TC-019993.step3.timeout-reversal.json<br>TC-019994 → TD-TC-019994.step1.purchase.json, TD-TC-019994.step2.timeout-reversal.json<br>TC-019995 → TD-TC-019995.step1.purchase.json, TD-TC-019995.step2.timeout-reversal.json<br>TC-019996 → TD-TC-019996.step1.purchase.json, TD-TC-019996.step2.timeout-reversal.json<br>TC-019997 → TD-TC-019997.step1.purchase.json, TD-TC-019997.step2.timeout-reversal.json, TD-TC-019997.step3.timeout-reversal.json, TD-TC-019997.step4.timeout-reversal.json<br>TC-019998 → TD-TC-019998.step1.purchase.json, TD-TC-019998.step2.totals.json<br>TC-020019 → TD-TC-020019.step1.purchase.json, TD-TC-020019.step2.timeout-reversal.json<br>TC-020020 → TD-TC-020020.step1.purchase.json, TD-TC-020020.step2.timeout-reversal.json<br>TC-020025 → TD-TC-020025.step1.purchase.json, TD-TC-020025.step2.timeout-reversal.json<br>TC-020026 → TD-TC-020026.step1.purchase.json, TD-TC-020026.step2.timeout-reversal.json, TD-TC-020026.step3.timeout-reversal.json<br>TC-020027 → TD-TC-020027.step1.purchase.json, TD-TC-020027.step2.timeout-reversal.json<br>TC-020028 → TD-TC-020028.step1.purchase.json, TD-TC-020028.step2.timeout-reversal.json<br>TC-020029 → TD-TC-020029.step1.purchase.json, TD-TC-020029.step2.timeout-reversal.json<br>TC-020030 → TD-TC-020030.step1.purchase.json, TD-TC-020030.step2.timeout-reversal.json, TD-TC-020030.step3.timeout-reversal.json, TD-TC-020030.step4.timeout-reversal.json<br>TC-020031 → TD-TC-020031.step1.purchase.json, TD-TC-020031.step2.totals.json<br>TC-020049 → TD-TC-020049.step1.purchase.json, TD-TC-020049.step2.timeout-reversal.json<br>TC-020050 → TD-TC-020050.step1.purchase.json, TD-TC-020050.step2.timeout-reversal.json<br>TC-020054 → TD-TC-020054.step1.purchase.json, TD-TC-020054.step2.timeout-reversal.json<br>TC-020055 → TD-TC-020055.step1.purchase.json, TD-TC-020055.step2.timeout-reversal.json, TD-TC-020055.step3.timeout-reversal.json<br>TC-020056 → TD-TC-020056.step1.purchase.json, TD-TC-020056.step2.timeout-reversal.json<br>TC-020057 → TD-TC-020057.step1.purchase.json, TD-TC-020057.step2.timeout-reversal.json<br>TC-020058 → TD-TC-020058.step1.purchase.json, TD-TC-020058.step2.timeout-reversal.json<br>TC-020059 → TD-TC-020059.step1.purchase.json, TD-TC-020059.step2.timeout-reversal.json, TD-TC-020059.step3.timeout-reversal.json, TD-TC-020059.step4.timeout-reversal.json<br>TC-020060 → TD-TC-020060.step1.purchase.json, TD-TC-020060.step2.totals.json<br>TC-020086 → TD-TC-020086.step1.purchase.json, TD-TC-020086.step2.timeout-reversal.json<br>TC-020087 → TD-TC-020087.step1.purchase.json, TD-TC-020087.step2.timeout-reversal.json<br>TC-020091 → TD-TC-020091.step1.purchase.json, TD-TC-020091.step2.timeout-reversal.json<br>TC-020092 → TD-TC-020092.step1.purchase.json, TD-TC-020092.step2.timeout-reversal.json, TD-TC-020092.step3.timeout-reversal.json<br>TC-020093 → TD-TC-020093.step1.purchase.json, TD-TC-020093.step2.timeout-reversal.json<br>TC-020094 → TD-TC-020094.step1.purchase.json, TD-TC-020094.step2.timeout-reversal.json<br>TC-020095 → TD-TC-020095.step1.purchase.json, TD-TC-020095.step2.timeout-reversal.json<br>TC-020096 → TD-TC-020096.step1.purchase.json, TD-TC-020096.step2.timeout-reversal.json, TD-TC-020096.step3.timeout-reversal.json, TD-TC-020096.step4.timeout-reversal.json<br>TC-020097 → TD-TC-020097.step1.purchase.json, TD-TC-020097.step2.totals.json<br>TC-020198 → TD-TC-020198.step1.purchase.json, TD-TC-020198.step2.timeout-reversal.json<br>TC-020199 → TD-TC-020199.step1.purchase.json, TD-TC-020199.step2.timeout-reversal.json<br>TC-020203 → TD-TC-020203.step1.purchase.json, TD-TC-020203.step2.timeout-reversal.json<br>TC-020204 → TD-TC-020204.step1.purchase.json, TD-TC-020204.step2.timeout-reversal.json, TD-TC-020204.step3.timeout-reversal.json<br>TC-020205 → TD-TC-020205.step1.purchase.json, TD-TC-020205.step2.timeout-reversal.json<br>TC-020206 → TD-TC-020206.step1.purchase.json, TD-TC-020206.step2.timeout-reversal.json<br>TC-020207 → TD-TC-020207.step1.purchase.json, TD-TC-020207.step2.timeout-reversal.json<br>TC-020208 → TD-TC-020208.step1.purchase.json, TD-TC-020208.step2.timeout-reversal.json, TD-TC-020208.step3.timeout-reversal.json, TD-TC-020208.step4.timeout-reversal.json<br>TC-020209 → TD-TC-020209.step1.purchase.json, TD-TC-020209.step2.totals.json<br>TC-020216 → TD-TC-020216.step1.return.json, TD-TC-020216.step2.totals.json<br>TC-020220 → TD-TC-020220.step1.return.json, TD-TC-020220.step2.totals.json<br>TC-020224 → TD-TC-020224.step1.return.json, TD-TC-020224.step2.totals.json<br>TC-020227 → TD-TC-020227.step1.return.json, TD-TC-020227.step2.totals.json<br>TC-020239 → TD-TC-020239.step1.return.json, TD-TC-020239.step2.totals.json<br>TC-020271 → TD-TC-020271.json<br>TC-020272 → TD-TC-020272.json<br>TC-020273 → TD-TC-020273.json<br>TC-020276 → TD-TC-020276.json<br>TC-020277 → TD-TC-020277.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card read from the chip or stripe, but the card data is only an MMYY expiry)<br>`D-13`

</td>
<td align="left" valign="top">

**Card read from the chip or stripe, but the card data is only an MMYY expiry.**<br><br>**What the checker reports:** '0832' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-019987.<br><br>**Fix:** A value that meets: AN, variable length 51.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=79>)<br>
**ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=80>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/accel_pinless_debit/Accel_PINless_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019988** (BR20_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-019988.step1.purchase.json`, `TD-TC-019988.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-019988.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5568486212406288`**<br>• **Card Discretionary Block Data** = **`0832`** ⚠️<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`199881`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-019988.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5568486212406288`**<br>• **Card Discretionary Block Data** = **`0832`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`199881`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0832' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. ⚠️<br>• **Actual** = `0832` ⚠️<br>• **Expected** = `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.<br><br>**Corrected version.** A value that meets: AN, variable length 51.<br><br>**Check by hand:** step 1, [TD-TC-019988.step1.purchase.json line 15](<../../../../30_11_11_full_run/accel_pinless_debit/test_data/TD-TC-019988.step1.purchase.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**21 TCs** (Main)<br>TC-020159 → TD-TC-020159.json<br>TC-020161 → TD-TC-020161.json<br>TC-020162 → TD-TC-020162.json<br>TC-020163 → TD-TC-020163.json<br>TC-020164 → TD-TC-020164.json<br>TC-020166 → TD-TC-020166.json<br>TC-020167 → TD-TC-020167.json<br>TC-020168 → TD-TC-020168.json<br>TC-020169 → TD-TC-020169.json<br>TC-020172 → TD-TC-020172.json<br>TC-020173 → TD-TC-020173.json<br>TC-020174 → TD-TC-020174.step1.purchase.json, TD-TC-020174.step2.timeout-reversal.json<br>TC-020177 → TD-TC-020177.step1.purchase.json, TD-TC-020177.step2.timeout-reversal.json<br>TC-020178 → TD-TC-020178.step1.purchase.json, TD-TC-020178.step2.timeout-reversal.json<br>TC-020179 → TD-TC-020179.step1.purchase.json, TD-TC-020179.step2.timeout-reversal.json, TD-TC-020179.step3.timeout-reversal.json, TD-TC-020179.step4.timeout-reversal.json<br>TC-020180 → TD-TC-020180.step1.purchase.json, TD-TC-020180.step2.totals.json<br>TC-020181 → TD-TC-020181.json<br>TC-020182 → TD-TC-020182.json<br>TC-020186 → TD-TC-020186.json<br>TC-020235 → TD-TC-020235.json<br>TC-020236 → TD-TC-020236.step1.return.json, TD-TC-020236.step2.totals.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/accel_pinless_debit/Accel_PINless_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020159** (BR20_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-020159.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5533411458664186`**<br>• **Card Discretionary Block Data** = **`0931`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`201591`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-020159.json line 58](<../../../../30_11_11_full_run/accel_pinless_debit/test_data/TD-TC-020159.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-020070 → TD-TC-020070.json<br>TC-020072 → TD-TC-020072.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/accel_pinless_debit/Accel_PINless_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020070** (BR20_TS3_TC29)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-020070.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5569955783211284`**<br>• **Card Discretionary Block Data** = **`3111`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`200701`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a reversal. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-020070.json line 23](<../../../../30_11_11_full_run/accel_pinless_debit/test_data/TD-TC-020070.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**67 TCs** (Main)<br>TC-019992 → TD-TC-019992.step1.purchase.json, TD-TC-019992.step2.timeout-reversal.json<br>TC-019993 → TD-TC-019993.step1.purchase.json, TD-TC-019993.step2.timeout-reversal.json, TD-TC-019993.step3.timeout-reversal.json<br>TC-019995 → TD-TC-019995.step1.purchase.json, TD-TC-019995.step2.timeout-reversal.json<br>TC-019996 → TD-TC-019996.step1.purchase.json, TD-TC-019996.step2.timeout-reversal.json<br>TC-019997 → TD-TC-019997.step1.purchase.json, TD-TC-019997.step2.timeout-reversal.json, TD-TC-019997.step3.timeout-reversal.json, TD-TC-019997.step4.timeout-reversal.json<br>TC-020025 → TD-TC-020025.step1.purchase.json, TD-TC-020025.step2.timeout-reversal.json<br>TC-020026 → TD-TC-020026.step1.purchase.json, TD-TC-020026.step2.timeout-reversal.json, TD-TC-020026.step3.timeout-reversal.json<br>TC-020028 → TD-TC-020028.step1.purchase.json, TD-TC-020028.step2.timeout-reversal.json<br>TC-020029 → TD-TC-020029.step1.purchase.json, TD-TC-020029.step2.timeout-reversal.json<br>TC-020030 → TD-TC-020030.step1.purchase.json, TD-TC-020030.step2.timeout-reversal.json, TD-TC-020030.step3.timeout-reversal.json, TD-TC-020030.step4.timeout-reversal.json<br>TC-020054 → TD-TC-020054.step1.purchase.json, TD-TC-020054.step2.timeout-reversal.json<br>TC-020055 → TD-TC-020055.step1.purchase.json, TD-TC-020055.step2.timeout-reversal.json, TD-TC-020055.step3.timeout-reversal.json<br>TC-020057 → TD-TC-020057.step1.purchase.json, TD-TC-020057.step2.timeout-reversal.json<br>TC-020058 → TD-TC-020058.step1.purchase.json, TD-TC-020058.step2.timeout-reversal.json<br>TC-020059 → TD-TC-020059.step1.purchase.json, TD-TC-020059.step2.timeout-reversal.json, TD-TC-020059.step3.timeout-reversal.json, TD-TC-020059.step4.timeout-reversal.json<br>TC-020072 → TD-TC-020072.json<br>TC-020074 → TD-TC-020074.json<br>TC-020091 → TD-TC-020091.step1.purchase.json, TD-TC-020091.step2.timeout-reversal.json<br>TC-020092 → TD-TC-020092.step1.purchase.json, TD-TC-020092.step2.timeout-reversal.json, TD-TC-020092.step3.timeout-reversal.json<br>TC-020094 → TD-TC-020094.step1.purchase.json, TD-TC-020094.step2.timeout-reversal.json<br>TC-020095 → TD-TC-020095.step1.purchase.json, TD-TC-020095.step2.timeout-reversal.json<br>TC-020096 → TD-TC-020096.step1.purchase.json, TD-TC-020096.step2.timeout-reversal.json, TD-TC-020096.step3.timeout-reversal.json, TD-TC-020096.step4.timeout-reversal.json<br>TC-020119 → TD-TC-020119.step1.purchase.json, TD-TC-020119.step2.timeout-reversal.json<br>TC-020120 → TD-TC-020120.step1.purchase.json, TD-TC-020120.step2.timeout-reversal.json, TD-TC-020120.step3.timeout-reversal.json<br>TC-020122 → TD-TC-020122.step1.purchase.json, TD-TC-020122.step2.timeout-reversal.json<br>TC-020123 → TD-TC-020123.step1.purchase.json, TD-TC-020123.step2.timeout-reversal.json<br>TC-020124 → TD-TC-020124.step1.purchase.json, TD-TC-020124.step2.timeout-reversal.json, TD-TC-020124.step3.timeout-reversal.json, TD-TC-020124.step4.timeout-reversal.json<br>TC-020147 → TD-TC-020147.step1.purchase.json, TD-TC-020147.step2.timeout-reversal.json<br>TC-020148 → TD-TC-020148.step1.purchase.json, TD-TC-020148.step2.timeout-reversal.json, TD-TC-020148.step3.timeout-reversal.json<br>TC-020150 → TD-TC-020150.step1.purchase.json, TD-TC-020150.step2.timeout-reversal.json<br>TC-020151 → TD-TC-020151.step1.purchase.json, TD-TC-020151.step2.timeout-reversal.json<br>TC-020152 → TD-TC-020152.step1.purchase.json, TD-TC-020152.step2.timeout-reversal.json, TD-TC-020152.step3.timeout-reversal.json, TD-TC-020152.step4.timeout-reversal.json<br>TC-020174 → TD-TC-020174.step1.purchase.json, TD-TC-020174.step2.timeout-reversal.json<br>TC-020175 → TD-TC-020175.step1.purchase.json, TD-TC-020175.step2.timeout-reversal.json, TD-TC-020175.step3.timeout-reversal.json<br>TC-020177 → TD-TC-020177.step1.purchase.json, TD-TC-020177.step2.timeout-reversal.json<br>TC-020178 → TD-TC-020178.step1.purchase.json, TD-TC-020178.step2.timeout-reversal.json<br>TC-020179 → TD-TC-020179.step1.purchase.json, TD-TC-020179.step2.timeout-reversal.json, TD-TC-020179.step3.timeout-reversal.json, TD-TC-020179.step4.timeout-reversal.json<br>TC-020203 → TD-TC-020203.step1.purchase.json, TD-TC-020203.step2.timeout-reversal.json<br>TC-020204 → TD-TC-020204.step1.purchase.json, TD-TC-020204.step2.timeout-reversal.json, TD-TC-020204.step3.timeout-reversal.json<br>TC-020206 → TD-TC-020206.step1.purchase.json, TD-TC-020206.step2.timeout-reversal.json<br>TC-020207 → TD-TC-020207.step1.purchase.json, TD-TC-020207.step2.timeout-reversal.json<br>TC-020208 → TD-TC-020208.step1.purchase.json, TD-TC-020208.step2.timeout-reversal.json, TD-TC-020208.step3.timeout-reversal.json, TD-TC-020208.step4.timeout-reversal.json<br>TC-020215 → TD-TC-020215.json<br>TC-020216 → TD-TC-020216.step1.return.json, TD-TC-020216.step2.totals.json<br>TC-020217 → TD-TC-020217.json<br>TC-020219 → TD-TC-020219.json<br>TC-020220 → TD-TC-020220.step1.return.json, TD-TC-020220.step2.totals.json<br>TC-020221 → TD-TC-020221.json<br>TC-020223 → TD-TC-020223.json<br>TC-020224 → TD-TC-020224.step1.return.json, TD-TC-020224.step2.totals.json<br>TC-020226 → TD-TC-020226.json<br>TC-020227 → TD-TC-020227.step1.return.json, TD-TC-020227.step2.totals.json<br>TC-020229 → TD-TC-020229.json<br>TC-020230 → TD-TC-020230.step1.return.json, TD-TC-020230.step2.totals.json<br>TC-020232 → TD-TC-020232.json<br>TC-020233 → TD-TC-020233.step1.return.json, TD-TC-020233.step2.totals.json<br>TC-020235 → TD-TC-020235.json<br>TC-020236 → TD-TC-020236.step1.return.json, TD-TC-020236.step2.totals.json<br>TC-020238 → TD-TC-020238.json<br>TC-020239 → TD-TC-020239.step1.return.json, TD-TC-020239.step2.totals.json<br>TC-020257 → TD-TC-020257.json<br>TC-020258 → TD-TC-020258.json<br>TC-020259 → TD-TC-020259.json<br>TC-020260 → TD-TC-020260.json<br>TC-020261 → TD-TC-020261.json<br>TC-020262 → TD-TC-020262.json<br>TC-020263 → TD-TC-020263.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-020070.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/accel_pinless_debit/Accel_PINless_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019992** (BR20_TS1_TC20)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]"*<br>**Goal:** Valid flow: Purchase/Capture → Time-out Reversal<br>**File:** `TD-TC-019992.step1.purchase.json`, `TD-TC-019992.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-019992.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5567986109535397`**<br>• **Card Discretionary Block Data** = **`1227`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`199921`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-019992.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5567986109535397`**<br>• **Card Discretionary Block Data** = **`1227`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`199921`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 18](<../../../../30_11_11_full_run/accel_pinless_debit/test_cases/test_cases.jsonl#L18>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**31 TCs** (Main)<br>TC-019976 → TD-TC-019976.json<br>TC-019982 → TD-TC-019982.json<br>TC-019983 → TD-TC-019983.json<br>TC-019989 → TD-TC-019989.json<br>TC-020008 → TD-TC-020008.json<br>TC-020014 → TD-TC-020014.json<br>TC-020015 → TD-TC-020015.json<br>TC-020021 → TD-TC-020021.json<br>TC-020038 → TD-TC-020038.json<br>TC-020045 → TD-TC-020045.json<br>TC-020051 → TD-TC-020051.json<br>TC-020075 → TD-TC-020075.json<br>TC-020082 → TD-TC-020082.json<br>TC-020088 → TD-TC-020088.json<br>TC-020103 → TD-TC-020103.json<br>TC-020110 → TD-TC-020110.json<br>TC-020116 → TD-TC-020116.json<br>TC-020131 → TD-TC-020131.json<br>TC-020138 → TD-TC-020138.json<br>TC-020144 → TD-TC-020144.json<br>TC-020159 → TD-TC-020159.json<br>TC-020166 → TD-TC-020166.json<br>TC-020172 → TD-TC-020172.json<br>TC-020187 → TD-TC-020187.json<br>TC-020194 → TD-TC-020194.json<br>TC-020200 → TD-TC-020200.json<br>TC-020271 → TD-TC-020271.json<br>TC-020272 → TD-TC-020272.json<br>TC-020273 → TD-TC-020273.json<br>TC-020276 → TD-TC-020276.json<br>TC-020277 → TD-TC-020277.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/accel_pinless_debit/Accel_PINless_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019976** (BR20_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-019976.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5532405945153473`**<br>• **Card Discretionary Block Data** = **`27112010510471945712`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`199761`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/accel_pinless_debit/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-020280 → TD-TC-020280.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/accel_pinless_debit/Accel_PINless_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020280** (BR20_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-020280.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5568837298550706`**<br>• **Card Discretionary Block Data** = **`30052019022715688312`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`202801`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 279](<../../../../30_11_11_full_run/accel_pinless_debit/test_cases/test_cases.jsonl#L279>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**Main**<br>`TC-020159`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 039 (response).**<br><br>Worklist main A4 (30-11): Opened TD-TC-020159/020161/020162.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `a182f7c5`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/accel_pinless_debit/Accel_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020159** (BR20_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-020159.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 039 (response)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A4 (30-11): Opened TD-TC-020159/020161/020162.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-020161`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 039 (response).**<br><br>Same as TC-020159: Worklist main A4 (30-11): Opened TD-TC-020159/020161/020162.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `8980ef1c`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/accel_pinless_debit/Accel_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020161** (BR20_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-020161.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 039 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-020159: Worklist main A4 (30-11): Opened TD-TC-020159/020161/020162.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-020162`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 039 (response).**<br><br>Same as TC-020159: Worklist main A4 (30-11): Opened TD-TC-020159/020161/020162.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `d54f2f8c`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/accel_pinless_debit/Accel_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020162** (BR20_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-020162.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 039 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-020159: Worklist main A4 (30-11): Opened TD-TC-020159/020161/020162.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-020159`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 045 (response).**<br><br>Worklist main A5 (30-11): Opened TD-TC-020159/020161/020162.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `c06be0ca`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/accel_pinless_debit/Accel_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020159** (BR20_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-020159.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 045 (response)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A5 (30-11): Opened TD-TC-020159/020161/020162.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-020161`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 045 (response).**<br><br>Same as TC-020159: Worklist main A5 (30-11): Opened TD-TC-020159/020161/020162.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `8da13c34`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/accel_pinless_debit/Accel_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020161** (BR20_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-020161.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 045 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-020159: Worklist main A5 (30-11): Opened TD-TC-020159/020161/020162.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-020162`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 045 (response).**<br><br>Same as TC-020159: Worklist main A5 (30-11): Opened TD-TC-020159/020161/020162.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `0df4e277`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/accel_pinless_debit/Accel_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020162** (BR20_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-020162.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 045 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-020159: Worklist main A5 (30-11): Opened TD-TC-020159/020161/020162.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-019987`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '='.**<br><br>Worklist main C3 (30-11): Opened step 1: chip-read purchase whose Card Discretionary Block Data is only an MMYY expiry; per precedent D-13 expiry-only card data on chip/stripe tests is for the SME.<br><br>**Action:** track/chip card data after the field separator<br><br>**Recorded review:** `0ce39971`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-A-RULE-010<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/accel_pinless_debit/Accel_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019987** (BR20_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-019987.step1.purchase.json`, `TD-TC-019987.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-019987.step1.purchase.json → Seg 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0132 (expiry only, EMV contact chip, Table 005 = 051)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): Opened step 1: chip-read purchase whose Card Discretionary Block Data is only an MMYY expiry; per precedent D-13 expiry-only card data on chip/stripe tests is for the SME. ⚠️<br><br>**Step 4: Action.** track/chip card data after the field separator

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-020070`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): Opened TC-020070: several Response Codes accepted with no stated host setup and an open SME question on Purchase Reversal support (precedent C-04 → NEEDS_SME).<br><br>**Action:** one expected Response Code<br><br>**Recorded review:** `1745173f`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/accel_pinless_debit/Accel_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020070** (BR20_TS3_TC29)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-020070.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2 (no host setup stated; open SME question on Purchase Reversal support)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): Opened TC-020070: several Response Codes accepted with no stated host setup and an open SME question on Purchase Reversal support (precedent C-04 → NEEDS_SME). ⚠️<br><br>**Step 4: Action.** one expected Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-020159`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): Opened TD-TC-020159.json: COF entry mode 10 with expiry 0931; no compendium rule fixes the expiry format for stored credentials (S-xx precedent → NEEDS_SME).<br><br>**Action:** expiry format for entry mode 10<br><br>**Recorded review:** `2ffcba57`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/accel_pinless_debit/Accel_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020159** (BR20_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-020159.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-020159.json → Seg 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0931 (Table 005 = 101, COF)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): Opened TD-TC-020159.json: COF entry mode 10 with expiry 0931; no compendium rule fixes the expiry format for stored credentials (S-xx precedent → NEEDS_SME). ⚠️<br><br>**Step 4: Action.** expiry format for entry mode 10

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-020216`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C9 (30-11): Opened both steps: the return gives +count/-amount and ATL105 defines no sign for a negative totals amount; the sidecar declares the totals as awaiting values - SME to confirm the representation.<br><br>**Action:** net -1500 for the CC bucket, sign not defined<br><br>**Recorded review:** `1dde5479`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/accel_pinless_debit/Accel_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020216** (BR20_TS9_TC3)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-020216.step1.return.json`, `TD-TC-020216.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-020216.step2.totals.json → Totals Data Segment`<br><br>**Step 2: What the test data sends / setup.** `CC count 00001, amount 00000000, grand total 00000000 after an approved 1500 Merchandise Return` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): Opened both steps: the return gives +count/-amount and ATL105 defines no sign for a negative totals amount; the sidecar declares the totals as awaiting values - SME to confirm the representation. ⚠️<br><br>**Step 4: Action.** net -1500 for the CC bucket, sign not defined

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-020020 → TD-TC-020020.step1.purchase.json, TD-TC-020020.step2.timeout-reversal.json<br>TC-020050 → TD-TC-020050.step1.purchase.json, TD-TC-020050.step2.timeout-reversal.json<br>TC-020087 → TD-TC-020087.step1.purchase.json, TD-TC-020087.step2.timeout-reversal.json<br>TC-020115 → TD-TC-020115.step1.purchase.json, TD-TC-020115.step2.timeout-reversal.json<br>TC-020143 → TD-TC-020143.step1.purchase.json, TD-TC-020143.step2.timeout-reversal.json<br>TC-020171 → TD-TC-020171.step1.purchase.json, TD-TC-020171.step2.timeout-reversal.json<br>TC-020199 → TD-TC-020199.step1.purchase.json, TD-TC-020199.step2.timeout-reversal.json<br>TC-020279 → TD-TC-020279.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/accel_pinless_debit/Accel_PINless_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020020** (BR20_TS2_TC16)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-020020.step1.purchase.json`, `TD-TC-020020.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-020020.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-020071`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): Opened TC-020071 and its TD; spec-find shows ATL105 2026-3 PDF p.104 (10-27) lists the only POS transactions supported for PINless POS Debit (Purchase, Merchandise Return\Refund, Time-out Reversal), so the 'not supported' premise does rest on ATL105 text.<br><br>**Conclusion:** premise stated in ATL105<br><br>**Recorded review:** `32c7e72a`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/accel_pinless_debit/Accel_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020071** (BR20_TS3_TC30)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Accel PINless POS Debit card (transaction not supported) → declined<br>**File:** `TD-TC-020071.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (Transaction Type C) on a PINless POS Debit card → declined` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): Opened TC-020071 and its TD; spec-find shows ATL105 2026-3 PDF p.104 (10-27) lists the only POS transactions supported for PINless POS Debit (Purchase, Merchandise Return\Refund, Time-out Reversal), so the 'not supported' premise does rest on ATL105 text.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** premise stated in ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-019988`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): Opened both steps: step 2 changes only the Terminal Identifier (generated placeholder); part D decision (ba_dev_filter C-07) classes the generated 'different terminal' as an environment value, not a test data defect.<br><br>**Conclusion:** a second real terminal of the merchant<br><br>**Recorded review:** `bc3dc95e`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/accel_pinless_debit/Accel_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019988** (BR20_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-019988.step1.purchase.json`, `TD-TC-019988.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-019988.step2.timeout-reversal.json → Seg 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): Opened both steps: step 2 changes only the Terminal Identifier (generated placeholder); part D decision (ba_dev_filter C-07) classes the generated 'different terminal' as an environment value, not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** a second real terminal of the merchant

</td>
</tr>
</tbody>
</table>
