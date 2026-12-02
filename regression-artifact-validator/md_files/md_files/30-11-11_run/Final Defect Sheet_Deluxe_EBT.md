# Run Set 30-11-2026: Defect Sheet (Deluxe EBT, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/deluxe_ebt/test_cases/test_cases.jsonl>) (365 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/deluxe_ebt/test_data>) (589 files)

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

**Main:** `atl105-full-generated-d5b8931ae6`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `deluxe_ebt:main:20261130-222224-27051b` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** BLOCKED 1 · FAIL 363 · REVIEW 1

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [Deluxe_EBT_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/deluxe_ebt/Deluxe_EBT_Defect_Demo_Sheet.md>) · easy-read: [Deluxe_EBT_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/deluxe_ebt/Deluxe_EBT_Defect_Sheet_Easy_Read.md>)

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

1-8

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

9-13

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

14-25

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

26-28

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

§ Main: all 13 finalized easy-read defect cards

</td>
<td align="left" valign="top">

1-13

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (11 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

14-25

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (3 results)

</td>
<td align="left" valign="top">

26-28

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

Generated from the finalized batch(es) `deluxe_ebt@20261130-222224-27051b`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**53 TCs** (Main)<br>TC-039067 → TD-TC-039067.step1.purchase.json, TD-TC-039067.step2.reversal.json<br>TC-039068 → TD-TC-039068.step1.purchase.json, TD-TC-039068.step2.reversal.json<br>TC-039069 → TD-TC-039069.step1.purchase.json, TD-TC-039069.step2.timeout-reversal.json<br>TC-039070 → TD-TC-039070.step1.purchase.json, TD-TC-039070.step2.timeout-reversal.json<br>TC-039075 → TD-TC-039075.step1.purchase.json, TD-TC-039075.step2.reversal.json<br>TC-039076 → TD-TC-039076.step1.purchase.json, TD-TC-039076.step2.timeout-reversal.json<br>TC-039077 → TD-TC-039077.step1.purchase.json, TD-TC-039077.step2.timeout-reversal.json, TD-TC-039077.step3.timeout-reversal.json<br>TC-039078 → TD-TC-039078.step1.purchase.json, TD-TC-039078.step2.timeout-reversal.json<br>TC-039079 → TD-TC-039079.step1.purchase.json, TD-TC-039079.step2.timeout-reversal.json<br>TC-039080 → TD-TC-039080.step1.purchase.json, TD-TC-039080.step2.timeout-reversal.json<br>TC-039081 → TD-TC-039081.step1.purchase.json, TD-TC-039081.step2.timeout-reversal.json, TD-TC-039081.step3.timeout-reversal.json, TD-TC-039081.step4.timeout-reversal.json<br>TC-039082 → TD-TC-039082.step1.purchase.json, TD-TC-039082.step2.reversal.json, TD-TC-039082.step3.totals.json<br>TC-039100 → TD-TC-039100.step1.purchase.json, TD-TC-039100.step2.reversal.json<br>TC-039101 → TD-TC-039101.step1.purchase.json, TD-TC-039101.step2.reversal.json<br>TC-039102 → TD-TC-039102.step1.purchase.json, TD-TC-039102.step2.timeout-reversal.json<br>TC-039103 → TD-TC-039103.step1.purchase.json, TD-TC-039103.step2.timeout-reversal.json<br>TC-039108 → TD-TC-039108.step1.purchase.json, TD-TC-039108.step2.reversal.json<br>TC-039109 → TD-TC-039109.step1.purchase.json, TD-TC-039109.step2.timeout-reversal.json<br>TC-039110 → TD-TC-039110.step1.purchase.json, TD-TC-039110.step2.timeout-reversal.json, TD-TC-039110.step3.timeout-reversal.json<br>TC-039111 → TD-TC-039111.step1.purchase.json, TD-TC-039111.step2.timeout-reversal.json<br>TC-039112 → TD-TC-039112.step1.purchase.json, TD-TC-039112.step2.timeout-reversal.json<br>TC-039113 → TD-TC-039113.step1.purchase.json, TD-TC-039113.step2.timeout-reversal.json<br>TC-039114 → TD-TC-039114.step1.purchase.json, TD-TC-039114.step2.timeout-reversal.json, TD-TC-039114.step3.timeout-reversal.json, TD-TC-039114.step4.timeout-reversal.json<br>TC-039115 → TD-TC-039115.step1.purchase.json, TD-TC-039115.step2.reversal.json, TD-TC-039115.step3.totals.json<br>TC-039133 → TD-TC-039133.step1.purchase.json, TD-TC-039133.step2.reversal.json<br>TC-039134 → TD-TC-039134.step1.purchase.json, TD-TC-039134.step2.reversal.json<br>TC-039135 → TD-TC-039135.step1.purchase.json, TD-TC-039135.step2.timeout-reversal.json<br>TC-039136 → TD-TC-039136.step1.purchase.json, TD-TC-039136.step2.timeout-reversal.json<br>TC-039140 → TD-TC-039140.step1.purchase.json, TD-TC-039140.step2.reversal.json<br>TC-039141 → TD-TC-039141.step1.purchase.json, TD-TC-039141.step2.timeout-reversal.json<br>TC-039142 → TD-TC-039142.step1.purchase.json, TD-TC-039142.step2.timeout-reversal.json, TD-TC-039142.step3.timeout-reversal.json<br>TC-039143 → TD-TC-039143.step1.purchase.json, TD-TC-039143.step2.timeout-reversal.json<br>TC-039144 → TD-TC-039144.step1.purchase.json, TD-TC-039144.step2.timeout-reversal.json<br>TC-039145 → TD-TC-039145.step1.purchase.json, TD-TC-039145.step2.timeout-reversal.json<br>TC-039146 → TD-TC-039146.step1.purchase.json, TD-TC-039146.step2.timeout-reversal.json, TD-TC-039146.step3.timeout-reversal.json, TD-TC-039146.step4.timeout-reversal.json<br>TC-039147 → TD-TC-039147.step1.purchase.json, TD-TC-039147.step2.reversal.json, TD-TC-039147.step3.totals.json<br>TC-039224 → TD-TC-039224.step1.return.json, TD-TC-039224.step2.void-return.json<br>TC-039225 → TD-TC-039225.step1.return.json, TD-TC-039225.step2.void-return.json<br>TC-039226 → TD-TC-039226.step1.return.json, TD-TC-039226.step2.void-return.json<br>TC-039227 → TD-TC-039227.step1.return.json, TD-TC-039227.step2.void-return.json, TD-TC-039227.step3.void-return.json<br>TC-039228 → TD-TC-039228.step1.return.json, TD-TC-039228.step2.void-return.json, TD-TC-039228.step3.totals.json<br>TC-039232 → TD-TC-039232.step1.return.json, TD-TC-039232.step2.void-return.json<br>TC-039233 → TD-TC-039233.step1.return.json, TD-TC-039233.step2.void-return.json<br>TC-039234 → TD-TC-039234.step1.return.json, TD-TC-039234.step2.void-return.json<br>TC-039235 → TD-TC-039235.step1.return.json, TD-TC-039235.step2.void-return.json, TD-TC-039235.step3.void-return.json<br>TC-039236 → TD-TC-039236.step1.return.json, TD-TC-039236.step2.void-return.json, TD-TC-039236.step3.totals.json<br>TC-039240 → TD-TC-039240.step1.return.json, TD-TC-039240.step2.void-return.json<br>TC-039241 → TD-TC-039241.step1.return.json, TD-TC-039241.step2.void-return.json<br>TC-039242 → TD-TC-039242.step1.return.json, TD-TC-039242.step2.void-return.json<br>TC-039243 → TD-TC-039243.step1.return.json, TD-TC-039243.step2.void-return.json, TD-TC-039243.step3.void-return.json<br>TC-039244 → TD-TC-039244.step1.return.json, TD-TC-039244.step2.void-return.json, TD-TC-039244.step3.totals.json<br>TC-039299 → TD-TC-039299.step1.purchase.json, TD-TC-039299.step2.reversal.json, TD-TC-039299.step3.reversal.json<br>TC-039301 → TD-TC-039301.step1.purchase.json, TD-TC-039301.step2.reversal.json, TD-TC-039301.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-039067.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1229' (December 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2912'; the file repeats '1229', which read as YYMM is month '29' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** Expiry as YYMM (2912)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/deluxe_ebt/Deluxe_EBT_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039067** (BR66_TS5_TC10)<br>**Name:** *"BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-039067.step1.purchase.json`, `TD-TC-039067.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-039067.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`108`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560954462895961`**<br>• **Card Discretionary Block Data** = **`1229`**<br>• **Encrypted PIN Block Data** = **`BEAD7740D90430B9D27D5EBF1E2DBF774242`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`390671`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-039067.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5560954462895961`**<br>• **Card Discretionary Block Data** = **`1229`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`69YBH9`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-039067.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1229' (December 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2912'; the file repeats '1229', which read as YYMM is month '29' - not a valid month. ❌<br>• **Actual** = `1229` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `2912` - the expiry as YYMM (the original's MMYY `1229` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** Expiry as YYMM (2912)<br><br>**Check by hand:** step 2, [TD-TC-039067.step2.reversal.json line 15](<../../../../30_11_11_full_run/deluxe_ebt/test_data/TD-TC-039067.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**87 TCs** (Main)<br>TC-038923 → TD-TC-038923.step1.purchase.json, TD-TC-038923.step2.reversal.json<br>TC-038924 → TD-TC-038924.step1.purchase.json, TD-TC-038924.step2.timeout-reversal.json<br>TC-038925 → TD-TC-038925.step1.purchase.json, TD-TC-038925.step2.timeout-reversal.json<br>TC-038932 → TD-TC-038932.step1.purchase.json, TD-TC-038932.step2.timeout-reversal.json, TD-TC-038932.step3.timeout-reversal.json<br>TC-038933 → TD-TC-038933.step1.purchase.json, TD-TC-038933.step2.timeout-reversal.json<br>TC-038959 → TD-TC-038959.step1.purchase.json, TD-TC-038959.step2.reversal.json<br>TC-038960 → TD-TC-038960.step1.purchase.json, TD-TC-038960.step2.reversal.json<br>TC-038961 → TD-TC-038961.step1.purchase.json, TD-TC-038961.step2.timeout-reversal.json<br>TC-038962 → TD-TC-038962.step1.purchase.json, TD-TC-038962.step2.timeout-reversal.json<br>TC-038970 → TD-TC-038970.step1.purchase.json, TD-TC-038970.step2.timeout-reversal.json, TD-TC-038970.step3.timeout-reversal.json<br>TC-038971 → TD-TC-038971.step1.purchase.json, TD-TC-038971.step2.timeout-reversal.json<br>TC-038995 → TD-TC-038995.step1.purchase.json, TD-TC-038995.step2.reversal.json<br>TC-038996 → TD-TC-038996.step1.purchase.json, TD-TC-038996.step2.reversal.json<br>TC-038997 → TD-TC-038997.step1.purchase.json, TD-TC-038997.step2.timeout-reversal.json<br>TC-038998 → TD-TC-038998.step1.purchase.json, TD-TC-038998.step2.timeout-reversal.json<br>TC-039005 → TD-TC-039005.step1.purchase.json, TD-TC-039005.step2.timeout-reversal.json, TD-TC-039005.step3.timeout-reversal.json<br>TC-039006 → TD-TC-039006.step1.purchase.json, TD-TC-039006.step2.timeout-reversal.json<br>TC-039020 → TD-TC-039020.json<br>TC-039034 → TD-TC-039034.step1.purchase.json, TD-TC-039034.step2.reversal.json<br>TC-039035 → TD-TC-039035.step1.purchase.json, TD-TC-039035.step2.reversal.json<br>TC-039036 → TD-TC-039036.step1.purchase.json, TD-TC-039036.step2.timeout-reversal.json<br>TC-039037 → TD-TC-039037.step1.purchase.json, TD-TC-039037.step2.timeout-reversal.json<br>TC-039044 → TD-TC-039044.step1.purchase.json, TD-TC-039044.step2.timeout-reversal.json, TD-TC-039044.step3.timeout-reversal.json<br>TC-039045 → TD-TC-039045.step1.purchase.json, TD-TC-039045.step2.timeout-reversal.json<br>TC-039067 → TD-TC-039067.step1.purchase.json, TD-TC-039067.step2.reversal.json<br>TC-039068 → TD-TC-039068.step1.purchase.json, TD-TC-039068.step2.reversal.json<br>TC-039069 → TD-TC-039069.step1.purchase.json, TD-TC-039069.step2.timeout-reversal.json<br>TC-039070 → TD-TC-039070.step1.purchase.json, TD-TC-039070.step2.timeout-reversal.json<br>TC-039077 → TD-TC-039077.step1.purchase.json, TD-TC-039077.step2.timeout-reversal.json, TD-TC-039077.step3.timeout-reversal.json<br>TC-039078 → TD-TC-039078.step1.purchase.json, TD-TC-039078.step2.timeout-reversal.json<br>TC-039100 → TD-TC-039100.step1.purchase.json, TD-TC-039100.step2.reversal.json<br>TC-039101 → TD-TC-039101.step1.purchase.json, TD-TC-039101.step2.reversal.json<br>TC-039102 → TD-TC-039102.step1.purchase.json, TD-TC-039102.step2.timeout-reversal.json<br>TC-039103 → TD-TC-039103.step1.purchase.json, TD-TC-039103.step2.timeout-reversal.json<br>TC-039110 → TD-TC-039110.step1.purchase.json, TD-TC-039110.step2.timeout-reversal.json, TD-TC-039110.step3.timeout-reversal.json<br>TC-039111 → TD-TC-039111.step1.purchase.json, TD-TC-039111.step2.timeout-reversal.json<br>TC-039133 → TD-TC-039133.step1.purchase.json, TD-TC-039133.step2.reversal.json<br>TC-039134 → TD-TC-039134.step1.purchase.json, TD-TC-039134.step2.reversal.json<br>TC-039135 → TD-TC-039135.step1.purchase.json, TD-TC-039135.step2.timeout-reversal.json<br>TC-039136 → TD-TC-039136.step1.purchase.json, TD-TC-039136.step2.timeout-reversal.json<br>TC-039142 → TD-TC-039142.step1.purchase.json, TD-TC-039142.step2.timeout-reversal.json, TD-TC-039142.step3.timeout-reversal.json<br>TC-039143 → TD-TC-039143.step1.purchase.json, TD-TC-039143.step2.timeout-reversal.json<br>TC-039166 → TD-TC-039166.step1.purchase.json, TD-TC-039166.step2.reversal.json<br>TC-039167 → TD-TC-039167.step1.purchase.json, TD-TC-039167.step2.reversal.json<br>TC-039168 → TD-TC-039168.step1.purchase.json, TD-TC-039168.step2.timeout-reversal.json<br>TC-039169 → TD-TC-039169.step1.purchase.json, TD-TC-039169.step2.timeout-reversal.json<br>TC-039176 → TD-TC-039176.step1.purchase.json, TD-TC-039176.step2.timeout-reversal.json, TD-TC-039176.step3.timeout-reversal.json<br>TC-039177 → TD-TC-039177.step1.purchase.json, TD-TC-039177.step2.timeout-reversal.json<br>TC-039189 → TD-TC-039189.step1.return.json, TD-TC-039189.step2.void-return.json<br>TC-039190 → TD-TC-039190.step1.return.json, TD-TC-039190.step2.void-return.json<br>TC-039192 → TD-TC-039192.step1.return.json, TD-TC-039192.step2.void-return.json, TD-TC-039192.step3.void-return.json<br>TC-039198 → TD-TC-039198.step1.return.json, TD-TC-039198.step2.void-return.json<br>TC-039199 → TD-TC-039199.step1.return.json, TD-TC-039199.step2.void-return.json<br>TC-039201 → TD-TC-039201.step1.return.json, TD-TC-039201.step2.void-return.json, TD-TC-039201.step3.void-return.json<br>TC-039208 → TD-TC-039208.step1.return.json, TD-TC-039208.step2.void-return.json<br>TC-039209 → TD-TC-039209.step1.return.json, TD-TC-039209.step2.void-return.json<br>TC-039211 → TD-TC-039211.step1.return.json, TD-TC-039211.step2.void-return.json, TD-TC-039211.step3.void-return.json<br>TC-039216 → TD-TC-039216.step1.return.json, TD-TC-039216.step2.void-return.json<br>TC-039217 → TD-TC-039217.step1.return.json, TD-TC-039217.step2.void-return.json<br>TC-039219 → TD-TC-039219.step1.return.json, TD-TC-039219.step2.void-return.json, TD-TC-039219.step3.void-return.json<br>TC-039224 → TD-TC-039224.step1.return.json, TD-TC-039224.step2.void-return.json<br>TC-039225 → TD-TC-039225.step1.return.json, TD-TC-039225.step2.void-return.json<br>TC-039227 → TD-TC-039227.step1.return.json, TD-TC-039227.step2.void-return.json, TD-TC-039227.step3.void-return.json<br>TC-039232 → TD-TC-039232.step1.return.json, TD-TC-039232.step2.void-return.json<br>TC-039233 → TD-TC-039233.step1.return.json, TD-TC-039233.step2.void-return.json<br>TC-039235 → TD-TC-039235.step1.return.json, TD-TC-039235.step2.void-return.json, TD-TC-039235.step3.void-return.json<br>TC-039240 → TD-TC-039240.step1.return.json, TD-TC-039240.step2.void-return.json<br>TC-039241 → TD-TC-039241.step1.return.json, TD-TC-039241.step2.void-return.json<br>TC-039243 → TD-TC-039243.step1.return.json, TD-TC-039243.step2.void-return.json, TD-TC-039243.step3.void-return.json<br>TC-039248 → TD-TC-039248.step1.return.json, TD-TC-039248.step2.void-return.json<br>TC-039249 → TD-TC-039249.step1.return.json, TD-TC-039249.step2.void-return.json<br>TC-039251 → TD-TC-039251.step1.return.json, TD-TC-039251.step2.void-return.json, TD-TC-039251.step3.void-return.json<br>TC-039289 → TD-TC-039289.step1.purchase.json, TD-TC-039289.step2.reversal.json, TD-TC-039289.step3.reversal.json<br>TC-039292 → TD-TC-039292.step1.purchase.json, TD-TC-039292.step2.reversal.json, TD-TC-039292.step3.reversal.json<br>TC-039295 → TD-TC-039295.step1.purchase.json, TD-TC-039295.step2.reversal.json, TD-TC-039295.step3.reversal.json<br>TC-039297 → TD-TC-039297.step1.purchase.json, TD-TC-039297.step2.reversal.json, TD-TC-039297.step3.reversal.json<br>TC-039299 → TD-TC-039299.step1.purchase.json, TD-TC-039299.step2.reversal.json, TD-TC-039299.step3.reversal.json<br>TC-039301 → TD-TC-039301.step1.purchase.json, TD-TC-039301.step2.reversal.json, TD-TC-039301.step3.reversal.json<br>TC-039303 → TD-TC-039303.step1.purchase.json, TD-TC-039303.step2.reversal.json, TD-TC-039303.step3.reversal.json<br>TC-039318 → TD-TC-039318.json<br>TC-039319 → TD-TC-039319.json<br>TC-039320 → TD-TC-039320.json<br>TC-039321 → TD-TC-039321.json<br>TC-039322 → TD-TC-039322.json<br>TC-039323 → TD-TC-039323.json<br>TC-039324 → TD-TC-039324.json<br>TC-039329 → TD-TC-039329.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0073' has Card Type '073', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-038922.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/deluxe_ebt/Deluxe_EBT_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038923** (BR66_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-038923.step1.purchase.json`, `TD-TC-038923.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-038923.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073` ⚠️<br>• **Account Number** = **`5562130974641213`**<br>• **Card Discretionary Block Data** = **`27102013669037058710`**<br>• **Encrypted PIN Block Data** = **`43A8AE7B00520EA2C7ACA32D3CFFA4B21EFC`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`389231`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-038923.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5562130974641213`**<br>• **Card Discretionary Block Data** = **`2710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`389231`**<br>• **Approval Number** = **`S02B74`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0073' has Card Type '073', not 020 (Credit). ⚠️<br>• **Actual** = `0073` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-038923.step1.purchase.json line 10](<../../../../30_11_11_full_run/deluxe_ebt/test_data/TD-TC-038923.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**9 TCs** (Main)<br>TC-039133 → TD-TC-039133.step1.purchase.json, TD-TC-039133.step2.reversal.json<br>TC-039134 → TD-TC-039134.step1.purchase.json, TD-TC-039134.step2.reversal.json<br>TC-039135 → TD-TC-039135.step1.purchase.json, TD-TC-039135.step2.timeout-reversal.json<br>TC-039136 → TD-TC-039136.step1.purchase.json, TD-TC-039136.step2.timeout-reversal.json<br>TC-039142 → TD-TC-039142.step1.purchase.json, TD-TC-039142.step2.timeout-reversal.json, TD-TC-039142.step3.timeout-reversal.json<br>TC-039143 → TD-TC-039143.step1.purchase.json, TD-TC-039143.step2.timeout-reversal.json<br>TC-039240 → TD-TC-039240.step1.return.json, TD-TC-039240.step2.void-return.json<br>TC-039241 → TD-TC-039241.step1.return.json, TD-TC-039241.step2.void-return.json<br>TC-039243 → TD-TC-039243.step1.return.json, TD-TC-039243.step2.void-return.json, TD-TC-039243.step3.void-return.json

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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/deluxe_ebt/Deluxe_EBT_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039133** (BR66_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-039133.step1.purchase.json`, `TD-TC-039133.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-039133.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`108`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560899671584544`**<br>• **Card Discretionary Block Data** = **`1231`**<br>• **Encrypted PIN Block Data** = **`C52C17E768D5FF79115C903EFBD4F6F8FE4D`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`391331`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-039133.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5560899671584544`**<br>• **Card Discretionary Block Data** = **`1231`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`E1N9SC`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-039133.step1.purchase.json line 27](<../../../../30_11_11_full_run/deluxe_ebt/test_data/TD-TC-039133.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**7 TCs** (Main)<br>TC-039202 → TD-TC-039202.step1.return.json, TD-TC-039202.step2.void-return.json, TD-TC-039202.step3.totals.json<br>TC-039212 → TD-TC-039212.step1.return.json, TD-TC-039212.step2.void-return.json, TD-TC-039212.step3.totals.json<br>TC-039220 → TD-TC-039220.step1.return.json, TD-TC-039220.step2.void-return.json, TD-TC-039220.step3.totals.json<br>TC-039228 → TD-TC-039228.step1.return.json, TD-TC-039228.step2.void-return.json, TD-TC-039228.step3.totals.json<br>TC-039236 → TD-TC-039236.step1.return.json, TD-TC-039236.step2.void-return.json, TD-TC-039236.step3.totals.json<br>TC-039244 → TD-TC-039244.step1.return.json, TD-TC-039244.step2.void-return.json, TD-TC-039244.step3.totals.json<br>TC-039252 → TD-TC-039252.step1.return.json, TD-TC-039252.step2.void-return.json, TD-TC-039252.step3.totals.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>**What the checker reports:** Section 9.2 counts each approved transaction into its card bucket: step 1 return $15.00: count +1, amount -$15.00; step 2 void return $15.00: count -1, amount +$15.00. The EF bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-039193.<br><br>**Fix:** Leave out the EF bucket and send Grand Total 00000000<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.232** (printed 12-18): definition of Segment 105 12.6 Totals Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=232>)<br>
**CODE-RULE-052** (compendium p.292): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=292>)<br>
**CODE-RULE-053** (compendium p.292): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=292>)<br>
**SEG-RULE-058** (compendium p.39): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=39>)<br>
**SEG-RULE-059** (compendium p.39): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=39>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/deluxe_ebt/Deluxe_EBT_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039202** (BR66_TS10_TC6)<br>**Name:** *"BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return → Void of a Merchandise Return → Totals Request<br>**File:** `TD-TC-039202.step1.return.json`, `TD-TC-039202.step2.void-return.json`, `TD-TC-039202.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-039202.step1.return.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `7` + `073`<br>• **Account Number** = **`5560910827494395`**<br>• **Card Discretionary Block Data** = **`28072018832380555210`**<br>• **Encrypted PIN Block Data** = **`1AA4938B510D6F63798F8D6979B51497941C`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`392021`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-039202.step2.void-return.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `U` + `073`<br>• **Account Number** = **`5560910827494395`**<br>• **Card Discretionary Block Data** = **`2807`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`392021`**<br>• **Approval Number** = **`2S04LB`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-039202.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`VDE2YYQA`**<br>• **Software Version** = **`4A4F1MU2`**<br>• **Firmware Version** = **`VK6V17TP`**<br>• **Sequence Number** = **`392022`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`EF  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`**<br><br>**The question.** Section 9.2 counts each approved transaction into its card bucket: step 1 return $15.00: count +1, amount -$15.00; step 2 void return $15.00: count -1, amount +$15.00. The EF bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. ⚠️<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ⚠️<br>• **Expected** = Leave out the EF bucket and send Grand Total 00000000<br><br>**Corrected version.** Leave out the EF bucket and send Grand Total 00000000<br><br>**Check by hand:** step 3, [TD-TC-039202.step3.totals.json line 5](<../../../../30_11_11_full_run/deluxe_ebt/test_data/TD-TC-039202.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**274 TCs** (Main)<br>TC-038911 → TD-TC-038911.json<br>TC-038912 → TD-TC-038912.json<br>TC-038913 → TD-TC-038913.json<br>TC-038914 → TD-TC-038914.json<br>TC-038915 → TD-TC-038915.json<br>TC-038916 → TD-TC-038916.json<br>TC-038917 → TD-TC-038917.json<br>TC-038918 → TD-TC-038918.json<br>TC-038919 → TD-TC-038919.json<br>TC-038920 → TD-TC-038920.json<br>TC-038921 → TD-TC-038921.json<br>TC-038926 → TD-TC-038926.json<br>TC-038927 → TD-TC-038927.json<br>TC-038928 → TD-TC-038928.json<br>TC-038929 → TD-TC-038929.json<br>TC-038930 → TD-TC-038930.step1.purchase.json, TD-TC-038930.step2.reversal.json<br>TC-038931 → TD-TC-038931.step1.purchase.json, TD-TC-038931.step2.timeout-reversal.json<br>TC-038934 → TD-TC-038934.step1.purchase.json, TD-TC-038934.step2.timeout-reversal.json<br>TC-038935 → TD-TC-038935.step1.purchase.json, TD-TC-038935.step2.timeout-reversal.json<br>TC-038936 → TD-TC-038936.step1.purchase.json, TD-TC-038936.step2.timeout-reversal.json, TD-TC-038936.step3.timeout-reversal.json, TD-TC-038936.step4.timeout-reversal.json<br>TC-038937 → TD-TC-038937.step1.purchase.json, TD-TC-038937.step2.reversal.json, TD-TC-038937.step3.totals.json<br>TC-038938 → TD-TC-038938.step1.purchase.json, TD-TC-038938.step2.totals.json<br>TC-038939 → TD-TC-038939.json<br>TC-038940 → TD-TC-038940.json<br>TC-038941 → TD-TC-038941.json<br>TC-038942 → TD-TC-038942.json<br>TC-038943 → TD-TC-038943.json<br>TC-038944 → TD-TC-038944.json<br>TC-038946 → TD-TC-038946.json<br>TC-038947 → TD-TC-038947.json<br>TC-038948 → TD-TC-038948.json<br>TC-038949 → TD-TC-038949.json<br>TC-038950 → TD-TC-038950.json<br>TC-038951 → TD-TC-038951.json<br>TC-038952 → TD-TC-038952.json<br>TC-038953 → TD-TC-038953.json<br>TC-038954 → TD-TC-038954.json<br>TC-038955 → TD-TC-038955.json<br>TC-038956 → TD-TC-038956.json<br>TC-038957 → TD-TC-038957.json<br>TC-038958 → TD-TC-038958.json<br>TC-038963 → TD-TC-038963.json<br>TC-038964 → TD-TC-038964.json<br>TC-038965 → TD-TC-038965.json<br>TC-038966 → TD-TC-038966.json<br>TC-038967 → TD-TC-038967.json<br>TC-038968 → TD-TC-038968.step1.purchase.json, TD-TC-038968.step2.reversal.json<br>TC-038969 → TD-TC-038969.step1.purchase.json, TD-TC-038969.step2.timeout-reversal.json<br>TC-038972 → TD-TC-038972.step1.purchase.json, TD-TC-038972.step2.timeout-reversal.json<br>TC-038973 → TD-TC-038973.step1.purchase.json, TD-TC-038973.step2.timeout-reversal.json<br>TC-038974 → TD-TC-038974.step1.purchase.json, TD-TC-038974.step2.timeout-reversal.json, TD-TC-038974.step3.timeout-reversal.json, TD-TC-038974.step4.timeout-reversal.json<br>TC-038975 → TD-TC-038975.step1.purchase.json, TD-TC-038975.step2.reversal.json, TD-TC-038975.step3.totals.json<br>TC-038976 → TD-TC-038976.step1.purchase.json, TD-TC-038976.step2.totals.json<br>TC-038977 → TD-TC-038977.json<br>TC-038978 → TD-TC-038978.json<br>TC-038979 → TD-TC-038979.json<br>TC-038980 → TD-TC-038980.json<br>TC-038982 → TD-TC-038982.json<br>TC-038983 → TD-TC-038983.step1.purchase.json, TD-TC-038983.step2.reversal.json<br>TC-038984 → TD-TC-038984.json<br>TC-038986 → TD-TC-038986.json<br>TC-038987 → TD-TC-038987.json<br>TC-038988 → TD-TC-038988.json<br>TC-038989 → TD-TC-038989.json<br>TC-038991 → TD-TC-038991.json<br>TC-038992 → TD-TC-038992.json<br>TC-038993 → TD-TC-038993.json<br>TC-038994 → TD-TC-038994.json<br>TC-038999 → TD-TC-038999.json<br>TC-039001 → TD-TC-039001.json<br>TC-039002 → TD-TC-039002.json<br>TC-039003 → TD-TC-039003.step1.purchase.json, TD-TC-039003.step2.reversal.json<br>TC-039004 → TD-TC-039004.step1.purchase.json, TD-TC-039004.step2.timeout-reversal.json<br>TC-039007 → TD-TC-039007.step1.purchase.json, TD-TC-039007.step2.timeout-reversal.json<br>TC-039008 → TD-TC-039008.step1.purchase.json, TD-TC-039008.step2.timeout-reversal.json<br>TC-039009 → TD-TC-039009.step1.purchase.json, TD-TC-039009.step2.timeout-reversal.json, TD-TC-039009.step3.timeout-reversal.json, TD-TC-039009.step4.timeout-reversal.json<br>TC-039010 → TD-TC-039010.step1.purchase.json, TD-TC-039010.step2.reversal.json, TD-TC-039010.step3.totals.json<br>TC-039011 → TD-TC-039011.step1.purchase.json, TD-TC-039011.step2.totals.json<br>TC-039013 → TD-TC-039013.json<br>TC-039014 → TD-TC-039014.json<br>TC-039017 → TD-TC-039017.json<br>TC-039018 → TD-TC-039018.json<br>TC-039019 → TD-TC-039019.json<br>TC-039021 → TD-TC-039021.json<br>TC-039022 → TD-TC-039022.json<br>TC-039023 → TD-TC-039023.json<br>TC-039025 → TD-TC-039025.json<br>TC-039026 → TD-TC-039026.json<br>TC-039027 → TD-TC-039027.json<br>TC-039028 → TD-TC-039028.json<br>TC-039030 → TD-TC-039030.json<br>TC-039031 → TD-TC-039031.json<br>TC-039032 → TD-TC-039032.json<br>TC-039033 → TD-TC-039033.json<br>TC-039038 → TD-TC-039038.json<br>TC-039040 → TD-TC-039040.json<br>TC-039041 → TD-TC-039041.json<br>TC-039042 → TD-TC-039042.step1.purchase.json, TD-TC-039042.step2.reversal.json<br>TC-039043 → TD-TC-039043.step1.purchase.json, TD-TC-039043.step2.timeout-reversal.json<br>TC-039046 → TD-TC-039046.step1.purchase.json, TD-TC-039046.step2.timeout-reversal.json<br>TC-039047 → TD-TC-039047.step1.purchase.json, TD-TC-039047.step2.timeout-reversal.json<br>TC-039048 → TD-TC-039048.step1.purchase.json, TD-TC-039048.step2.timeout-reversal.json, TD-TC-039048.step3.timeout-reversal.json, TD-TC-039048.step4.timeout-reversal.json<br>TC-039049 → TD-TC-039049.step1.purchase.json, TD-TC-039049.step2.reversal.json, TD-TC-039049.step3.totals.json<br>TC-039050 → TD-TC-039050.step1.purchase.json, TD-TC-039050.step2.totals.json<br>TC-039052 → TD-TC-039052.json<br>TC-039053 → TD-TC-039053.json<br>TC-039056 → TD-TC-039056.json<br>TC-039058 → TD-TC-039058.json<br>TC-039059 → TD-TC-039059.json<br>TC-039060 → TD-TC-039060.json<br>TC-039061 → TD-TC-039061.json<br>TC-039063 → TD-TC-039063.json<br>TC-039064 → TD-TC-039064.json<br>TC-039065 → TD-TC-039065.json<br>TC-039066 → TD-TC-039066.json<br>TC-039071 → TD-TC-039071.json<br>TC-039073 → TD-TC-039073.json<br>TC-039074 → TD-TC-039074.json<br>TC-039075 → TD-TC-039075.step1.purchase.json, TD-TC-039075.step2.reversal.json<br>TC-039076 → TD-TC-039076.step1.purchase.json, TD-TC-039076.step2.timeout-reversal.json<br>TC-039079 → TD-TC-039079.step1.purchase.json, TD-TC-039079.step2.timeout-reversal.json<br>TC-039080 → TD-TC-039080.step1.purchase.json, TD-TC-039080.step2.timeout-reversal.json<br>TC-039081 → TD-TC-039081.step1.purchase.json, TD-TC-039081.step2.timeout-reversal.json, TD-TC-039081.step3.timeout-reversal.json, TD-TC-039081.step4.timeout-reversal.json<br>TC-039082 → TD-TC-039082.step1.purchase.json, TD-TC-039082.step2.reversal.json, TD-TC-039082.step3.totals.json<br>TC-039083 → TD-TC-039083.step1.purchase.json, TD-TC-039083.step2.totals.json<br>TC-039085 → TD-TC-039085.json<br>TC-039086 → TD-TC-039086.json<br>TC-039089 → TD-TC-039089.json<br>TC-039091 → TD-TC-039091.json<br>TC-039092 → TD-TC-039092.json<br>TC-039093 → TD-TC-039093.json<br>TC-039094 → TD-TC-039094.json<br>TC-039096 → TD-TC-039096.json<br>TC-039097 → TD-TC-039097.json<br>TC-039098 → TD-TC-039098.json<br>TC-039099 → TD-TC-039099.json<br>TC-039104 → TD-TC-039104.json<br>TC-039106 → TD-TC-039106.json<br>TC-039107 → TD-TC-039107.json<br>TC-039108 → TD-TC-039108.step1.purchase.json, TD-TC-039108.step2.reversal.json<br>TC-039109 → TD-TC-039109.step1.purchase.json, TD-TC-039109.step2.timeout-reversal.json<br>TC-039112 → TD-TC-039112.step1.purchase.json, TD-TC-039112.step2.timeout-reversal.json<br>TC-039113 → TD-TC-039113.step1.purchase.json, TD-TC-039113.step2.timeout-reversal.json<br>TC-039114 → TD-TC-039114.step1.purchase.json, TD-TC-039114.step2.timeout-reversal.json, TD-TC-039114.step3.timeout-reversal.json, TD-TC-039114.step4.timeout-reversal.json<br>TC-039115 → TD-TC-039115.step1.purchase.json, TD-TC-039115.step2.reversal.json, TD-TC-039115.step3.totals.json<br>TC-039116 → TD-TC-039116.step1.purchase.json, TD-TC-039116.step2.totals.json<br>TC-039118 → TD-TC-039118.json<br>TC-039119 → TD-TC-039119.json<br>TC-039122 → TD-TC-039122.json<br>TC-039124 → TD-TC-039124.json<br>TC-039125 → TD-TC-039125.json<br>TC-039126 → TD-TC-039126.json<br>TC-039127 → TD-TC-039127.json<br>TC-039129 → TD-TC-039129.json<br>TC-039130 → TD-TC-039130.json<br>TC-039131 → TD-TC-039131.json<br>TC-039132 → TD-TC-039132.json<br>TC-039137 → TD-TC-039137.json<br>TC-039138 → TD-TC-039138.json<br>TC-039139 → TD-TC-039139.json<br>TC-039140 → TD-TC-039140.step1.purchase.json, TD-TC-039140.step2.reversal.json<br>TC-039141 → TD-TC-039141.step1.purchase.json, TD-TC-039141.step2.timeout-reversal.json<br>TC-039144 → TD-TC-039144.step1.purchase.json, TD-TC-039144.step2.timeout-reversal.json<br>TC-039145 → TD-TC-039145.step1.purchase.json, TD-TC-039145.step2.timeout-reversal.json<br>TC-039146 → TD-TC-039146.step1.purchase.json, TD-TC-039146.step2.timeout-reversal.json, TD-TC-039146.step3.timeout-reversal.json, TD-TC-039146.step4.timeout-reversal.json<br>TC-039147 → TD-TC-039147.step1.purchase.json, TD-TC-039147.step2.reversal.json, TD-TC-039147.step3.totals.json<br>TC-039148 → TD-TC-039148.step1.purchase.json, TD-TC-039148.step2.totals.json<br>TC-039149 → TD-TC-039149.json<br>TC-039150 → TD-TC-039150.json<br>TC-039154 → TD-TC-039154.json<br>TC-039155 → TD-TC-039155.json<br>TC-039157 → TD-TC-039157.json<br>TC-039158 → TD-TC-039158.json<br>TC-039159 → TD-TC-039159.json<br>TC-039160 → TD-TC-039160.json<br>TC-039162 → TD-TC-039162.json<br>TC-039163 → TD-TC-039163.json<br>TC-039164 → TD-TC-039164.json<br>TC-039165 → TD-TC-039165.json<br>TC-039170 → TD-TC-039170.json<br>TC-039172 → TD-TC-039172.json<br>TC-039173 → TD-TC-039173.json<br>TC-039174 → TD-TC-039174.step1.purchase.json, TD-TC-039174.step2.reversal.json<br>TC-039175 → TD-TC-039175.step1.purchase.json, TD-TC-039175.step2.timeout-reversal.json<br>TC-039178 → TD-TC-039178.step1.purchase.json, TD-TC-039178.step2.timeout-reversal.json<br>TC-039179 → TD-TC-039179.step1.purchase.json, TD-TC-039179.step2.timeout-reversal.json<br>TC-039180 → TD-TC-039180.step1.purchase.json, TD-TC-039180.step2.timeout-reversal.json, TD-TC-039180.step3.timeout-reversal.json, TD-TC-039180.step4.timeout-reversal.json<br>TC-039181 → TD-TC-039181.step1.purchase.json, TD-TC-039181.step2.reversal.json, TD-TC-039181.step3.totals.json<br>TC-039182 → TD-TC-039182.step1.purchase.json, TD-TC-039182.step2.totals.json<br>TC-039184 → TD-TC-039184.json<br>TC-039185 → TD-TC-039185.json<br>TC-039188 → TD-TC-039188.json<br>TC-039191 → TD-TC-039191.step1.return.json, TD-TC-039191.step2.void-return.json<br>TC-039193 → TD-TC-039193.step1.return.json, TD-TC-039193.step2.void-return.json, TD-TC-039193.step3.totals.json<br>TC-039194 → TD-TC-039194.step1.return.json, TD-TC-039194.step2.totals.json<br>TC-039195 → TD-TC-039195.json<br>TC-039197 → TD-TC-039197.json<br>TC-039200 → TD-TC-039200.step1.return.json, TD-TC-039200.step2.void-return.json<br>TC-039202 → TD-TC-039202.step1.return.json, TD-TC-039202.step2.void-return.json, TD-TC-039202.step3.totals.json<br>TC-039203 → TD-TC-039203.step1.return.json, TD-TC-039203.step2.totals.json<br>TC-039204 → TD-TC-039204.json<br>TC-039206 → TD-TC-039206.step1.return.json, TD-TC-039206.step2.void-return.json<br>TC-039207 → TD-TC-039207.json<br>TC-039210 → TD-TC-039210.step1.return.json, TD-TC-039210.step2.void-return.json<br>TC-039212 → TD-TC-039212.step1.return.json, TD-TC-039212.step2.void-return.json, TD-TC-039212.step3.totals.json<br>TC-039213 → TD-TC-039213.step1.return.json, TD-TC-039213.step2.totals.json<br>TC-039215 → TD-TC-039215.json<br>TC-039218 → TD-TC-039218.step1.return.json, TD-TC-039218.step2.void-return.json<br>TC-039220 → TD-TC-039220.step1.return.json, TD-TC-039220.step2.void-return.json, TD-TC-039220.step3.totals.json<br>TC-039221 → TD-TC-039221.step1.return.json, TD-TC-039221.step2.totals.json<br>TC-039223 → TD-TC-039223.json<br>TC-039226 → TD-TC-039226.step1.return.json, TD-TC-039226.step2.void-return.json<br>TC-039228 → TD-TC-039228.step1.return.json, TD-TC-039228.step2.void-return.json, TD-TC-039228.step3.totals.json<br>TC-039229 → TD-TC-039229.step1.return.json, TD-TC-039229.step2.totals.json<br>TC-039231 → TD-TC-039231.json<br>TC-039234 → TD-TC-039234.step1.return.json, TD-TC-039234.step2.void-return.json<br>TC-039236 → TD-TC-039236.step1.return.json, TD-TC-039236.step2.void-return.json, TD-TC-039236.step3.totals.json<br>TC-039237 → TD-TC-039237.step1.return.json, TD-TC-039237.step2.totals.json<br>TC-039239 → TD-TC-039239.json<br>TC-039242 → TD-TC-039242.step1.return.json, TD-TC-039242.step2.void-return.json<br>TC-039244 → TD-TC-039244.step1.return.json, TD-TC-039244.step2.void-return.json, TD-TC-039244.step3.totals.json<br>TC-039245 → TD-TC-039245.step1.return.json, TD-TC-039245.step2.totals.json<br>TC-039247 → TD-TC-039247.json<br>TC-039250 → TD-TC-039250.step1.return.json, TD-TC-039250.step2.void-return.json<br>TC-039252 → TD-TC-039252.step1.return.json, TD-TC-039252.step2.void-return.json, TD-TC-039252.step3.totals.json<br>TC-039253 → TD-TC-039253.step1.return.json, TD-TC-039253.step2.totals.json<br>TC-039255 → TD-TC-039255.json<br>TC-039256 → TD-TC-039256.step1.balance-inquiry.json, TD-TC-039256.step2.totals.json<br>TC-039257 → TD-TC-039257.json<br>TC-039259 → TD-TC-039259.json<br>TC-039260 → TD-TC-039260.step1.balance-inquiry.json, TD-TC-039260.step2.totals.json<br>TC-039261 → TD-TC-039261.json<br>TC-039263 → TD-TC-039263.json<br>TC-039264 → TD-TC-039264.step1.balance-inquiry.json, TD-TC-039264.step2.totals.json<br>TC-039266 → TD-TC-039266.json<br>TC-039267 → TD-TC-039267.step1.balance-inquiry.json, TD-TC-039267.step2.totals.json<br>TC-039269 → TD-TC-039269.json<br>TC-039270 → TD-TC-039270.step1.balance-inquiry.json, TD-TC-039270.step2.totals.json<br>TC-039272 → TD-TC-039272.json<br>TC-039273 → TD-TC-039273.step1.balance-inquiry.json, TD-TC-039273.step2.totals.json<br>TC-039275 → TD-TC-039275.json<br>TC-039276 → TD-TC-039276.step1.balance-inquiry.json, TD-TC-039276.step2.totals.json<br>TC-039278 → TD-TC-039278.json<br>TC-039279 → TD-TC-039279.step1.balance-inquiry.json, TD-TC-039279.step2.totals.json<br>TC-039281 → TD-TC-039281.json<br>TC-039282 → TD-TC-039282.json<br>TC-039283 → TD-TC-039283.json<br>TC-039284 → TD-TC-039284.json<br>TC-039285 → TD-TC-039285.json<br>TC-039286 → TD-TC-039286.json<br>TC-039287 → TD-TC-039287.json<br>TC-039288 → TD-TC-039288.json<br>TC-039290 → TD-TC-039290.json<br>TC-039291 → TD-TC-039291.json<br>TC-039293 → TD-TC-039293.json<br>TC-039294 → TD-TC-039294.json<br>TC-039296 → TD-TC-039296.json<br>TC-039298 → TD-TC-039298.json<br>TC-039300 → TD-TC-039300.json<br>TC-039302 → TD-TC-039302.json<br>TC-039304 → TD-TC-039304.json<br>TC-039305 → TD-TC-039305.json<br>TC-039306 → TD-TC-039306.json<br>TC-039307 → TD-TC-039307.json<br>TC-039308 → TD-TC-039308.json<br>TC-039309 → TD-TC-039309.json<br>TC-039310 → TD-TC-039310.json<br>TC-039311 → TD-TC-039311.json<br>TC-039312 → TD-TC-039312.json<br>TC-039313 → TD-TC-039313.json<br>TC-039314 → TD-TC-039314.json<br>TC-039315 → TD-TC-039315.json<br>TC-039316 → TD-TC-039316.json<br>TC-039317 → TD-TC-039317.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0073' has Card Type '073', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-038910.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/deluxe_ebt/Deluxe_EBT_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038911** (BR66_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-038911.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073` ⚠️<br>• **Account Number** = **`5568864927931511`**<br>• **Card Discretionary Block Data** = **`30092012757170565410`**<br>• **Encrypted PIN Block Data** = **`BB2B8673809A718A3A2E7133A9E1AE239089`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`389111`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0073' has Card Type '073', not 020 (Credit). ⚠️<br>• **Actual** = `0073` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-038911.json line 10](<../../../../30_11_11_full_run/deluxe_ebt/test_data/TD-TC-038911.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**32 TCs** (Main)<br>TC-038938 → TD-TC-038938.step1.purchase.json, TD-TC-038938.step2.totals.json<br>TC-038976 → TD-TC-038976.step1.purchase.json, TD-TC-038976.step2.totals.json<br>TC-039011 → TD-TC-039011.step1.purchase.json, TD-TC-039011.step2.totals.json<br>TC-039050 → TD-TC-039050.step1.purchase.json, TD-TC-039050.step2.totals.json<br>TC-039083 → TD-TC-039083.step1.purchase.json, TD-TC-039083.step2.totals.json<br>TC-039116 → TD-TC-039116.step1.purchase.json, TD-TC-039116.step2.totals.json<br>TC-039148 → TD-TC-039148.step1.purchase.json, TD-TC-039148.step2.totals.json<br>TC-039182 → TD-TC-039182.step1.purchase.json, TD-TC-039182.step2.totals.json<br>TC-039193 → TD-TC-039193.step1.return.json, TD-TC-039193.step2.void-return.json, TD-TC-039193.step3.totals.json<br>TC-039194 → TD-TC-039194.step1.return.json, TD-TC-039194.step2.totals.json<br>TC-039202 → TD-TC-039202.step1.return.json, TD-TC-039202.step2.void-return.json, TD-TC-039202.step3.totals.json<br>TC-039203 → TD-TC-039203.step1.return.json, TD-TC-039203.step2.totals.json<br>TC-039212 → TD-TC-039212.step1.return.json, TD-TC-039212.step2.void-return.json, TD-TC-039212.step3.totals.json<br>TC-039213 → TD-TC-039213.step1.return.json, TD-TC-039213.step2.totals.json<br>TC-039220 → TD-TC-039220.step1.return.json, TD-TC-039220.step2.void-return.json, TD-TC-039220.step3.totals.json<br>TC-039221 → TD-TC-039221.step1.return.json, TD-TC-039221.step2.totals.json<br>TC-039228 → TD-TC-039228.step1.return.json, TD-TC-039228.step2.void-return.json, TD-TC-039228.step3.totals.json<br>TC-039229 → TD-TC-039229.step1.return.json, TD-TC-039229.step2.totals.json<br>TC-039236 → TD-TC-039236.step1.return.json, TD-TC-039236.step2.void-return.json, TD-TC-039236.step3.totals.json<br>TC-039237 → TD-TC-039237.step1.return.json, TD-TC-039237.step2.totals.json<br>TC-039244 → TD-TC-039244.step1.return.json, TD-TC-039244.step2.void-return.json, TD-TC-039244.step3.totals.json<br>TC-039245 → TD-TC-039245.step1.return.json, TD-TC-039245.step2.totals.json<br>TC-039252 → TD-TC-039252.step1.return.json, TD-TC-039252.step2.void-return.json, TD-TC-039252.step3.totals.json<br>TC-039253 → TD-TC-039253.step1.return.json, TD-TC-039253.step2.totals.json<br>TC-039256 → TD-TC-039256.step1.balance-inquiry.json, TD-TC-039256.step2.totals.json<br>TC-039260 → TD-TC-039260.step1.balance-inquiry.json, TD-TC-039260.step2.totals.json<br>TC-039264 → TD-TC-039264.step1.balance-inquiry.json, TD-TC-039264.step2.totals.json<br>TC-039267 → TD-TC-039267.step1.balance-inquiry.json, TD-TC-039267.step2.totals.json<br>TC-039270 → TD-TC-039270.step1.balance-inquiry.json, TD-TC-039270.step2.totals.json<br>TC-039273 → TD-TC-039273.step1.balance-inquiry.json, TD-TC-039273.step2.totals.json<br>TC-039276 → TD-TC-039276.step1.balance-inquiry.json, TD-TC-039276.step2.totals.json<br>TC-039279 → TD-TC-039279.step1.balance-inquiry.json, TD-TC-039279.step2.totals.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** 'EF  ' is not the CC bucket of a MasterCard Credit card.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.365** (printed 13-32), Element 13 Card Label (Chapter 13): "Fixed length of four alphanumeric characters; left-aligned and space-filled" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=60>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/deluxe_ebt/Deluxe_EBT_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038938** (BR66_TS1_TC32)<br>**Name:** *"BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-038938.step1.purchase.json`, `TD-TC-038938.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-038938.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5569385941915701`**<br>• **Card Discretionary Block Data** = **`30102015609978026810`**<br>• **Encrypted PIN Block Data** = **`44D6F51DF7361E45AC2AEB8875C322F5ECF6`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`389381`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-038938.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`614W9LHO`**<br>• **Software Version** = **`78OLYX15`**<br>• **Firmware Version** = **`AQP8CEM5`**<br>• **Sequence Number** = **`389382`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`EF  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'EF  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `EF  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-038938.step2.totals.json line 20](<../../../../30_11_11_full_run/deluxe_ebt/test_data/TD-TC-038938.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**28 TCs** (Main)<br>TC-039122 → TD-TC-039122.json<br>TC-039124 → TD-TC-039124.json<br>TC-039125 → TD-TC-039125.json<br>TC-039126 → TD-TC-039126.json<br>TC-039127 → TD-TC-039127.json<br>TC-039129 → TD-TC-039129.json<br>TC-039130 → TD-TC-039130.json<br>TC-039131 → TD-TC-039131.json<br>TC-039132 → TD-TC-039132.json<br>TC-039137 → TD-TC-039137.json<br>TC-039138 → TD-TC-039138.json<br>TC-039139 → TD-TC-039139.json<br>TC-039140 → TD-TC-039140.step1.purchase.json, TD-TC-039140.step2.reversal.json<br>TC-039141 → TD-TC-039141.step1.purchase.json, TD-TC-039141.step2.timeout-reversal.json<br>TC-039144 → TD-TC-039144.step1.purchase.json, TD-TC-039144.step2.timeout-reversal.json<br>TC-039145 → TD-TC-039145.step1.purchase.json, TD-TC-039145.step2.timeout-reversal.json<br>TC-039146 → TD-TC-039146.step1.purchase.json, TD-TC-039146.step2.timeout-reversal.json, TD-TC-039146.step3.timeout-reversal.json, TD-TC-039146.step4.timeout-reversal.json<br>TC-039147 → TD-TC-039147.step1.purchase.json, TD-TC-039147.step2.reversal.json, TD-TC-039147.step3.totals.json<br>TC-039148 → TD-TC-039148.step1.purchase.json, TD-TC-039148.step2.totals.json<br>TC-039149 → TD-TC-039149.json<br>TC-039150 → TD-TC-039150.json<br>TC-039154 → TD-TC-039154.json<br>TC-039239 → TD-TC-039239.json<br>TC-039242 → TD-TC-039242.step1.return.json, TD-TC-039242.step2.void-return.json<br>TC-039244 → TD-TC-039244.step1.return.json, TD-TC-039244.step2.void-return.json, TD-TC-039244.step3.totals.json<br>TC-039245 → TD-TC-039245.step1.return.json, TD-TC-039245.step2.totals.json<br>TC-039275 → TD-TC-039275.json<br>TC-039276 → TD-TC-039276.step1.balance-inquiry.json, TD-TC-039276.step2.totals.json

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
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/deluxe_ebt/Deluxe_EBT_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039122** (BR66_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-039122.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `108`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5569155779493968`**<br>• **Card Discretionary Block Data** = **`0927`**<br>• **Encrypted PIN Block Data** = **`574496533B163E795D2EA0E4D7FBD27C4E8F`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`391221`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-039122.json line 27](<../../../../30_11_11_full_run/deluxe_ebt/test_data/TD-TC-039122.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-039021 → TD-TC-039021.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** The field is empty, but the Approval Number is required on a cancellation.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Populate Approval Number.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.83** (printed 10-6), Section 10.1.2.2 Authorization Only Reversal Transaction: "Element No. 5 (Approval Number)—present in the original transaction—must be present and identical in the Authorization Only Reversal transaction." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=83>)<br>
**ATL105 2026-3, PDF p.361** (printed 13-28), Element 5 Approval Number (Chapter 13): "Fixed length of six alphanumeric characters; space-filled" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=361>)<br>
**ATL105 2026-3, PDF p.361** (printed 13-28): definition of Element 5 Approval Number (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=361>)<br>
**Compendium p.58**: Element 5 Approval Number, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=58>)<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/deluxe_ebt/Deluxe_EBT_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039021** (BR66_TS3_TC33)<br>**Name:** *"BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-039021.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `073`<br>• **Account Number** = **`5560837971221086`**<br>• **Card Discretionary Block Data** = **`2804`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`390211`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-039021.json line 23](<../../../../30_11_11_full_run/deluxe_ebt/test_data/TD-TC-039021.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-039319 → TD-TC-039319.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Negative tests whose premise is not in ATL105 - the expected decline is not justified)<br>`C-02`

</td>
<td align="left" valign="top">

**Negative tests whose premise is not in ATL105 - the expected decline is not justified.**<br><br>**What the checker reports:** PDF p.407 (printed 13-67) mentions the segment but does not make it required. The test case's own citation for p.407 (spec_basis, ATL105) reads "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" - it says nothing about EBT Data Segment. Section 11.1 lists Segment 103 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-039020.<br><br>**Fix:** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "All Financial Transaction Requests contain none, one, or more of the following data segments in Field Nos. 4–9." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/deluxe_ebt/Deluxe_EBT_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039319** (BR66_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EBT Data Segment omitted where requires it → declined"*<br>**Goal:** EBT Data Segment (segment 103) omitted where p.407 requires it<br>**File:** `TD-TC-039319.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5533567023312740`**<br>• **Card Discretionary Block Data** = **`29092016961097495110`**<br>• **Encrypted PIN Block Data** = **`00629ED79C0CAF8BF763844EAE631D37F3A5`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`393191`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** PDF p.407 (printed 13-67) mentions the segment but does not make it required. The test case's own citation for p.407 (spec_basis, ATL105) reads "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" - it says nothing about EBT Data Segment. Section 11.1 lists Segment 103 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. ⚠️<br>• **Actual** = `test_objective` = `EBT Data Segment (segment 103) omitted where p.407 requires it`; expected Response Code `1`; `spec_basis[0]` = p.407: "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" ⚠️<br>• **Expected** = Remove the test or rewrite it around a rule ATL105 states.<br><br>**Corrected version.** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 357](<../../../../30_11_11_full_run/deluxe_ebt/test_cases/test_cases.jsonl#L357>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-038923 → TD-TC-038923.step1.purchase.json, TD-TC-038923.step2.reversal.json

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
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/deluxe_ebt/Deluxe_EBT_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038923** (BR66_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-038923.step1.purchase.json`, `TD-TC-038923.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-038923.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5562130974641213`**<br>• **Card Discretionary Block Data** = **`27102013669037058710`**<br>• **Encrypted PIN Block Data** = **`43A8AE7B00520EA2C7ACA32D3CFFA4B21EFC`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`389231`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-038923.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`** ❌<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5562130974641213`**<br>• **Card Discretionary Block Data** = **`2710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`389231`**<br>• **Approval Number** = **`S02B74`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ❌<br>• **Actual** = `JX41894821002` ❌<br>• **Expected** = Use a second real terminal of the same merchant.<br><br>**Corrected version.** A second real terminal of the same merchant assigned by BUYPASS<br><br>**Check by hand:** step 2, [TD-TC-038923.step2.reversal.json line 9](<../../../../30_11_11_full_run/deluxe_ebt/test_data/TD-TC-038923.step2.reversal.json#L9>) → Standard Message Data Segment (Segment 100) → `TerminalIdentifier` - this is Element 102 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**149 TCs** (Main)<br>TC-038930 → TD-TC-038930.step1.purchase.json, TD-TC-038930.step2.reversal.json<br>TC-038931 → TD-TC-038931.step1.purchase.json, TD-TC-038931.step2.timeout-reversal.json<br>TC-038932 → TD-TC-038932.step1.purchase.json, TD-TC-038932.step2.timeout-reversal.json, TD-TC-038932.step3.timeout-reversal.json<br>TC-038934 → TD-TC-038934.step1.purchase.json, TD-TC-038934.step2.timeout-reversal.json<br>TC-038935 → TD-TC-038935.step1.purchase.json, TD-TC-038935.step2.timeout-reversal.json<br>TC-038936 → TD-TC-038936.step1.purchase.json, TD-TC-038936.step2.timeout-reversal.json, TD-TC-038936.step3.timeout-reversal.json, TD-TC-038936.step4.timeout-reversal.json<br>TC-038937 → TD-TC-038937.step1.purchase.json, TD-TC-038937.step2.reversal.json, TD-TC-038937.step3.totals.json<br>TC-038968 → TD-TC-038968.step1.purchase.json, TD-TC-038968.step2.reversal.json<br>TC-038969 → TD-TC-038969.step1.purchase.json, TD-TC-038969.step2.timeout-reversal.json<br>TC-038970 → TD-TC-038970.step1.purchase.json, TD-TC-038970.step2.timeout-reversal.json, TD-TC-038970.step3.timeout-reversal.json<br>TC-038972 → TD-TC-038972.step1.purchase.json, TD-TC-038972.step2.timeout-reversal.json<br>TC-038973 → TD-TC-038973.step1.purchase.json, TD-TC-038973.step2.timeout-reversal.json<br>TC-038974 → TD-TC-038974.step1.purchase.json, TD-TC-038974.step2.timeout-reversal.json, TD-TC-038974.step3.timeout-reversal.json, TD-TC-038974.step4.timeout-reversal.json<br>TC-038975 → TD-TC-038975.step1.purchase.json, TD-TC-038975.step2.reversal.json, TD-TC-038975.step3.totals.json<br>TC-038983 → TD-TC-038983.step1.purchase.json, TD-TC-038983.step2.reversal.json<br>TC-039003 → TD-TC-039003.step1.purchase.json, TD-TC-039003.step2.reversal.json<br>TC-039004 → TD-TC-039004.step1.purchase.json, TD-TC-039004.step2.timeout-reversal.json<br>TC-039005 → TD-TC-039005.step1.purchase.json, TD-TC-039005.step2.timeout-reversal.json, TD-TC-039005.step3.timeout-reversal.json<br>TC-039007 → TD-TC-039007.step1.purchase.json, TD-TC-039007.step2.timeout-reversal.json<br>TC-039008 → TD-TC-039008.step1.purchase.json, TD-TC-039008.step2.timeout-reversal.json<br>TC-039009 → TD-TC-039009.step1.purchase.json, TD-TC-039009.step2.timeout-reversal.json, TD-TC-039009.step3.timeout-reversal.json, TD-TC-039009.step4.timeout-reversal.json<br>TC-039010 → TD-TC-039010.step1.purchase.json, TD-TC-039010.step2.reversal.json, TD-TC-039010.step3.totals.json<br>TC-039022 → TD-TC-039022.json<br>TC-039042 → TD-TC-039042.step1.purchase.json, TD-TC-039042.step2.reversal.json<br>TC-039043 → TD-TC-039043.step1.purchase.json, TD-TC-039043.step2.timeout-reversal.json<br>TC-039044 → TD-TC-039044.step1.purchase.json, TD-TC-039044.step2.timeout-reversal.json, TD-TC-039044.step3.timeout-reversal.json<br>TC-039046 → TD-TC-039046.step1.purchase.json, TD-TC-039046.step2.timeout-reversal.json<br>TC-039047 → TD-TC-039047.step1.purchase.json, TD-TC-039047.step2.timeout-reversal.json<br>TC-039048 → TD-TC-039048.step1.purchase.json, TD-TC-039048.step2.timeout-reversal.json, TD-TC-039048.step3.timeout-reversal.json, TD-TC-039048.step4.timeout-reversal.json<br>TC-039049 → TD-TC-039049.step1.purchase.json, TD-TC-039049.step2.reversal.json, TD-TC-039049.step3.totals.json<br>TC-039075 → TD-TC-039075.step1.purchase.json, TD-TC-039075.step2.reversal.json<br>TC-039076 → TD-TC-039076.step1.purchase.json, TD-TC-039076.step2.timeout-reversal.json<br>TC-039077 → TD-TC-039077.step1.purchase.json, TD-TC-039077.step2.timeout-reversal.json, TD-TC-039077.step3.timeout-reversal.json<br>TC-039079 → TD-TC-039079.step1.purchase.json, TD-TC-039079.step2.timeout-reversal.json<br>TC-039080 → TD-TC-039080.step1.purchase.json, TD-TC-039080.step2.timeout-reversal.json<br>TC-039081 → TD-TC-039081.step1.purchase.json, TD-TC-039081.step2.timeout-reversal.json, TD-TC-039081.step3.timeout-reversal.json, TD-TC-039081.step4.timeout-reversal.json<br>TC-039082 → TD-TC-039082.step1.purchase.json, TD-TC-039082.step2.reversal.json, TD-TC-039082.step3.totals.json<br>TC-039108 → TD-TC-039108.step1.purchase.json, TD-TC-039108.step2.reversal.json<br>TC-039109 → TD-TC-039109.step1.purchase.json, TD-TC-039109.step2.timeout-reversal.json<br>TC-039110 → TD-TC-039110.step1.purchase.json, TD-TC-039110.step2.timeout-reversal.json, TD-TC-039110.step3.timeout-reversal.json<br>TC-039112 → TD-TC-039112.step1.purchase.json, TD-TC-039112.step2.timeout-reversal.json<br>TC-039113 → TD-TC-039113.step1.purchase.json, TD-TC-039113.step2.timeout-reversal.json<br>TC-039114 → TD-TC-039114.step1.purchase.json, TD-TC-039114.step2.timeout-reversal.json, TD-TC-039114.step3.timeout-reversal.json, TD-TC-039114.step4.timeout-reversal.json<br>TC-039115 → TD-TC-039115.step1.purchase.json, TD-TC-039115.step2.reversal.json, TD-TC-039115.step3.totals.json<br>TC-039140 → TD-TC-039140.step1.purchase.json, TD-TC-039140.step2.reversal.json<br>TC-039141 → TD-TC-039141.step1.purchase.json, TD-TC-039141.step2.timeout-reversal.json<br>TC-039142 → TD-TC-039142.step1.purchase.json, TD-TC-039142.step2.timeout-reversal.json, TD-TC-039142.step3.timeout-reversal.json<br>TC-039144 → TD-TC-039144.step1.purchase.json, TD-TC-039144.step2.timeout-reversal.json<br>TC-039145 → TD-TC-039145.step1.purchase.json, TD-TC-039145.step2.timeout-reversal.json<br>TC-039146 → TD-TC-039146.step1.purchase.json, TD-TC-039146.step2.timeout-reversal.json, TD-TC-039146.step3.timeout-reversal.json, TD-TC-039146.step4.timeout-reversal.json<br>TC-039147 → TD-TC-039147.step1.purchase.json, TD-TC-039147.step2.reversal.json, TD-TC-039147.step3.totals.json<br>TC-039174 → TD-TC-039174.step1.purchase.json, TD-TC-039174.step2.reversal.json<br>TC-039175 → TD-TC-039175.step1.purchase.json, TD-TC-039175.step2.timeout-reversal.json<br>TC-039176 → TD-TC-039176.step1.purchase.json, TD-TC-039176.step2.timeout-reversal.json, TD-TC-039176.step3.timeout-reversal.json<br>TC-039178 → TD-TC-039178.step1.purchase.json, TD-TC-039178.step2.timeout-reversal.json<br>TC-039179 → TD-TC-039179.step1.purchase.json, TD-TC-039179.step2.timeout-reversal.json<br>TC-039180 → TD-TC-039180.step1.purchase.json, TD-TC-039180.step2.timeout-reversal.json, TD-TC-039180.step3.timeout-reversal.json, TD-TC-039180.step4.timeout-reversal.json<br>TC-039181 → TD-TC-039181.step1.purchase.json, TD-TC-039181.step2.reversal.json, TD-TC-039181.step3.totals.json<br>TC-039188 → TD-TC-039188.json<br>TC-039189 → TD-TC-039189.step1.return.json, TD-TC-039189.step2.void-return.json<br>TC-039190 → TD-TC-039190.step1.return.json, TD-TC-039190.step2.void-return.json<br>TC-039191 → TD-TC-039191.step1.return.json, TD-TC-039191.step2.void-return.json<br>TC-039192 → TD-TC-039192.step1.return.json, TD-TC-039192.step2.void-return.json, TD-TC-039192.step3.void-return.json<br>TC-039193 → TD-TC-039193.step1.return.json, TD-TC-039193.step2.void-return.json, TD-TC-039193.step3.totals.json<br>TC-039194 → TD-TC-039194.step1.return.json, TD-TC-039194.step2.totals.json<br>TC-039195 → TD-TC-039195.json<br>TC-039197 → TD-TC-039197.json<br>TC-039198 → TD-TC-039198.step1.return.json, TD-TC-039198.step2.void-return.json<br>TC-039199 → TD-TC-039199.step1.return.json, TD-TC-039199.step2.void-return.json<br>TC-039200 → TD-TC-039200.step1.return.json, TD-TC-039200.step2.void-return.json<br>TC-039201 → TD-TC-039201.step1.return.json, TD-TC-039201.step2.void-return.json, TD-TC-039201.step3.void-return.json<br>TC-039202 → TD-TC-039202.step1.return.json, TD-TC-039202.step2.void-return.json, TD-TC-039202.step3.totals.json<br>TC-039203 → TD-TC-039203.step1.return.json, TD-TC-039203.step2.totals.json<br>TC-039204 → TD-TC-039204.json<br>TC-039206 → TD-TC-039206.step1.return.json, TD-TC-039206.step2.void-return.json<br>TC-039207 → TD-TC-039207.json<br>TC-039208 → TD-TC-039208.step1.return.json, TD-TC-039208.step2.void-return.json<br>TC-039209 → TD-TC-039209.step1.return.json, TD-TC-039209.step2.void-return.json<br>TC-039210 → TD-TC-039210.step1.return.json, TD-TC-039210.step2.void-return.json<br>TC-039211 → TD-TC-039211.step1.return.json, TD-TC-039211.step2.void-return.json, TD-TC-039211.step3.void-return.json<br>TC-039212 → TD-TC-039212.step1.return.json, TD-TC-039212.step2.void-return.json, TD-TC-039212.step3.totals.json<br>TC-039213 → TD-TC-039213.step1.return.json, TD-TC-039213.step2.totals.json<br>TC-039215 → TD-TC-039215.json<br>TC-039216 → TD-TC-039216.step1.return.json, TD-TC-039216.step2.void-return.json<br>TC-039217 → TD-TC-039217.step1.return.json, TD-TC-039217.step2.void-return.json<br>TC-039218 → TD-TC-039218.step1.return.json, TD-TC-039218.step2.void-return.json<br>TC-039219 → TD-TC-039219.step1.return.json, TD-TC-039219.step2.void-return.json, TD-TC-039219.step3.void-return.json<br>TC-039220 → TD-TC-039220.step1.return.json, TD-TC-039220.step2.void-return.json, TD-TC-039220.step3.totals.json<br>TC-039221 → TD-TC-039221.step1.return.json, TD-TC-039221.step2.totals.json<br>TC-039223 → TD-TC-039223.json<br>TC-039224 → TD-TC-039224.step1.return.json, TD-TC-039224.step2.void-return.json<br>TC-039225 → TD-TC-039225.step1.return.json, TD-TC-039225.step2.void-return.json<br>TC-039226 → TD-TC-039226.step1.return.json, TD-TC-039226.step2.void-return.json<br>TC-039227 → TD-TC-039227.step1.return.json, TD-TC-039227.step2.void-return.json, TD-TC-039227.step3.void-return.json<br>TC-039228 → TD-TC-039228.step1.return.json, TD-TC-039228.step2.void-return.json, TD-TC-039228.step3.totals.json<br>TC-039229 → TD-TC-039229.step1.return.json, TD-TC-039229.step2.totals.json<br>TC-039231 → TD-TC-039231.json<br>TC-039232 → TD-TC-039232.step1.return.json, TD-TC-039232.step2.void-return.json<br>TC-039233 → TD-TC-039233.step1.return.json, TD-TC-039233.step2.void-return.json<br>TC-039234 → TD-TC-039234.step1.return.json, TD-TC-039234.step2.void-return.json<br>TC-039235 → TD-TC-039235.step1.return.json, TD-TC-039235.step2.void-return.json, TD-TC-039235.step3.void-return.json<br>TC-039236 → TD-TC-039236.step1.return.json, TD-TC-039236.step2.void-return.json, TD-TC-039236.step3.totals.json<br>TC-039237 → TD-TC-039237.step1.return.json, TD-TC-039237.step2.totals.json<br>TC-039239 → TD-TC-039239.json<br>TC-039240 → TD-TC-039240.step1.return.json, TD-TC-039240.step2.void-return.json<br>TC-039241 → TD-TC-039241.step1.return.json, TD-TC-039241.step2.void-return.json<br>TC-039242 → TD-TC-039242.step1.return.json, TD-TC-039242.step2.void-return.json<br>TC-039243 → TD-TC-039243.step1.return.json, TD-TC-039243.step2.void-return.json, TD-TC-039243.step3.void-return.json<br>TC-039244 → TD-TC-039244.step1.return.json, TD-TC-039244.step2.void-return.json, TD-TC-039244.step3.totals.json<br>TC-039245 → TD-TC-039245.step1.return.json, TD-TC-039245.step2.totals.json<br>TC-039247 → TD-TC-039247.json<br>TC-039248 → TD-TC-039248.step1.return.json, TD-TC-039248.step2.void-return.json<br>TC-039249 → TD-TC-039249.step1.return.json, TD-TC-039249.step2.void-return.json<br>TC-039250 → TD-TC-039250.step1.return.json, TD-TC-039250.step2.void-return.json<br>TC-039251 → TD-TC-039251.step1.return.json, TD-TC-039251.step2.void-return.json, TD-TC-039251.step3.void-return.json<br>TC-039252 → TD-TC-039252.step1.return.json, TD-TC-039252.step2.void-return.json, TD-TC-039252.step3.totals.json<br>TC-039253 → TD-TC-039253.step1.return.json, TD-TC-039253.step2.totals.json<br>TC-039255 → TD-TC-039255.json<br>TC-039256 → TD-TC-039256.step1.balance-inquiry.json, TD-TC-039256.step2.totals.json<br>TC-039257 → TD-TC-039257.json<br>TC-039259 → TD-TC-039259.json<br>TC-039260 → TD-TC-039260.step1.balance-inquiry.json, TD-TC-039260.step2.totals.json<br>TC-039261 → TD-TC-039261.json<br>TC-039263 → TD-TC-039263.json<br>TC-039264 → TD-TC-039264.step1.balance-inquiry.json, TD-TC-039264.step2.totals.json<br>TC-039266 → TD-TC-039266.json<br>TC-039267 → TD-TC-039267.step1.balance-inquiry.json, TD-TC-039267.step2.totals.json<br>TC-039269 → TD-TC-039269.json<br>TC-039270 → TD-TC-039270.step1.balance-inquiry.json, TD-TC-039270.step2.totals.json<br>TC-039272 → TD-TC-039272.json<br>TC-039273 → TD-TC-039273.step1.balance-inquiry.json, TD-TC-039273.step2.totals.json<br>TC-039275 → TD-TC-039275.json<br>TC-039276 → TD-TC-039276.step1.balance-inquiry.json, TD-TC-039276.step2.totals.json<br>TC-039278 → TD-TC-039278.json<br>TC-039279 → TD-TC-039279.step1.balance-inquiry.json, TD-TC-039279.step2.totals.json<br>TC-039289 → TD-TC-039289.step1.purchase.json, TD-TC-039289.step2.reversal.json, TD-TC-039289.step3.reversal.json<br>TC-039292 → TD-TC-039292.step1.purchase.json, TD-TC-039292.step2.reversal.json, TD-TC-039292.step3.reversal.json<br>TC-039295 → TD-TC-039295.step1.purchase.json, TD-TC-039295.step2.reversal.json, TD-TC-039295.step3.reversal.json<br>TC-039297 → TD-TC-039297.step1.purchase.json, TD-TC-039297.step2.reversal.json, TD-TC-039297.step3.reversal.json<br>TC-039299 → TD-TC-039299.step1.purchase.json, TD-TC-039299.step2.reversal.json, TD-TC-039299.step3.reversal.json<br>TC-039301 → TD-TC-039301.step1.purchase.json, TD-TC-039301.step2.reversal.json, TD-TC-039301.step3.reversal.json<br>TC-039303 → TD-TC-039303.step1.purchase.json, TD-TC-039303.step2.reversal.json, TD-TC-039303.step3.reversal.json<br>TC-039304 → TD-TC-039304.json<br>TC-039305 → TD-TC-039305.json<br>TC-039306 → TD-TC-039306.json<br>TC-039307 → TD-TC-039307.json<br>TC-039308 → TD-TC-039308.json<br>TC-039309 → TD-TC-039309.json<br>TC-039310 → TD-TC-039310.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-039021.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/deluxe_ebt/Deluxe_EBT_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038930** (BR66_TS1_TC24)<br>**Name:** *"BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-038930.step1.purchase.json`, `TD-TC-038930.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-038930.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5562978719474427`**<br>• **Card Discretionary Block Data** = **`30092016716871260110`**<br>• **Encrypted PIN Block Data** = **`C2935F4986AE7B6A07D4335DAA488C513081`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`389301`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-038930.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5562978719474427`**<br>• **Card Discretionary Block Data** = **`3009`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`389301`**<br>• **Approval Number** = **`GPJ8VT`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 21](<../../../../30_11_11_full_run/deluxe_ebt/test_cases/test_cases.jsonl#L21>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**33 TCs** (Main)<br>TC-038911 → TD-TC-038911.json<br>TC-038917 → TD-TC-038917.json<br>TC-038918 → TD-TC-038918.json<br>TC-038926 → TD-TC-038926.json<br>TC-038948 → TD-TC-038948.json<br>TC-038954 → TD-TC-038954.json<br>TC-038955 → TD-TC-038955.json<br>TC-038963 → TD-TC-038963.json<br>TC-038984 → TD-TC-038984.json<br>TC-038991 → TD-TC-038991.json<br>TC-038999 → TD-TC-038999.json<br>TC-039023 → TD-TC-039023.json<br>TC-039030 → TD-TC-039030.json<br>TC-039038 → TD-TC-039038.json<br>TC-039056 → TD-TC-039056.json<br>TC-039063 → TD-TC-039063.json<br>TC-039071 → TD-TC-039071.json<br>TC-039089 → TD-TC-039089.json<br>TC-039096 → TD-TC-039096.json<br>TC-039104 → TD-TC-039104.json<br>TC-039122 → TD-TC-039122.json<br>TC-039129 → TD-TC-039129.json<br>TC-039137 → TD-TC-039137.json<br>TC-039155 → TD-TC-039155.json<br>TC-039162 → TD-TC-039162.json<br>TC-039170 → TD-TC-039170.json<br>TC-039318 → TD-TC-039318.json<br>TC-039320 → TD-TC-039320.json<br>TC-039321 → TD-TC-039321.json<br>TC-039322 → TD-TC-039322.json<br>TC-039323 → TD-TC-039323.json<br>TC-039324 → TD-TC-039324.json<br>TC-039327 → TD-TC-039327.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/deluxe_ebt/Deluxe_EBT_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038911** (BR66_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-038911.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5568864927931511`**<br>• **Card Discretionary Block Data** = **`30092012757170565410`**<br>• **Encrypted PIN Block Data** = **`BB2B8673809A718A3A2E7133A9E1AE239089`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`389111`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/deluxe_ebt/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-039329 → TD-TC-039329.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 13](<../../../../30_11_11_full_run_output/deluxe_ebt/Deluxe_EBT_Defect_Sheet_Easy_Read.md#p13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039329** (BR66_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-039329.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5561476085208611`**<br>• **Card Discretionary Block Data** = **`29112016855552923910`**<br>• **Encrypted PIN Block Data** = **`849299CDC20031F9D3375C0592A96C3D44AF`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`393291`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 365](<../../../../30_11_11_full_run/deluxe_ebt/test_cases/test_cases.jsonl#L365>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-039122`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 response → Table 034 (K-034); request Segment 111 → Table 049.**<br><br>Worklist main A7 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** Table 034 (K-034) returned per the rule's request condition<br><br>**Recorded review:** `5448a292`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/deluxe_ebt/Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039122** (BR66_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-039122.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 response → Table 034 (K-034); request Segment 111 → Table 049`<br><br>**Step 2: What the test data sends / setup.** `Request Table 049 = 021C (sub-table 02 only); the response is not part of the test data` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 034 (K-034) returned per the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-039122`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 response → Table 038 (K-038); request Segment 111 → Table 049.**<br><br>Worklist main A8 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** Table 038 (K-038) returned per the rule's request condition<br><br>**Recorded review:** `60502434`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/deluxe_ebt/Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039122** (BR66_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-039122.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 response → Table 038 (K-038); request Segment 111 → Table 049`<br><br>**Step 2: What the test data sends / setup.** `Request Table 049 = 021C (sub-table 02 only); the response is not part of the test data` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 038 (K-038) returned per the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-039122`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 response → Table 039 (K-039); request Segment 111 → Table 049.**<br><br>Worklist main A9 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** Table 039 (K-039) returned per the rule's request condition<br><br>**Recorded review:** `e52a8a9f`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/deluxe_ebt/Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039122** (BR66_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-039122.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 response → Table 039 (K-039); request Segment 111 → Table 049`<br><br>**Step 2: What the test data sends / setup.** `Request Table 049 = 021C (sub-table 02 only); the response is not part of the test data` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 039 (K-039) returned per the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-039122`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 response → Table 044 (K-044); request Segment 111 → Table 049.**<br><br>Worklist main A10 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** Table 044 (K-044) returned per the rule's request condition<br><br>**Recorded review:** `e823fe5e`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/deluxe_ebt/Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039122** (BR66_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-039122.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 response → Table 044 (K-044); request Segment 111 → Table 049`<br><br>**Step 2: What the test data sends / setup.** `Request Table 049 = 021C (sub-table 02 only); the response is not part of the test data` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 044 (K-044) returned per the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-039122`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 response → Table 045 (K-045); request Segment 111 → Table 049.**<br><br>Worklist main A11 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** Table 045 (K-045) returned per the rule's request condition<br><br>**Recorded review:** `247fe8b6`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/deluxe_ebt/Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039122** (BR66_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-039122.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 response → Table 045 (K-045); request Segment 111 → Table 049`<br><br>**Step 2: What the test data sends / setup.** `Request Table 049 = 021C (sub-table 02 only); the response is not part of the test data` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 045 (K-045) returned per the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-039122`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 response → Table 046 (K-046); request Segment 111 → Table 049.**<br><br>Worklist main A12 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** Table 046 (K-046) returned per the rule's request condition<br><br>**Recorded review:** `39c69dc1`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/deluxe_ebt/Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039122** (BR66_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-039122.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 response → Table 046 (K-046); request Segment 111 → Table 049`<br><br>**Step 2: What the test data sends / setup.** `Request Table 049 = 021C (sub-table 02 only); the response is not part of the test data` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 046 (K-046) returned per the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-039122`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 response → Table 047 (K-047); request Segment 111 → Table 049.**<br><br>Worklist main A13 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** Table 047 (K-047) returned per the rule's request condition<br><br>**Recorded review:** `85d2ea7a`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/deluxe_ebt/Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039122** (BR66_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-039122.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 response → Table 047 (K-047); request Segment 111 → Table 049`<br><br>**Step 2: What the test data sends / setup.** `Request Table 049 = 021C (sub-table 02 only); the response is not part of the test data` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 047 (K-047) returned per the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-039193`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals Request: card bucket count/amount does not match the transactions of the flow.**<br><br>Worklist main C3 (30-11): Opened all three steps: Merchandise Return 1500 then its Void; CODE-RULE-052 gives no count/amount effect for a Void of a Merchandise Return, so whether the bucket nets to nothing is for the SME.<br><br>**Action:** Validator: leave out the EF bucket (net zero after the void)<br><br>**Recorded review:** `7cba1bc7`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/deluxe_ebt/Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039193** (BR66_TS9_TC6)<br>**Name:** *"BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return → Void of a Merchandise Return → Totals Request<br>**File:** `TD-TC-039193.step1.return.json`, `TD-TC-039193.step2.void-return.json`, `TD-TC-039193.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 3 Totals Request → Segment 105 card bucket EF`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): Opened all three steps: Merchandise Return 1500 then its Void; CODE-RULE-052 gives no count/amount effect for a Void of a Merchandise Return, so whether the bucket nets to nothing is for the SME. ⚠️<br><br>**Step 4: Action.** Validator: leave out the EF bucket (net zero after the void)

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-039021`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): Opened the test case: it accepts 0 or 2 with no stated host setup; precedent G-14 - several acceptable codes without a host setup is for the SME.<br><br>**Action:** One expected Response Code<br><br>**Recorded review:** `1f2a2a2e`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/deluxe_ebt/Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039021** (BR66_TS3_TC33)<br>**Name:** *"BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-039021.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case → expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `acceptable_values 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): Opened the test case: it accepts 0 or 2 with no stated host setup; precedent G-14 - several acceptable codes without a host setup is for the SME. ⚠️<br><br>**Step 4: Action.** One expected Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-039122`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): Opened the Credential on File test data (Table 005 = 101): only a 4-digit expiry is sent and the compendium states no expiry format for entry mode 10.<br><br>**Action:** Expiry format for stored credentials (entry mode 10) to confirm with BUYPASS<br><br>**Recorded review:** `c988f332`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/deluxe_ebt/Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039122** (BR66_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-039122.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Card Discretionary Block Data (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `0927` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): Opened the Credential on File test data (Table 005 = 101): only a 4-digit expiry is sent and the compendium states no expiry format for entry mode 10. ⚠️<br><br>**Step 4: Action.** Expiry format for stored credentials (entry mode 10) to confirm with BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-039194`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C9 (30-11): Opened the return and totals files: a Merchandise Return counts +count/-amount but ATL105 defines no sign for the totals amounts; the sidecar declares the totals as awaited client values.<br><br>**Action:** Sign of a negative net amount in the Totals Request (not stated by ATL105)<br><br>**Recorded review:** `15954794`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/deluxe_ebt/Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039194** (BR66_TS9_TC7)<br>**Name:** *"BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-039194.step1.return.json`, `TD-TC-039194.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Totals Request → Segment 105 card bucket`<br><br>**Step 2: What the test data sends / setup.** `Merchandise Return 1500, then totals EF count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): Opened the return and totals files: a Merchandise Return counts +count/-amount but ATL105 defines no sign for the totals amounts; the sidecar declares the totals as awaited client values. ⚠️<br><br>**Step 4: Action.** Sign of a negative net amount in the Totals Request (not stated by ATL105)

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**25 TCs** (Main)<br>TC-038925 → TD-TC-038925.step1.purchase.json, TD-TC-038925.step2.timeout-reversal.json<br>TC-038960 → TD-TC-038960.step1.purchase.json, TD-TC-038960.step2.reversal.json<br>TC-038962 → TD-TC-038962.step1.purchase.json, TD-TC-038962.step2.timeout-reversal.json<br>TC-038996 → TD-TC-038996.step1.purchase.json, TD-TC-038996.step2.reversal.json<br>TC-038998 → TD-TC-038998.step1.purchase.json, TD-TC-038998.step2.timeout-reversal.json<br>TC-039035 → TD-TC-039035.step1.purchase.json, TD-TC-039035.step2.reversal.json<br>TC-039037 → TD-TC-039037.step1.purchase.json, TD-TC-039037.step2.timeout-reversal.json<br>TC-039068 → TD-TC-039068.step1.purchase.json, TD-TC-039068.step2.reversal.json<br>TC-039070 → TD-TC-039070.step1.purchase.json, TD-TC-039070.step2.timeout-reversal.json<br>TC-039101 → TD-TC-039101.step1.purchase.json, TD-TC-039101.step2.reversal.json<br>TC-039103 → TD-TC-039103.step1.purchase.json, TD-TC-039103.step2.timeout-reversal.json<br>TC-039134 → TD-TC-039134.step1.purchase.json, TD-TC-039134.step2.reversal.json<br>TC-039136 → TD-TC-039136.step1.purchase.json, TD-TC-039136.step2.timeout-reversal.json<br>TC-039167 → TD-TC-039167.step1.purchase.json, TD-TC-039167.step2.reversal.json<br>TC-039169 → TD-TC-039169.step1.purchase.json, TD-TC-039169.step2.timeout-reversal.json<br>TC-039190 → TD-TC-039190.step1.return.json, TD-TC-039190.step2.void-return.json<br>TC-039199 → TD-TC-039199.step1.return.json, TD-TC-039199.step2.void-return.json<br>TC-039209 → TD-TC-039209.step1.return.json, TD-TC-039209.step2.void-return.json<br>TC-039217 → TD-TC-039217.step1.return.json, TD-TC-039217.step2.void-return.json<br>TC-039225 → TD-TC-039225.step1.return.json, TD-TC-039225.step2.void-return.json<br>TC-039233 → TD-TC-039233.step1.return.json, TD-TC-039233.step2.void-return.json<br>TC-039241 → TD-TC-039241.step1.return.json, TD-TC-039241.step2.void-return.json<br>TC-039249 → TD-TC-039249.step1.return.json, TD-TC-039249.step2.void-return.json<br>TC-039321 → TD-TC-039321.json<br>TC-039328 → TD-TC-039328.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/deluxe_ebt/Deluxe_EBT_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038925** (BR66_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-038925.step1.purchase.json`, `TD-TC-038925.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-038925.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-038922`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): Opened the test data: Card Type 073 is listed in Appendix E 2b as 'EBT food stamps' and fits this brand; the validator's only reason is 'not 020 (Credit)', which no ATL105 rule requires.<br><br>**Conclusion:** Transaction Type (Appendix G) + Card Type 073 (EBT food stamps, Appendix E 2b)<br><br>**Recorded review:** `83808733`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/deluxe_ebt/Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038922** (BR66_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-038922.step1.purchase.json`, `TD-TC-038922.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Prompt Code (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0073 / 8073` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): Opened the test data: Card Type 073 is listed in Appendix E 2b as 'EBT food stamps' and fits this brand; the validator's only reason is 'not 020 (Credit)', which no ATL105 rule requires.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Transaction Type (Appendix G) + Card Type 073 (EBT food stamps, Appendix E 2b)

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-039020`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): Opened the test case and data; ATL105 Chapter 10 section 10.5.3 (Supported Transaction Types) lists the supported transactions for this card program without Mail/Phone Reversal, so the premise is in ATL105 (outside the compendium, G-09).<br><br>**Conclusion:** Negative premise stated in ATL105<br><br>**Recorded review:** `fef20eb1`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/deluxe_ebt/Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039020** (BR66_TS3_TC32)<br>**Name:** *"BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Deluxe EBT card (transaction not supported) → declined<br>**File:** `TD-TC-039020.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case → test_objective (Mail/Phone Reversal, Transaction Type C)`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal sent on a Deluxe EBT card, expected decline` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): Opened the test case and data; ATL105 Chapter 10 section 10.5.3 (Supported Transaction Types) lists the supported transactions for this card program without Mail/Phone Reversal, so the premise is in ATL105 (outside the compendium, G-09).<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Negative premise stated in ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-038910`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): Opened the test data: Card Type 073 is listed in Appendix E 2b as 'EBT food stamps' and fits this brand; the validator's only reason is 'not 020 (Credit)', which no ATL105 rule requires.<br><br>**Conclusion:** Transaction Type (Appendix G) + Card Type 073 (EBT food stamps, Appendix E 2b)<br><br>**Recorded review:** `b500c18a`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/deluxe_ebt/Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038910** (BR66_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-038910.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Prompt Code (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0073` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): Opened the test data: Card Type 073 is listed in Appendix E 2b as 'EBT food stamps' and fits this brand; the validator's only reason is 'not 020 (Credit)', which no ATL105 rule requires.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Transaction Type (Appendix G) + Card Type 073 (EBT food stamps, Appendix E 2b)

</td>
</tr>
</tbody>
</table>
