# Run Set 30-11-2026: Defect Sheet (Optis (Omaha) Cycle PINless, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/optis_omaha_cycle_pinless_debit/test_cases/test_cases.jsonl>) (279 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/optis_omaha_cycle_pinless_debit/test_data>) (383 files)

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

**Main:** `atl105-full-generated-c017f50f00`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `optis_omaha_cycle_pinless_debit:main:20261130-222538-103368` (status `finalized`)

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

**Main:** [Optis_(Omaha)_Cycle_PINless_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/optis_omaha_cycle_pinless_debit/Optis_(Omaha)_Cycle_PINless_Defect_Demo_Sheet.md>) · easy-read: [Optis_(Omaha)_Cycle_PINless_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/optis_omaha_cycle_pinless_debit/Optis_(Omaha)_Cycle_PINless_Defect_Sheet_Easy_Read.md>)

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

11-27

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

28-29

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

11-27

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (2 results)

</td>
<td align="left" valign="top">

28-29

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

5 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 2 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `optis_omaha_cycle_pinless_debit@20261130-222538-103368`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**63 TCs** (Main)<br>TC-049120 → TD-TC-049120.step1.purchase.json, TD-TC-049120.step2.timeout-reversal.json<br>TC-049124 → TD-TC-049124.step1.purchase.json, TD-TC-049124.step2.timeout-reversal.json<br>TC-049125 → TD-TC-049125.step1.purchase.json, TD-TC-049125.step2.timeout-reversal.json, TD-TC-049125.step3.timeout-reversal.json<br>TC-049126 → TD-TC-049126.step1.purchase.json, TD-TC-049126.step2.timeout-reversal.json<br>TC-049127 → TD-TC-049127.step1.purchase.json, TD-TC-049127.step2.timeout-reversal.json<br>TC-049128 → TD-TC-049128.step1.purchase.json, TD-TC-049128.step2.timeout-reversal.json<br>TC-049129 → TD-TC-049129.step1.purchase.json, TD-TC-049129.step2.timeout-reversal.json, TD-TC-049129.step3.timeout-reversal.json, TD-TC-049129.step4.timeout-reversal.json<br>TC-049151 → TD-TC-049151.step1.purchase.json, TD-TC-049151.step2.timeout-reversal.json<br>TC-049152 → TD-TC-049152.step1.purchase.json, TD-TC-049152.step2.timeout-reversal.json<br>TC-049157 → TD-TC-049157.step1.purchase.json, TD-TC-049157.step2.timeout-reversal.json<br>TC-049158 → TD-TC-049158.step1.purchase.json, TD-TC-049158.step2.timeout-reversal.json, TD-TC-049158.step3.timeout-reversal.json<br>TC-049159 → TD-TC-049159.step1.purchase.json, TD-TC-049159.step2.timeout-reversal.json<br>TC-049160 → TD-TC-049160.step1.purchase.json, TD-TC-049160.step2.timeout-reversal.json<br>TC-049161 → TD-TC-049161.step1.purchase.json, TD-TC-049161.step2.timeout-reversal.json<br>TC-049162 → TD-TC-049162.step1.purchase.json, TD-TC-049162.step2.timeout-reversal.json, TD-TC-049162.step3.timeout-reversal.json, TD-TC-049162.step4.timeout-reversal.json<br>TC-049181 → TD-TC-049181.step1.purchase.json, TD-TC-049181.step2.timeout-reversal.json<br>TC-049182 → TD-TC-049182.step1.purchase.json, TD-TC-049182.step2.timeout-reversal.json<br>TC-049186 → TD-TC-049186.step1.purchase.json, TD-TC-049186.step2.timeout-reversal.json<br>TC-049187 → TD-TC-049187.step1.purchase.json, TD-TC-049187.step2.timeout-reversal.json, TD-TC-049187.step3.timeout-reversal.json<br>TC-049188 → TD-TC-049188.step1.purchase.json, TD-TC-049188.step2.timeout-reversal.json<br>TC-049189 → TD-TC-049189.step1.purchase.json, TD-TC-049189.step2.timeout-reversal.json<br>TC-049190 → TD-TC-049190.step1.purchase.json, TD-TC-049190.step2.timeout-reversal.json<br>TC-049191 → TD-TC-049191.step1.purchase.json, TD-TC-049191.step2.timeout-reversal.json, TD-TC-049191.step3.timeout-reversal.json, TD-TC-049191.step4.timeout-reversal.json<br>TC-049218 → TD-TC-049218.step1.purchase.json, TD-TC-049218.step2.timeout-reversal.json<br>TC-049219 → TD-TC-049219.step1.purchase.json, TD-TC-049219.step2.timeout-reversal.json<br>TC-049223 → TD-TC-049223.step1.purchase.json, TD-TC-049223.step2.timeout-reversal.json<br>TC-049224 → TD-TC-049224.step1.purchase.json, TD-TC-049224.step2.timeout-reversal.json, TD-TC-049224.step3.timeout-reversal.json<br>TC-049225 → TD-TC-049225.step1.purchase.json, TD-TC-049225.step2.timeout-reversal.json<br>TC-049226 → TD-TC-049226.step1.purchase.json, TD-TC-049226.step2.timeout-reversal.json<br>TC-049227 → TD-TC-049227.step1.purchase.json, TD-TC-049227.step2.timeout-reversal.json<br>TC-049228 → TD-TC-049228.step1.purchase.json, TD-TC-049228.step2.timeout-reversal.json, TD-TC-049228.step3.timeout-reversal.json, TD-TC-049228.step4.timeout-reversal.json<br>TC-049246 → TD-TC-049246.step1.purchase.json, TD-TC-049246.step2.timeout-reversal.json<br>TC-049247 → TD-TC-049247.step1.purchase.json, TD-TC-049247.step2.timeout-reversal.json<br>TC-049251 → TD-TC-049251.step1.purchase.json, TD-TC-049251.step2.timeout-reversal.json<br>TC-049252 → TD-TC-049252.step1.purchase.json, TD-TC-049252.step2.timeout-reversal.json, TD-TC-049252.step3.timeout-reversal.json<br>TC-049253 → TD-TC-049253.step1.purchase.json, TD-TC-049253.step2.timeout-reversal.json<br>TC-049254 → TD-TC-049254.step1.purchase.json, TD-TC-049254.step2.timeout-reversal.json<br>TC-049255 → TD-TC-049255.step1.purchase.json, TD-TC-049255.step2.timeout-reversal.json<br>TC-049256 → TD-TC-049256.step1.purchase.json, TD-TC-049256.step2.timeout-reversal.json, TD-TC-049256.step3.timeout-reversal.json, TD-TC-049256.step4.timeout-reversal.json<br>TC-049274 → TD-TC-049274.step1.purchase.json, TD-TC-049274.step2.timeout-reversal.json<br>TC-049275 → TD-TC-049275.step1.purchase.json, TD-TC-049275.step2.timeout-reversal.json<br>TC-049279 → TD-TC-049279.step1.purchase.json, TD-TC-049279.step2.timeout-reversal.json<br>TC-049280 → TD-TC-049280.step1.purchase.json, TD-TC-049280.step2.timeout-reversal.json, TD-TC-049280.step3.timeout-reversal.json<br>TC-049281 → TD-TC-049281.step1.purchase.json, TD-TC-049281.step2.timeout-reversal.json<br>TC-049282 → TD-TC-049282.step1.purchase.json, TD-TC-049282.step2.timeout-reversal.json<br>TC-049283 → TD-TC-049283.step1.purchase.json, TD-TC-049283.step2.timeout-reversal.json<br>TC-049284 → TD-TC-049284.step1.purchase.json, TD-TC-049284.step2.timeout-reversal.json, TD-TC-049284.step3.timeout-reversal.json, TD-TC-049284.step4.timeout-reversal.json<br>TC-049302 → TD-TC-049302.step1.purchase.json, TD-TC-049302.step2.timeout-reversal.json<br>TC-049303 → TD-TC-049303.step1.purchase.json, TD-TC-049303.step2.timeout-reversal.json<br>TC-049306 → TD-TC-049306.step1.purchase.json, TD-TC-049306.step2.timeout-reversal.json<br>TC-049307 → TD-TC-049307.step1.purchase.json, TD-TC-049307.step2.timeout-reversal.json, TD-TC-049307.step3.timeout-reversal.json<br>TC-049308 → TD-TC-049308.step1.purchase.json, TD-TC-049308.step2.timeout-reversal.json<br>TC-049309 → TD-TC-049309.step1.purchase.json, TD-TC-049309.step2.timeout-reversal.json<br>TC-049310 → TD-TC-049310.step1.purchase.json, TD-TC-049310.step2.timeout-reversal.json<br>TC-049311 → TD-TC-049311.step1.purchase.json, TD-TC-049311.step2.timeout-reversal.json, TD-TC-049311.step3.timeout-reversal.json, TD-TC-049311.step4.timeout-reversal.json<br>TC-049330 → TD-TC-049330.step1.purchase.json, TD-TC-049330.step2.timeout-reversal.json<br>TC-049331 → TD-TC-049331.step1.purchase.json, TD-TC-049331.step2.timeout-reversal.json<br>TC-049335 → TD-TC-049335.step1.purchase.json, TD-TC-049335.step2.timeout-reversal.json<br>TC-049336 → TD-TC-049336.step1.purchase.json, TD-TC-049336.step2.timeout-reversal.json, TD-TC-049336.step3.timeout-reversal.json<br>TC-049337 → TD-TC-049337.step1.purchase.json, TD-TC-049337.step2.timeout-reversal.json<br>TC-049338 → TD-TC-049338.step1.purchase.json, TD-TC-049338.step2.timeout-reversal.json<br>TC-049339 → TD-TC-049339.step1.purchase.json, TD-TC-049339.step2.timeout-reversal.json<br>TC-049340 → TD-TC-049340.step1.purchase.json, TD-TC-049340.step2.timeout-reversal.json, TD-TC-049340.step3.timeout-reversal.json, TD-TC-049340.step4.timeout-reversal.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>**What the checker reports:** Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '0630' (June 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3006'; the file repeats '0630', which read as YYMM is month '30' - not a valid month.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-049119.<br><br>**Fix:** A value that meets: Follow-on transaction: expiry as YYMM only (original MMYY 0630 → 3006).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/optis_omaha_cycle_pinless_debit/Optis_(Omaha)_Cycle_PINless_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049120** (BR91_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-049120.step1.purchase.json`, `TD-TC-049120.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-049120.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5567182916551575`**<br>• **Card Discretionary Block Data** = **`0630`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`491201`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-049120.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5567182916551575`**<br>• **Card Discretionary Block Data** = **`0630`** ⚠️<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`491201`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '0630' (June 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3006'; the file repeats '0630', which read as YYMM is month '30' - not a valid month. ⚠️<br>• **Actual** = `0630` ⚠️<br>• **Expected** = `CardDiscretionaryBlockData` = `3006` - the expiry as YYMM (the original's MMYY `0630` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** A value that meets: Follow-on transaction: expiry as YYMM only (original MMYY 0630 → 3006).<br><br>**Check by hand:** step 2, [TD-TC-049120.step2.timeout-reversal.json line 15](<../../../../30_11_11_full_run/optis_omaha_cycle_pinless_debit/test_data/TD-TC-049120.step2.timeout-reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**19 TCs** (Main)<br>TC-049168 → TD-TC-049168.json<br>TC-049196 → TD-TC-049196.json<br>TC-049201 → TD-TC-049201.json<br>TC-049203 → TD-TC-049203.json<br>TC-049205 → TD-TC-049205.json<br>TC-049233 → TD-TC-049233.json<br>TC-049261 → TD-TC-049261.json<br>TC-049289 → TD-TC-049289.json<br>TC-049316 → TD-TC-049316.json<br>TC-049345 → TD-TC-049345.json<br>TC-049350 → TD-TC-049350.json<br>TC-049354 → TD-TC-049354.json<br>TC-049357 → TD-TC-049357.json<br>TC-049360 → TD-TC-049360.json<br>TC-049363 → TD-TC-049363.json<br>TC-049366 → TD-TC-049366.json<br>TC-049369 → TD-TC-049369.json<br>TC-049372 → TD-TC-049372.json<br>TC-049412 → TD-TC-049412.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-049137.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/optis_omaha_cycle_pinless_debit/Optis_(Omaha)_Cycle_PINless_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049168** (BR91_TS2_TC32)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** Response / oracle check: Purchase/Capture → declined (issuer decline)<br>**File:** `TD-TC-049168.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5132516883180254`**<br>• **Card Discretionary Block Data** = **`300520159485827`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`491681`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-049168.json line 10](<../../../../30_11_11_full_run/optis_omaha_cycle_pinless_debit/test_data/TD-TC-049168.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**6 TCs** (Main)<br>TC-049302 → TD-TC-049302.step1.purchase.json, TD-TC-049302.step2.timeout-reversal.json<br>TC-049303 → TD-TC-049303.step1.purchase.json, TD-TC-049303.step2.timeout-reversal.json<br>TC-049307 → TD-TC-049307.step1.purchase.json, TD-TC-049307.step2.timeout-reversal.json, TD-TC-049307.step3.timeout-reversal.json<br>TC-049308 → TD-TC-049308.step1.purchase.json, TD-TC-049308.step2.timeout-reversal.json<br>TC-049316 → TD-TC-049316.json<br>TC-049369 → TD-TC-049369.json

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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/optis_omaha_cycle_pinless_debit/Optis_(Omaha)_Cycle_PINless_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049302** (BR91_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-049302.step1.purchase.json`, `TD-TC-049302.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-049302.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5560996162094445`**<br>• **Card Discretionary Block Data** = **`1028`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`493021`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-049302.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5560996162094445`**<br>• **Card Discretionary Block Data** = **`1028`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-049302.step1.purchase.json line 27](<../../../../30_11_11_full_run/optis_omaha_cycle_pinless_debit/test_data/TD-TC-049302.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**54 TCs** (Main)<br>TC-049120 → TD-TC-049120.step1.purchase.json, TD-TC-049120.step2.timeout-reversal.json<br>TC-049124 → TD-TC-049124.step1.purchase.json, TD-TC-049124.step2.timeout-reversal.json<br>TC-049125 → TD-TC-049125.step1.purchase.json, TD-TC-049125.step2.timeout-reversal.json, TD-TC-049125.step3.timeout-reversal.json<br>TC-049126 → TD-TC-049126.step1.purchase.json, TD-TC-049126.step2.timeout-reversal.json<br>TC-049127 → TD-TC-049127.step1.purchase.json, TD-TC-049127.step2.timeout-reversal.json<br>TC-049128 → TD-TC-049128.step1.purchase.json, TD-TC-049128.step2.timeout-reversal.json<br>TC-049129 → TD-TC-049129.step1.purchase.json, TD-TC-049129.step2.timeout-reversal.json, TD-TC-049129.step3.timeout-reversal.json, TD-TC-049129.step4.timeout-reversal.json<br>TC-049130 → TD-TC-049130.step1.purchase.json, TD-TC-049130.step2.totals.json<br>TC-049151 → TD-TC-049151.step1.purchase.json, TD-TC-049151.step2.timeout-reversal.json<br>TC-049152 → TD-TC-049152.step1.purchase.json, TD-TC-049152.step2.timeout-reversal.json<br>TC-049157 → TD-TC-049157.step1.purchase.json, TD-TC-049157.step2.timeout-reversal.json<br>TC-049158 → TD-TC-049158.step1.purchase.json, TD-TC-049158.step2.timeout-reversal.json, TD-TC-049158.step3.timeout-reversal.json<br>TC-049159 → TD-TC-049159.step1.purchase.json, TD-TC-049159.step2.timeout-reversal.json<br>TC-049160 → TD-TC-049160.step1.purchase.json, TD-TC-049160.step2.timeout-reversal.json<br>TC-049161 → TD-TC-049161.step1.purchase.json, TD-TC-049161.step2.timeout-reversal.json<br>TC-049162 → TD-TC-049162.step1.purchase.json, TD-TC-049162.step2.timeout-reversal.json, TD-TC-049162.step3.timeout-reversal.json, TD-TC-049162.step4.timeout-reversal.json<br>TC-049163 → TD-TC-049163.step1.purchase.json, TD-TC-049163.step2.totals.json<br>TC-049181 → TD-TC-049181.step1.purchase.json, TD-TC-049181.step2.timeout-reversal.json<br>TC-049182 → TD-TC-049182.step1.purchase.json, TD-TC-049182.step2.timeout-reversal.json<br>TC-049186 → TD-TC-049186.step1.purchase.json, TD-TC-049186.step2.timeout-reversal.json<br>TC-049187 → TD-TC-049187.step1.purchase.json, TD-TC-049187.step2.timeout-reversal.json, TD-TC-049187.step3.timeout-reversal.json<br>TC-049188 → TD-TC-049188.step1.purchase.json, TD-TC-049188.step2.timeout-reversal.json<br>TC-049189 → TD-TC-049189.step1.purchase.json, TD-TC-049189.step2.timeout-reversal.json<br>TC-049190 → TD-TC-049190.step1.purchase.json, TD-TC-049190.step2.timeout-reversal.json<br>TC-049191 → TD-TC-049191.step1.purchase.json, TD-TC-049191.step2.timeout-reversal.json, TD-TC-049191.step3.timeout-reversal.json, TD-TC-049191.step4.timeout-reversal.json<br>TC-049192 → TD-TC-049192.step1.purchase.json, TD-TC-049192.step2.totals.json<br>TC-049218 → TD-TC-049218.step1.purchase.json, TD-TC-049218.step2.timeout-reversal.json<br>TC-049219 → TD-TC-049219.step1.purchase.json, TD-TC-049219.step2.timeout-reversal.json<br>TC-049223 → TD-TC-049223.step1.purchase.json, TD-TC-049223.step2.timeout-reversal.json<br>TC-049224 → TD-TC-049224.step1.purchase.json, TD-TC-049224.step2.timeout-reversal.json, TD-TC-049224.step3.timeout-reversal.json<br>TC-049225 → TD-TC-049225.step1.purchase.json, TD-TC-049225.step2.timeout-reversal.json<br>TC-049226 → TD-TC-049226.step1.purchase.json, TD-TC-049226.step2.timeout-reversal.json<br>TC-049227 → TD-TC-049227.step1.purchase.json, TD-TC-049227.step2.timeout-reversal.json<br>TC-049228 → TD-TC-049228.step1.purchase.json, TD-TC-049228.step2.timeout-reversal.json, TD-TC-049228.step3.timeout-reversal.json, TD-TC-049228.step4.timeout-reversal.json<br>TC-049229 → TD-TC-049229.step1.purchase.json, TD-TC-049229.step2.totals.json<br>TC-049330 → TD-TC-049330.step1.purchase.json, TD-TC-049330.step2.timeout-reversal.json<br>TC-049331 → TD-TC-049331.step1.purchase.json, TD-TC-049331.step2.timeout-reversal.json<br>TC-049335 → TD-TC-049335.step1.purchase.json, TD-TC-049335.step2.timeout-reversal.json<br>TC-049336 → TD-TC-049336.step1.purchase.json, TD-TC-049336.step2.timeout-reversal.json, TD-TC-049336.step3.timeout-reversal.json<br>TC-049337 → TD-TC-049337.step1.purchase.json, TD-TC-049337.step2.timeout-reversal.json<br>TC-049338 → TD-TC-049338.step1.purchase.json, TD-TC-049338.step2.timeout-reversal.json<br>TC-049339 → TD-TC-049339.step1.purchase.json, TD-TC-049339.step2.timeout-reversal.json<br>TC-049340 → TD-TC-049340.step1.purchase.json, TD-TC-049340.step2.timeout-reversal.json, TD-TC-049340.step3.timeout-reversal.json, TD-TC-049340.step4.timeout-reversal.json<br>TC-049341 → TD-TC-049341.step1.purchase.json, TD-TC-049341.step2.totals.json<br>TC-049348 → TD-TC-049348.step1.return.json, TD-TC-049348.step2.totals.json<br>TC-049352 → TD-TC-049352.step1.return.json, TD-TC-049352.step2.totals.json<br>TC-049356 → TD-TC-049356.step1.return.json, TD-TC-049356.step2.totals.json<br>TC-049359 → TD-TC-049359.step1.return.json, TD-TC-049359.step2.totals.json<br>TC-049371 → TD-TC-049371.step1.return.json, TD-TC-049371.step2.totals.json<br>TC-049403 → TD-TC-049403.json<br>TC-049404 → TD-TC-049404.json<br>TC-049405 → TD-TC-049405.json<br>TC-049408 → TD-TC-049408.json<br>TC-049409 → TD-TC-049409.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card read from the chip or stripe, but the card data is only an MMYY expiry)<br>`D-13`

</td>
<td align="left" valign="top">

**Card read from the chip or stripe, but the card data is only an MMYY expiry.**<br><br>**What the checker reports:** '0630' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-049119.<br><br>**Fix:** A value that meets: AN, variable length 51.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=79>)<br>
**ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=80>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/optis_omaha_cycle_pinless_debit/Optis_(Omaha)_Cycle_PINless_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049120** (BR91_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-049120.step1.purchase.json`, `TD-TC-049120.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-049120.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5567182916551575`**<br>• **Card Discretionary Block Data** = **`0630`** ⚠️<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`491201`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-049120.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5567182916551575`**<br>• **Card Discretionary Block Data** = **`0630`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`491201`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0630' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. ⚠️<br>• **Actual** = `0630` ⚠️<br>• **Expected** = `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.<br><br>**Corrected version.** A value that meets: AN, variable length 51.<br><br>**Check by hand:** step 1, [TD-TC-049120.step1.purchase.json line 15](<../../../../30_11_11_full_run/optis_omaha_cycle_pinless_debit/test_data/TD-TC-049120.step1.purchase.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**172 TCs** (Main)<br>TC-049108 → TD-TC-049108.json<br>TC-049109 → TD-TC-049109.json<br>TC-049110 → TD-TC-049110.json<br>TC-049111 → TD-TC-049111.json<br>TC-049112 → TD-TC-049112.json<br>TC-049113 → TD-TC-049113.json<br>TC-049114 → TD-TC-049114.json<br>TC-049115 → TD-TC-049115.json<br>TC-049116 → TD-TC-049116.json<br>TC-049117 → TD-TC-049117.json<br>TC-049118 → TD-TC-049118.json<br>TC-049121 → TD-TC-049121.json<br>TC-049122 → TD-TC-049122.json<br>TC-049123 → TD-TC-049123.json<br>TC-049131 → TD-TC-049131.json<br>TC-049132 → TD-TC-049132.json<br>TC-049133 → TD-TC-049133.json<br>TC-049134 → TD-TC-049134.json<br>TC-049135 → TD-TC-049135.json<br>TC-049136 → TD-TC-049136.json<br>TC-049138 → TD-TC-049138.json<br>TC-049139 → TD-TC-049139.json<br>TC-049140 → TD-TC-049140.json<br>TC-049141 → TD-TC-049141.json<br>TC-049142 → TD-TC-049142.json<br>TC-049143 → TD-TC-049143.json<br>TC-049144 → TD-TC-049144.json<br>TC-049145 → TD-TC-049145.json<br>TC-049146 → TD-TC-049146.json<br>TC-049147 → TD-TC-049147.json<br>TC-049148 → TD-TC-049148.json<br>TC-049149 → TD-TC-049149.json<br>TC-049150 → TD-TC-049150.json<br>TC-049153 → TD-TC-049153.json<br>TC-049154 → TD-TC-049154.json<br>TC-049155 → TD-TC-049155.json<br>TC-049156 → TD-TC-049156.json<br>TC-049164 → TD-TC-049164.json<br>TC-049165 → TD-TC-049165.json<br>TC-049166 → TD-TC-049166.json<br>TC-049167 → TD-TC-049167.json<br>TC-049169 → TD-TC-049169.json<br>TC-049170 → TD-TC-049170.json<br>TC-049172 → TD-TC-049172.json<br>TC-049173 → TD-TC-049173.json<br>TC-049174 → TD-TC-049174.json<br>TC-049175 → TD-TC-049175.json<br>TC-049177 → TD-TC-049177.json<br>TC-049178 → TD-TC-049178.json<br>TC-049179 → TD-TC-049179.json<br>TC-049180 → TD-TC-049180.json<br>TC-049183 → TD-TC-049183.json<br>TC-049185 → TD-TC-049185.json<br>TC-049193 → TD-TC-049193.json<br>TC-049194 → TD-TC-049194.json<br>TC-049195 → TD-TC-049195.json<br>TC-049198 → TD-TC-049198.json<br>TC-049199 → TD-TC-049199.json<br>TC-049200 → TD-TC-049200.json<br>TC-049202 → TD-TC-049202.json<br>TC-049204 → TD-TC-049204.json<br>TC-049206 → TD-TC-049206.json<br>TC-049207 → TD-TC-049207.json<br>TC-049209 → TD-TC-049209.json<br>TC-049210 → TD-TC-049210.json<br>TC-049211 → TD-TC-049211.json<br>TC-049212 → TD-TC-049212.json<br>TC-049214 → TD-TC-049214.json<br>TC-049215 → TD-TC-049215.json<br>TC-049216 → TD-TC-049216.json<br>TC-049217 → TD-TC-049217.json<br>TC-049220 → TD-TC-049220.json<br>TC-049222 → TD-TC-049222.json<br>TC-049230 → TD-TC-049230.json<br>TC-049231 → TD-TC-049231.json<br>TC-049232 → TD-TC-049232.json<br>TC-049235 → TD-TC-049235.json<br>TC-049237 → TD-TC-049237.json<br>TC-049238 → TD-TC-049238.json<br>TC-049239 → TD-TC-049239.json<br>TC-049240 → TD-TC-049240.json<br>TC-049242 → TD-TC-049242.json<br>TC-049243 → TD-TC-049243.json<br>TC-049244 → TD-TC-049244.json<br>TC-049245 → TD-TC-049245.json<br>TC-049248 → TD-TC-049248.json<br>TC-049250 → TD-TC-049250.json<br>TC-049258 → TD-TC-049258.json<br>TC-049259 → TD-TC-049259.json<br>TC-049260 → TD-TC-049260.json<br>TC-049263 → TD-TC-049263.json<br>TC-049265 → TD-TC-049265.json<br>TC-049266 → TD-TC-049266.json<br>TC-049267 → TD-TC-049267.json<br>TC-049268 → TD-TC-049268.json<br>TC-049270 → TD-TC-049270.json<br>TC-049271 → TD-TC-049271.json<br>TC-049272 → TD-TC-049272.json<br>TC-049273 → TD-TC-049273.json<br>TC-049276 → TD-TC-049276.json<br>TC-049278 → TD-TC-049278.json<br>TC-049286 → TD-TC-049286.json<br>TC-049287 → TD-TC-049287.json<br>TC-049288 → TD-TC-049288.json<br>TC-049291 → TD-TC-049291.json<br>TC-049293 → TD-TC-049293.json<br>TC-049294 → TD-TC-049294.json<br>TC-049295 → TD-TC-049295.json<br>TC-049296 → TD-TC-049296.json<br>TC-049298 → TD-TC-049298.json<br>TC-049299 → TD-TC-049299.json<br>TC-049300 → TD-TC-049300.json<br>TC-049301 → TD-TC-049301.json<br>TC-049304 → TD-TC-049304.json<br>TC-049305 → TD-TC-049305.json<br>TC-049313 → TD-TC-049313.json<br>TC-049314 → TD-TC-049314.json<br>TC-049318 → TD-TC-049318.json<br>TC-049319 → TD-TC-049319.json<br>TC-049321 → TD-TC-049321.json<br>TC-049322 → TD-TC-049322.json<br>TC-049323 → TD-TC-049323.json<br>TC-049324 → TD-TC-049324.json<br>TC-049326 → TD-TC-049326.json<br>TC-049327 → TD-TC-049327.json<br>TC-049328 → TD-TC-049328.json<br>TC-049329 → TD-TC-049329.json<br>TC-049332 → TD-TC-049332.json<br>TC-049334 → TD-TC-049334.json<br>TC-049342 → TD-TC-049342.json<br>TC-049343 → TD-TC-049343.json<br>TC-049344 → TD-TC-049344.json<br>TC-049347 → TD-TC-049347.json<br>TC-049349 → TD-TC-049349.json<br>TC-049351 → TD-TC-049351.json<br>TC-049353 → TD-TC-049353.json<br>TC-049355 → TD-TC-049355.json<br>TC-049358 → TD-TC-049358.json<br>TC-049361 → TD-TC-049361.json<br>TC-049364 → TD-TC-049364.json<br>TC-049367 → TD-TC-049367.json<br>TC-049370 → TD-TC-049370.json<br>TC-049373 → TD-TC-049373.json<br>TC-049374 → TD-TC-049374.json<br>TC-049375 → TD-TC-049375.json<br>TC-049376 → TD-TC-049376.json<br>TC-049377 → TD-TC-049377.json<br>TC-049378 → TD-TC-049378.json<br>TC-049379 → TD-TC-049379.json<br>TC-049380 → TD-TC-049380.json<br>TC-049381 → TD-TC-049381.json<br>TC-049382 → TD-TC-049382.json<br>TC-049383 → TD-TC-049383.json<br>TC-049384 → TD-TC-049384.json<br>TC-049385 → TD-TC-049385.json<br>TC-049386 → TD-TC-049386.json<br>TC-049387 → TD-TC-049387.json<br>TC-049388 → TD-TC-049388.json<br>TC-049389 → TD-TC-049389.json<br>TC-049390 → TD-TC-049390.json<br>TC-049391 → TD-TC-049391.json<br>TC-049392 → TD-TC-049392.json<br>TC-049393 → TD-TC-049393.json<br>TC-049394 → TD-TC-049394.json<br>TC-049395 → TD-TC-049395.json<br>TC-049396 → TD-TC-049396.json<br>TC-049397 → TD-TC-049397.json<br>TC-049398 → TD-TC-049398.json<br>TC-049399 → TD-TC-049399.json<br>TC-049400 → TD-TC-049400.json<br>TC-049401 → TD-TC-049401.json<br>TC-049402 → TD-TC-049402.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-049107.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/optis_omaha_cycle_pinless_debit/Optis_(Omaha)_Cycle_PINless_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049108** (BR91_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-049108.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5560867827910194`**<br>• **Card Discretionary Block Data** = **`27082010804797819112`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`491081`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-049108.json line 10](<../../../../30_11_11_full_run/optis_omaha_cycle_pinless_debit/test_data/TD-TC-049108.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**21 TCs** (Main)<br>TC-049291 → TD-TC-049291.json<br>TC-049293 → TD-TC-049293.json<br>TC-049294 → TD-TC-049294.json<br>TC-049295 → TD-TC-049295.json<br>TC-049296 → TD-TC-049296.json<br>TC-049298 → TD-TC-049298.json<br>TC-049299 → TD-TC-049299.json<br>TC-049300 → TD-TC-049300.json<br>TC-049301 → TD-TC-049301.json<br>TC-049304 → TD-TC-049304.json<br>TC-049305 → TD-TC-049305.json<br>TC-049306 → TD-TC-049306.step1.purchase.json, TD-TC-049306.step2.timeout-reversal.json<br>TC-049309 → TD-TC-049309.step1.purchase.json, TD-TC-049309.step2.timeout-reversal.json<br>TC-049310 → TD-TC-049310.step1.purchase.json, TD-TC-049310.step2.timeout-reversal.json<br>TC-049311 → TD-TC-049311.step1.purchase.json, TD-TC-049311.step2.timeout-reversal.json, TD-TC-049311.step3.timeout-reversal.json, TD-TC-049311.step4.timeout-reversal.json<br>TC-049312 → TD-TC-049312.step1.purchase.json, TD-TC-049312.step2.totals.json<br>TC-049313 → TD-TC-049313.json<br>TC-049314 → TD-TC-049314.json<br>TC-049318 → TD-TC-049318.json<br>TC-049367 → TD-TC-049367.json<br>TC-049368 → TD-TC-049368.step1.return.json, TD-TC-049368.step2.totals.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/optis_omaha_cycle_pinless_debit/Optis_(Omaha)_Cycle_PINless_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049291** (BR91_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-049291.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560933943576168`**<br>• **Card Discretionary Block Data** = **`0728`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`492911`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-049291.json line 58](<../../../../30_11_11_full_run/optis_omaha_cycle_pinless_debit/test_data/TD-TC-049291.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-049202 → TD-TC-049202.json<br>TC-049204 → TD-TC-049204.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/optis_omaha_cycle_pinless_debit/Optis_(Omaha)_Cycle_PINless_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049202** (BR91_TS3_TC29)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-049202.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5565997044195637`**<br>• **Card Discretionary Block Data** = **`3210`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`492021`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a reversal. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-049202.json line 23](<../../../../30_11_11_full_run/optis_omaha_cycle_pinless_debit/test_data/TD-TC-049202.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**67 TCs** (Main)<br>TC-049124 → TD-TC-049124.step1.purchase.json, TD-TC-049124.step2.timeout-reversal.json<br>TC-049125 → TD-TC-049125.step1.purchase.json, TD-TC-049125.step2.timeout-reversal.json, TD-TC-049125.step3.timeout-reversal.json<br>TC-049127 → TD-TC-049127.step1.purchase.json, TD-TC-049127.step2.timeout-reversal.json<br>TC-049128 → TD-TC-049128.step1.purchase.json, TD-TC-049128.step2.timeout-reversal.json<br>TC-049129 → TD-TC-049129.step1.purchase.json, TD-TC-049129.step2.timeout-reversal.json, TD-TC-049129.step3.timeout-reversal.json, TD-TC-049129.step4.timeout-reversal.json<br>TC-049157 → TD-TC-049157.step1.purchase.json, TD-TC-049157.step2.timeout-reversal.json<br>TC-049158 → TD-TC-049158.step1.purchase.json, TD-TC-049158.step2.timeout-reversal.json, TD-TC-049158.step3.timeout-reversal.json<br>TC-049160 → TD-TC-049160.step1.purchase.json, TD-TC-049160.step2.timeout-reversal.json<br>TC-049161 → TD-TC-049161.step1.purchase.json, TD-TC-049161.step2.timeout-reversal.json<br>TC-049162 → TD-TC-049162.step1.purchase.json, TD-TC-049162.step2.timeout-reversal.json, TD-TC-049162.step3.timeout-reversal.json, TD-TC-049162.step4.timeout-reversal.json<br>TC-049186 → TD-TC-049186.step1.purchase.json, TD-TC-049186.step2.timeout-reversal.json<br>TC-049187 → TD-TC-049187.step1.purchase.json, TD-TC-049187.step2.timeout-reversal.json, TD-TC-049187.step3.timeout-reversal.json<br>TC-049189 → TD-TC-049189.step1.purchase.json, TD-TC-049189.step2.timeout-reversal.json<br>TC-049190 → TD-TC-049190.step1.purchase.json, TD-TC-049190.step2.timeout-reversal.json<br>TC-049191 → TD-TC-049191.step1.purchase.json, TD-TC-049191.step2.timeout-reversal.json, TD-TC-049191.step3.timeout-reversal.json, TD-TC-049191.step4.timeout-reversal.json<br>TC-049204 → TD-TC-049204.json<br>TC-049206 → TD-TC-049206.json<br>TC-049223 → TD-TC-049223.step1.purchase.json, TD-TC-049223.step2.timeout-reversal.json<br>TC-049224 → TD-TC-049224.step1.purchase.json, TD-TC-049224.step2.timeout-reversal.json, TD-TC-049224.step3.timeout-reversal.json<br>TC-049226 → TD-TC-049226.step1.purchase.json, TD-TC-049226.step2.timeout-reversal.json<br>TC-049227 → TD-TC-049227.step1.purchase.json, TD-TC-049227.step2.timeout-reversal.json<br>TC-049228 → TD-TC-049228.step1.purchase.json, TD-TC-049228.step2.timeout-reversal.json, TD-TC-049228.step3.timeout-reversal.json, TD-TC-049228.step4.timeout-reversal.json<br>TC-049251 → TD-TC-049251.step1.purchase.json, TD-TC-049251.step2.timeout-reversal.json<br>TC-049252 → TD-TC-049252.step1.purchase.json, TD-TC-049252.step2.timeout-reversal.json, TD-TC-049252.step3.timeout-reversal.json<br>TC-049254 → TD-TC-049254.step1.purchase.json, TD-TC-049254.step2.timeout-reversal.json<br>TC-049255 → TD-TC-049255.step1.purchase.json, TD-TC-049255.step2.timeout-reversal.json<br>TC-049256 → TD-TC-049256.step1.purchase.json, TD-TC-049256.step2.timeout-reversal.json, TD-TC-049256.step3.timeout-reversal.json, TD-TC-049256.step4.timeout-reversal.json<br>TC-049279 → TD-TC-049279.step1.purchase.json, TD-TC-049279.step2.timeout-reversal.json<br>TC-049280 → TD-TC-049280.step1.purchase.json, TD-TC-049280.step2.timeout-reversal.json, TD-TC-049280.step3.timeout-reversal.json<br>TC-049282 → TD-TC-049282.step1.purchase.json, TD-TC-049282.step2.timeout-reversal.json<br>TC-049283 → TD-TC-049283.step1.purchase.json, TD-TC-049283.step2.timeout-reversal.json<br>TC-049284 → TD-TC-049284.step1.purchase.json, TD-TC-049284.step2.timeout-reversal.json, TD-TC-049284.step3.timeout-reversal.json, TD-TC-049284.step4.timeout-reversal.json<br>TC-049306 → TD-TC-049306.step1.purchase.json, TD-TC-049306.step2.timeout-reversal.json<br>TC-049307 → TD-TC-049307.step1.purchase.json, TD-TC-049307.step2.timeout-reversal.json, TD-TC-049307.step3.timeout-reversal.json<br>TC-049309 → TD-TC-049309.step1.purchase.json, TD-TC-049309.step2.timeout-reversal.json<br>TC-049310 → TD-TC-049310.step1.purchase.json, TD-TC-049310.step2.timeout-reversal.json<br>TC-049311 → TD-TC-049311.step1.purchase.json, TD-TC-049311.step2.timeout-reversal.json, TD-TC-049311.step3.timeout-reversal.json, TD-TC-049311.step4.timeout-reversal.json<br>TC-049335 → TD-TC-049335.step1.purchase.json, TD-TC-049335.step2.timeout-reversal.json<br>TC-049336 → TD-TC-049336.step1.purchase.json, TD-TC-049336.step2.timeout-reversal.json, TD-TC-049336.step3.timeout-reversal.json<br>TC-049338 → TD-TC-049338.step1.purchase.json, TD-TC-049338.step2.timeout-reversal.json<br>TC-049339 → TD-TC-049339.step1.purchase.json, TD-TC-049339.step2.timeout-reversal.json<br>TC-049340 → TD-TC-049340.step1.purchase.json, TD-TC-049340.step2.timeout-reversal.json, TD-TC-049340.step3.timeout-reversal.json, TD-TC-049340.step4.timeout-reversal.json<br>TC-049347 → TD-TC-049347.json<br>TC-049348 → TD-TC-049348.step1.return.json, TD-TC-049348.step2.totals.json<br>TC-049349 → TD-TC-049349.json<br>TC-049351 → TD-TC-049351.json<br>TC-049352 → TD-TC-049352.step1.return.json, TD-TC-049352.step2.totals.json<br>TC-049353 → TD-TC-049353.json<br>TC-049355 → TD-TC-049355.json<br>TC-049356 → TD-TC-049356.step1.return.json, TD-TC-049356.step2.totals.json<br>TC-049358 → TD-TC-049358.json<br>TC-049359 → TD-TC-049359.step1.return.json, TD-TC-049359.step2.totals.json<br>TC-049361 → TD-TC-049361.json<br>TC-049362 → TD-TC-049362.step1.return.json, TD-TC-049362.step2.totals.json<br>TC-049364 → TD-TC-049364.json<br>TC-049365 → TD-TC-049365.step1.return.json, TD-TC-049365.step2.totals.json<br>TC-049367 → TD-TC-049367.json<br>TC-049368 → TD-TC-049368.step1.return.json, TD-TC-049368.step2.totals.json<br>TC-049370 → TD-TC-049370.json<br>TC-049371 → TD-TC-049371.step1.return.json, TD-TC-049371.step2.totals.json<br>TC-049389 → TD-TC-049389.json<br>TC-049390 → TD-TC-049390.json<br>TC-049391 → TD-TC-049391.json<br>TC-049392 → TD-TC-049392.json<br>TC-049393 → TD-TC-049393.json<br>TC-049394 → TD-TC-049394.json<br>TC-049395 → TD-TC-049395.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-049202.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/optis_omaha_cycle_pinless_debit/Optis_(Omaha)_Cycle_PINless_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049124** (BR91_TS1_TC20)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]"*<br>**Goal:** Valid flow: Purchase/Capture → Time-out Reversal<br>**File:** `TD-TC-049124.step1.purchase.json`, `TD-TC-049124.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-049124.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5565783315575685`**<br>• **Card Discretionary Block Data** = **`0627`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`491241`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-049124.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5565783315575685`**<br>• **Card Discretionary Block Data** = **`0627`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`491241`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 18](<../../../../30_11_11_full_run/optis_omaha_cycle_pinless_debit/test_cases/test_cases.jsonl#L18>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**31 TCs** (Main)<br>TC-049108 → TD-TC-049108.json<br>TC-049114 → TD-TC-049114.json<br>TC-049115 → TD-TC-049115.json<br>TC-049121 → TD-TC-049121.json<br>TC-049140 → TD-TC-049140.json<br>TC-049146 → TD-TC-049146.json<br>TC-049147 → TD-TC-049147.json<br>TC-049153 → TD-TC-049153.json<br>TC-049170 → TD-TC-049170.json<br>TC-049177 → TD-TC-049177.json<br>TC-049183 → TD-TC-049183.json<br>TC-049207 → TD-TC-049207.json<br>TC-049214 → TD-TC-049214.json<br>TC-049220 → TD-TC-049220.json<br>TC-049235 → TD-TC-049235.json<br>TC-049242 → TD-TC-049242.json<br>TC-049248 → TD-TC-049248.json<br>TC-049263 → TD-TC-049263.json<br>TC-049270 → TD-TC-049270.json<br>TC-049276 → TD-TC-049276.json<br>TC-049291 → TD-TC-049291.json<br>TC-049298 → TD-TC-049298.json<br>TC-049304 → TD-TC-049304.json<br>TC-049319 → TD-TC-049319.json<br>TC-049326 → TD-TC-049326.json<br>TC-049332 → TD-TC-049332.json<br>TC-049403 → TD-TC-049403.json<br>TC-049404 → TD-TC-049404.json<br>TC-049405 → TD-TC-049405.json<br>TC-049408 → TD-TC-049408.json<br>TC-049409 → TD-TC-049409.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/optis_omaha_cycle_pinless_debit/Optis_(Omaha)_Cycle_PINless_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049108** (BR91_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-049108.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560867827910194`**<br>• **Card Discretionary Block Data** = **`27082010804797819112`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`491081`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/optis_omaha_cycle_pinless_debit/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-049412 → TD-TC-049412.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/optis_omaha_cycle_pinless_debit/Optis_(Omaha)_Cycle_PINless_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049412** (BR91_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-049412.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5569823447684769`**<br>• **Card Discretionary Block Data** = **`30082012374686258412`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`494121`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 279](<../../../../30_11_11_full_run/optis_omaha_cycle_pinless_debit/test_cases/test_cases.jsonl#L279>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**Main**<br>`TC-049107`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segments 102/111 → non-fuel product measurement code.**<br><br>Worklist main A1 (30-11): Opened TD-TC-049107.json: Segment 102 carries non-fuel product 400 ('code F 400' = General merchandise) and Segment 111 has no Table 078. The rule names MasterCard Enhanced Fleet EMV and does not say whether the measurement code is mandatory for this PINless debit card.<br><br>**Action:** Clarify whether Table 078 sub-table 14 is required outside MasterCard Enhanced Fleet EMV<br><br>**Recorded review:** `8e26d085`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-B-RULE-140<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optis_omaha_cycle_pinless_debit/Optis_(Omaha)_Cycle_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049107** (BR91_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-049107.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segments 102/111 → non-fuel product measurement code`<br><br>**Step 2: What the test data sends / setup.** `Segment 102 ProductCode=400 (General merchandise); no Table 078` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A1 (30-11): Opened TD-TC-049107.json: Segment 102 carries non-fuel product 400 ('code F 400' = General merchandise) and Segment 111 has no Table 078. The rule names MasterCard Enhanced Fleet EMV and does not say whether the measurement code is mandatory for this PINless debit card. ⚠️<br><br>**Step 4: Action.** Clarify whether Table 078 sub-table 14 is required outside MasterCard Enhanced Fleet EMV

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-049123`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 082.**<br><br>Worklist main A5 (30-11): Opened TD-TC-049123.json: Table 082 = 8585 on a single 'incremental = original' request with no subsequent IA legs; uniqueness per terminal and retention across a series cannot be shown from one request.<br><br>**Action:** Unique TTN per open original; same value on its subsequent transactions<br><br>**Recorded review:** `b29894d8`; **NEEDS_SME**; confidence `medium`; rules read: VARINFO-RULE-196<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optis_omaha_cycle_pinless_debit/Optis_(Omaha)_Cycle_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049123** (BR91_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-049123.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 082`<br><br>**Step 2: What the test data sends / setup.** `8585 on a single original request` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A5 (30-11): Opened TD-TC-049123.json: Table 082 = 8585 on a single 'incremental = original' request with no subsequent IA legs; uniqueness per terminal and retention across a series cannot be shown from one request. ⚠️<br><br>**Step 4: Action.** Unique TTN per open original; same value on its subsequent transactions

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-049291`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/18; response K-034.**<br><br>Worklist main A8 (30-11): Opened TD-TC-049291.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Check returned K-034 against its request gate<br><br>**Recorded review:** `c2e36c5f`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optis_omaha_cycle_pinless_debit/Optis_(Omaha)_Cycle_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049291** (BR91_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-049291.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/18; response K-034`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; sub-table 18 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): Opened TD-TC-049291.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Check returned K-034 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-049291`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/22; response K-038.**<br><br>Worklist main A9 (30-11): Opened TD-TC-049291.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Check returned K-038 against its request gate<br><br>**Recorded review:** `177a39bb`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optis_omaha_cycle_pinless_debit/Optis_(Omaha)_Cycle_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049291** (BR91_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-049291.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/22; response K-038`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; sub-table 22 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): Opened TD-TC-049291.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Check returned K-038 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-049291`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/26; response K-039.**<br><br>Worklist main A10 (30-11): Opened TD-TC-049291.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Check returned K-039 against its request gate<br><br>**Recorded review:** `addea15b`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optis_omaha_cycle_pinless_debit/Optis_(Omaha)_Cycle_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049291** (BR91_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-049291.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/26; response K-039`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; sub-table 26 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): Opened TD-TC-049291.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Check returned K-039 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-049291`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/25; response K-044.**<br><br>Worklist main A11 (30-11): Opened TD-TC-049291.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Check returned K-044 against its request gate<br><br>**Recorded review:** `79a58836`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optis_omaha_cycle_pinless_debit/Optis_(Omaha)_Cycle_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049291** (BR91_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-049291.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/25; response K-044`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; sub-table 25 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): Opened TD-TC-049291.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Check returned K-044 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-049291`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/27; response K-045.**<br><br>Worklist main A12 (30-11): Opened TD-TC-049291.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Check returned K-045 against its request gate<br><br>**Recorded review:** `1b1268cb`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optis_omaha_cycle_pinless_debit/Optis_(Omaha)_Cycle_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049291** (BR91_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-049291.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/27; response K-045`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; sub-table 27 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): Opened TD-TC-049291.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Check returned K-045 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-049291`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/28; response K-046.**<br><br>Worklist main A13 (30-11): Opened TD-TC-049291.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Check returned K-046 against its request gate<br><br>**Recorded review:** `cbda0e96`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optis_omaha_cycle_pinless_debit/Optis_(Omaha)_Cycle_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049291** (BR91_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-049291.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/28; response K-046`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; sub-table 28 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): Opened TD-TC-049291.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Check returned K-046 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-049291`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/30; response K-047.**<br><br>Worklist main A14 (30-11): Opened TD-TC-049291.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Check returned K-047 against its request gate<br><br>**Recorded review:** `e3d5c2d4`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optis_omaha_cycle_pinless_debit/Optis_(Omaha)_Cycle_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049291** (BR91_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-049291.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/30; response K-047`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; sub-table 30 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A14 (30-11): Opened TD-TC-049291.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Check returned K-047 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-049119`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Follow-on step sends the keyed card's MMYY expiry instead of YYMM.**<br><br>Worklist main C1 (30-11): Opened both legs: step 1 is an EMV chip purchase (Table 005 = 051), not a keyed card, and step 2 is a Time-out Reversal repeating 1228. The finding's keyed-MMYY premise does not hold and no rule in the worklist decides what a TOR repeats.<br><br>**Action:** Resolve the card data a Time-out Reversal must repeat<br><br>**Recorded review:** `2a4f9998`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optis_omaha_cycle_pinless_debit/Optis_(Omaha)_Cycle_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049119** (BR91_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-049119.step1.purchase.json`, `TD-TC-049119.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `1228 (step 1 chip entry 051 also 1228)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C1 (30-11): Opened both legs: step 1 is an EMV chip purchase (Table 005 = 051), not a keyed card, and step 2 is a Time-out Reversal repeating 1228. The finding's keyed-MMYY premise does not hold and no rule in the worklist decides what a TOR repeats. ⚠️<br><br>**Step 4: Action.** Resolve the card data a Time-out Reversal must repeat

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-049137`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): Opened the request: Prompt Code 0001; the finding's basis (not 020 Credit) does not fit Optis (Omaha) Cycle PINless POS Debit, but Card Type 001 is 'BUYPASS fleet' (code E-2b) and Section 10.3 (PDF p.104) states no card type for PINless; other legs of this BR use 020. The right card type needs BUYPASS.<br><br>**Action:** BUYPASS-confirmed card type for Optis (Omaha) Cycle PINless POS Debit<br><br>**Recorded review:** `c97cbb4b`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optis_omaha_cycle_pinless_debit/Optis_(Omaha)_Cycle_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049137** (BR91_TS1_TC33)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** Response / oracle check: Purchase/Capture → declined (issuer decline)<br>**File:** `TD-TC-049137.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0001` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): Opened the request: Prompt Code 0001; the finding's basis (not 020 Credit) does not fit Optis (Omaha) Cycle PINless POS Debit, but Card Type 001 is 'BUYPASS fleet' (code E-2b) and Section 10.3 (PDF p.104) states no card type for PINless; other legs of this BR use 020. The right card type needs BUYPASS. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed card type for Optis (Omaha) Cycle PINless POS Debit

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-049119`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '='.**<br><br>Worklist main C3 (30-11): Opened step 1 and its sidecar: chip entry with a 4-digit block 1228. Expiry-only card data on chip/stripe tests is an open point (precedent); the cited rule covers track parsing, not this chip layout.<br><br>**Action:** Track 2 data after '=' from the client's test card, or a keyed entry mode<br><br>**Recorded review:** `a1e8cef0`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-A-RULE-010<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optis_omaha_cycle_pinless_debit/Optis_(Omaha)_Cycle_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049119** (BR91_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-049119.step1.purchase.json`, `TD-TC-049119.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 1 Segment 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `1228; Table 005 = 051` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): Opened step 1 and its sidecar: chip entry with a 4-digit block 1228. Expiry-only card data on chip/stripe tests is an open point (precedent); the cited rule covers track parsing, not this chip layout. ⚠️<br><br>**Step 4: Action.** Track 2 data after '=' from the client's test card, or a keyed entry mode

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-049107`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): Opened the request: Prompt Code 0001; the finding's basis (not 020 Credit) does not fit Optis (Omaha) Cycle PINless POS Debit, but Card Type 001 is 'BUYPASS fleet' (code E-2b) and Section 10.3 (PDF p.104) states no card type for PINless; other legs of this BR use 020. The right card type needs BUYPASS.<br><br>**Action:** BUYPASS-confirmed card type for Optis (Omaha) Cycle PINless POS Debit<br><br>**Recorded review:** `ea10bf63`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optis_omaha_cycle_pinless_debit/Optis_(Omaha)_Cycle_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049107** (BR91_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-049107.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0001` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): Opened the request: Prompt Code 0001; the finding's basis (not 020 Credit) does not fit Optis (Omaha) Cycle PINless POS Debit, but Card Type 001 is 'BUYPASS fleet' (code E-2b) and Section 10.3 (PDF p.104) states no card type for PINless; other legs of this BR use 020. The right card type needs BUYPASS. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed card type for Optis (Omaha) Cycle PINless POS Debit

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-049202`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): Opened the test case and its request: the Purchase Reversal test is itself an SME question (not in the PINless supported list) and accepts 0 or 2. Several acceptable codes without a stated host setup (precedent).<br><br>**Action:** One BUYPASS-confirmed Response Code<br><br>**Recorded review:** `d163412f`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optis_omaha_cycle_pinless_debit/Optis_(Omaha)_Cycle_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049202** (BR91_TS3_TC29)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-049202.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `value null; acceptable 0 or 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): Opened the test case and its request: the Purchase Reversal test is itself an SME question (not in the PINless supported list) and accepts 0 or 2. Several acceptable codes without a stated host setup (precedent). ⚠️<br><br>**Step 4: Action.** One BUYPASS-confirmed Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-049291`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): Opened TD-TC-049291.json: Table 005 = 101 (stored credential), not manual entry; the MMYY rule is conditional on manually keyed cards and does not decide the COF layout.<br><br>**Action:** Clarify expiry format for stored credentials<br><br>**Recorded review:** `74fedb21`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-A-RULE-036<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optis_omaha_cycle_pinless_debit/Optis_(Omaha)_Cycle_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049291** (BR91_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-049291.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0728; entry mode 10` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): Opened TD-TC-049291.json: Table 005 = 101 (stored credential), not manual entry; the MMYY rule is conditional on manually keyed cards and does not decide the COF layout. ⚠️<br><br>**Step 4: Action.** Clarify expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-049348`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C9 (30-11): Opened both legs: a 1500 Merchandise Return reduces the amount, giving a negative net; ATL105 defines no sign for the totals amounts, so the expected value cannot be set from the rule.<br><br>**Action:** BUYPASS-confirmed encoding of a negative net amount<br><br>**Recorded review:** `20935773`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optis_omaha_cycle_pinless_debit/Optis_(Omaha)_Cycle_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049348** (BR91_TS9_TC3)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-049348.step1.return.json`, `TD-TC-049348.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 105 → totals`<br><br>**Step 2: What the test data sends / setup.** `CC count 00001; amount/grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): Opened both legs: a 1500 Merchandise Return reduces the amount, giving a negative net; ATL105 defines no sign for the totals amounts, so the expected value cannot be set from the rule. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed encoding of a negative net amount

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-049152 → TD-TC-049152.step1.purchase.json, TD-TC-049152.step2.timeout-reversal.json<br>TC-049182 → TD-TC-049182.step1.purchase.json, TD-TC-049182.step2.timeout-reversal.json<br>TC-049219 → TD-TC-049219.step1.purchase.json, TD-TC-049219.step2.timeout-reversal.json<br>TC-049247 → TD-TC-049247.step1.purchase.json, TD-TC-049247.step2.timeout-reversal.json<br>TC-049275 → TD-TC-049275.step1.purchase.json, TD-TC-049275.step2.timeout-reversal.json<br>TC-049303 → TD-TC-049303.step1.purchase.json, TD-TC-049303.step2.timeout-reversal.json<br>TC-049331 → TD-TC-049331.step1.purchase.json, TD-TC-049331.step2.timeout-reversal.json<br>TC-049411 → TD-TC-049411.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/optis_omaha_cycle_pinless_debit/Optis_(Omaha)_Cycle_PINless_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049152** (BR91_TS2_TC16)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-049152.step1.purchase.json`, `TD-TC-049152.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-049152.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-049203`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): Opened the test case and TD-TC-049203.json (Transaction Type C). The finding cites the credit list (Section 10.1.2); this BR's own list in Section 10.3.2 (PINless POS Debit, PDF p.104: Purchase, Merchandise Return\Refund, Time-out Reversal) has no Mail/Phone transactions, so the premise is in ATL105.<br><br>**Conclusion:** Premise backed by the brand's supported-transaction list<br><br>**Recorded review:** `578641e5`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optis_omaha_cycle_pinless_debit/Optis_(Omaha)_Cycle_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049203** (BR91_TS3_TC30)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit card (transaction not supported) → declined<br>**File:** `TD-TC-049203.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (Prompt Code C) declared not supported` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): Opened the test case and TD-TC-049203.json (Transaction Type C). The finding cites the credit list (Section 10.1.2); this BR's own list in Section 10.3.2 (PINless POS Debit, PDF p.104: Purchase, Merchandise Return\Refund, Time-out Reversal) has no Mail/Phone transactions, so the premise is in ATL105.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Premise backed by the brand's supported-transaction list

</td>
</tr>
<tr>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

**Main**<br>`TC-049120`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): Opened both legs of TC-049120: the reversal deliberately uses a second generated terminal (the test's single broken rule). Per the recorded ba_dev_filter decision for C-07, the generated terminal is an environment value, not a test data defect.<br><br>**Conclusion:** Environment value assigned by BUYPASS at execution<br><br>**Recorded review:** `a17c99fc`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optis_omaha_cycle_pinless_debit/Optis_(Omaha)_Cycle_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049120** (BR91_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-049120.step1.purchase.json`, `TD-TC-049120.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1 JX41894821001)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): Opened both legs of TC-049120: the reversal deliberately uses a second generated terminal (the test's single broken rule). Per the recorded ba_dev_filter decision for C-07, the generated terminal is an environment value, not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Environment value assigned by BUYPASS at execution

</td>
</tr>
</tbody>
</table>
