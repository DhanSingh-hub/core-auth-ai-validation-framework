# Run Set 30-11-2026: Defect Sheet (Wright Express Fleet, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/wright_express_fleet/test_cases/test_cases.jsonl>) (525 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/wright_express_fleet/test_data>) (850 files)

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

**Main:** `atl105-full-generated-1363a01707`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `wright_express_fleet:main:20261201-160925-8e35ce` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** BLOCKED 2 · FAIL 523

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [Wright_Express_Fleet_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/wright_express_fleet/Wright_Express_Fleet_Defect_Demo_Sheet.md>) · easy-read: [Wright_Express_Fleet_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/wright_express_fleet/Wright_Express_Fleet_Defect_Sheet_Easy_Read.md>)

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

1-10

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

11-15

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

16-32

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

33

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

§ Main: all 15 finalized easy-read defect cards

</td>
<td align="left" valign="top">

1-15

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

16-32

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (1 results)

</td>
<td align="left" valign="top">

33

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

6 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 4 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `wright_express_fleet@20261201-160925-8e35ce`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**59 TCs** (Main)<br>TC-043880 → TD-TC-043880.step1.purchase.json, TD-TC-043880.step2.reversal.json<br>TC-043881 → TD-TC-043881.step1.purchase.json, TD-TC-043881.step2.reversal.json<br>TC-043882 → TD-TC-043882.step1.purchase.json, TD-TC-043882.step2.timeout-reversal.json<br>TC-043883 → TD-TC-043883.step1.purchase.json, TD-TC-043883.step2.timeout-reversal.json<br>TC-043888 → TD-TC-043888.step1.purchase.json, TD-TC-043888.step2.reversal.json<br>TC-043889 → TD-TC-043889.step1.purchase.json, TD-TC-043889.step2.timeout-reversal.json<br>TC-043890 → TD-TC-043890.step1.purchase.json, TD-TC-043890.step2.timeout-reversal.json, TD-TC-043890.step3.timeout-reversal.json<br>TC-043891 → TD-TC-043891.step1.purchase.json, TD-TC-043891.step2.timeout-reversal.json<br>TC-043892 → TD-TC-043892.step1.purchase.json, TD-TC-043892.step2.timeout-reversal.json<br>TC-043893 → TD-TC-043893.step1.purchase.json, TD-TC-043893.step2.timeout-reversal.json<br>TC-043894 → TD-TC-043894.step1.purchase.json, TD-TC-043894.step2.timeout-reversal.json, TD-TC-043894.step3.timeout-reversal.json, TD-TC-043894.step4.timeout-reversal.json<br>TC-043895 → TD-TC-043895.step1.purchase.json, TD-TC-043895.step2.reversal.json, TD-TC-043895.step3.totals.json<br>TC-043913 → TD-TC-043913.step1.purchase.json, TD-TC-043913.step2.reversal.json<br>TC-043914 → TD-TC-043914.step1.purchase.json, TD-TC-043914.step2.reversal.json<br>TC-043915 → TD-TC-043915.step1.purchase.json, TD-TC-043915.step2.timeout-reversal.json<br>TC-043916 → TD-TC-043916.step1.purchase.json, TD-TC-043916.step2.timeout-reversal.json<br>TC-043921 → TD-TC-043921.step1.purchase.json, TD-TC-043921.step2.reversal.json<br>TC-043922 → TD-TC-043922.step1.purchase.json, TD-TC-043922.step2.timeout-reversal.json<br>TC-043923 → TD-TC-043923.step1.purchase.json, TD-TC-043923.step2.timeout-reversal.json, TD-TC-043923.step3.timeout-reversal.json<br>TC-043924 → TD-TC-043924.step1.purchase.json, TD-TC-043924.step2.timeout-reversal.json<br>TC-043925 → TD-TC-043925.step1.purchase.json, TD-TC-043925.step2.timeout-reversal.json<br>TC-043926 → TD-TC-043926.step1.purchase.json, TD-TC-043926.step2.timeout-reversal.json<br>TC-043927 → TD-TC-043927.step1.purchase.json, TD-TC-043927.step2.timeout-reversal.json, TD-TC-043927.step3.timeout-reversal.json, TD-TC-043927.step4.timeout-reversal.json<br>TC-043928 → TD-TC-043928.step1.purchase.json, TD-TC-043928.step2.reversal.json, TD-TC-043928.step3.totals.json<br>TC-043946 → TD-TC-043946.step1.purchase.json, TD-TC-043946.step2.reversal.json<br>TC-043947 → TD-TC-043947.step1.purchase.json, TD-TC-043947.step2.reversal.json<br>TC-043948 → TD-TC-043948.step1.purchase.json, TD-TC-043948.step2.timeout-reversal.json<br>TC-043949 → TD-TC-043949.step1.purchase.json, TD-TC-043949.step2.timeout-reversal.json<br>TC-043953 → TD-TC-043953.step1.purchase.json, TD-TC-043953.step2.reversal.json<br>TC-043954 → TD-TC-043954.step1.purchase.json, TD-TC-043954.step2.timeout-reversal.json<br>TC-043955 → TD-TC-043955.step1.purchase.json, TD-TC-043955.step2.timeout-reversal.json, TD-TC-043955.step3.timeout-reversal.json<br>TC-043956 → TD-TC-043956.step1.purchase.json, TD-TC-043956.step2.timeout-reversal.json<br>TC-043957 → TD-TC-043957.step1.purchase.json, TD-TC-043957.step2.timeout-reversal.json<br>TC-043958 → TD-TC-043958.step1.purchase.json, TD-TC-043958.step2.timeout-reversal.json<br>TC-043959 → TD-TC-043959.step1.purchase.json, TD-TC-043959.step2.timeout-reversal.json, TD-TC-043959.step3.timeout-reversal.json, TD-TC-043959.step4.timeout-reversal.json<br>TC-043960 → TD-TC-043960.step1.purchase.json, TD-TC-043960.step2.reversal.json, TD-TC-043960.step3.totals.json<br>TC-044059 → TD-TC-044059.step1.auth-only.json, TD-TC-044059.step2.completion.json, TD-TC-044059.step3.reversal.json<br>TC-044060 → TD-TC-044060.step1.auth-only.json, TD-TC-044060.step2.completion.json, TD-TC-044060.step3.timeout-reversal.json<br>TC-044071 → TD-TC-044071.step1.auth-only.json, TD-TC-044071.step2.completion.json, TD-TC-044071.step3.reversal.json<br>TC-044072 → TD-TC-044072.step1.auth-only.json, TD-TC-044072.step2.completion.json, TD-TC-044072.step3.timeout-reversal.json<br>TC-044083 → TD-TC-044083.step1.auth-only.json, TD-TC-044083.step2.completion.json, TD-TC-044083.step3.reversal.json<br>TC-044084 → TD-TC-044084.step1.auth-only.json, TD-TC-044084.step2.completion.json, TD-TC-044084.step3.timeout-reversal.json<br>TC-044139 → TD-TC-044139.step1.return.json, TD-TC-044139.step2.void-return.json<br>TC-044140 → TD-TC-044140.step1.return.json, TD-TC-044140.step2.void-return.json<br>TC-044141 → TD-TC-044141.step1.return.json, TD-TC-044141.step2.void-return.json<br>TC-044142 → TD-TC-044142.step1.return.json, TD-TC-044142.step2.void-return.json, TD-TC-044142.step3.void-return.json<br>TC-044143 → TD-TC-044143.step1.return.json, TD-TC-044143.step2.void-return.json, TD-TC-044143.step3.totals.json<br>TC-044147 → TD-TC-044147.step1.return.json, TD-TC-044147.step2.void-return.json<br>TC-044148 → TD-TC-044148.step1.return.json, TD-TC-044148.step2.void-return.json<br>TC-044149 → TD-TC-044149.step1.return.json, TD-TC-044149.step2.void-return.json<br>TC-044150 → TD-TC-044150.step1.return.json, TD-TC-044150.step2.void-return.json, TD-TC-044150.step3.void-return.json<br>TC-044151 → TD-TC-044151.step1.return.json, TD-TC-044151.step2.void-return.json, TD-TC-044151.step3.totals.json<br>TC-044155 → TD-TC-044155.step1.return.json, TD-TC-044155.step2.void-return.json<br>TC-044156 → TD-TC-044156.step1.return.json, TD-TC-044156.step2.void-return.json<br>TC-044157 → TD-TC-044157.step1.return.json, TD-TC-044157.step2.void-return.json<br>TC-044158 → TD-TC-044158.step1.return.json, TD-TC-044158.step2.void-return.json, TD-TC-044158.step3.void-return.json<br>TC-044159 → TD-TC-044159.step1.return.json, TD-TC-044159.step2.void-return.json, TD-TC-044159.step3.totals.json<br>TC-044191 → TD-TC-044191.step1.purchase.json, TD-TC-044191.step2.reversal.json, TD-TC-044191.step3.reversal.json<br>TC-044194 → TD-TC-044194.step1.purchase.json, TD-TC-044194.step2.reversal.json, TD-TC-044194.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0728' (July 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2807'; the file repeats '0728', which read as YYMM is month '28' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 2807 (YYMM)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/wright_express_fleet/Wright_Express_Fleet_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043880** (BR78_TS5_TC11)<br>**Name:** *"BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-043880.step1.purchase.json`, `TD-TC-043880.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-043880.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5565613114253798`**<br>• **Card Discretionary Block Data** = **`0728`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`438801`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-043880.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5565613114253798`**<br>• **Card Discretionary Block Data** = **`0728`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`ZLK809`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0728' (July 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2807'; the file repeats '0728', which read as YYMM is month '28' - not a valid month. ❌<br>• **Actual** = `0728` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `2807` - the expiry as YYMM (the original's MMYY `0728` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 2807 (YYMM)<br><br>**Check by hand:** step 2, [TD-TC-043880.step2.reversal.json line 15](<../../../../30_11_11_full_run/wright_express_fleet/test_data/TD-TC-043880.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**24 TCs** (Main)<br>TC-044010 → TD-TC-044010.step1.auth-only.json, TD-TC-044010.step2.completion.json, TD-TC-044010.step3.totals.json<br>TC-044011 → TD-TC-044011.step1.auth-only.json, TD-TC-044011.step2.totals.json<br>TC-044025 → TD-TC-044025.step1.auth-only.json, TD-TC-044025.step2.completion.json, TD-TC-044025.step3.totals.json<br>TC-044026 → TD-TC-044026.step1.auth-only.json, TD-TC-044026.step2.totals.json<br>TC-044039 → TD-TC-044039.step1.auth-only.json, TD-TC-044039.step2.completion.json, TD-TC-044039.step3.totals.json<br>TC-044040 → TD-TC-044040.step1.auth-only.json, TD-TC-044040.step2.totals.json<br>TC-044051 → TD-TC-044051.step1.auth-only.json, TD-TC-044051.step2.completion.json, TD-TC-044051.step3.totals.json<br>TC-044052 → TD-TC-044052.step1.auth-only.json, TD-TC-044052.step2.totals.json<br>TC-044063 → TD-TC-044063.step1.auth-only.json, TD-TC-044063.step2.completion.json, TD-TC-044063.step3.totals.json<br>TC-044064 → TD-TC-044064.step1.auth-only.json, TD-TC-044064.step2.totals.json<br>TC-044075 → TD-TC-044075.step1.auth-only.json, TD-TC-044075.step2.completion.json, TD-TC-044075.step3.totals.json<br>TC-044076 → TD-TC-044076.step1.auth-only.json, TD-TC-044076.step2.totals.json<br>TC-044087 → TD-TC-044087.step1.auth-only.json, TD-TC-044087.step2.completion.json, TD-TC-044087.step3.totals.json<br>TC-044088 → TD-TC-044088.step1.auth-only.json, TD-TC-044088.step2.totals.json<br>TC-044099 → TD-TC-044099.step1.auth-only.json, TD-TC-044099.step2.completion.json, TD-TC-044099.step3.totals.json<br>TC-044100 → TD-TC-044100.step1.auth-only.json, TD-TC-044100.step2.totals.json<br>TC-044108 → TD-TC-044108.step1.return.json, TD-TC-044108.step2.void-return.json, TD-TC-044108.step3.totals.json<br>TC-044117 → TD-TC-044117.step1.return.json, TD-TC-044117.step2.void-return.json, TD-TC-044117.step3.totals.json<br>TC-044127 → TD-TC-044127.step1.return.json, TD-TC-044127.step2.void-return.json, TD-TC-044127.step3.totals.json<br>TC-044135 → TD-TC-044135.step1.return.json, TD-TC-044135.step2.void-return.json, TD-TC-044135.step3.totals.json<br>TC-044143 → TD-TC-044143.step1.return.json, TD-TC-044143.step2.void-return.json, TD-TC-044143.step3.totals.json<br>TC-044151 → TD-TC-044151.step1.return.json, TD-TC-044151.step2.void-return.json, TD-TC-044151.step3.totals.json<br>TC-044159 → TD-TC-044159.step1.return.json, TD-TC-044159.step2.void-return.json, TD-TC-044159.step3.totals.json<br>TC-044167 → TD-TC-044167.step1.return.json, TD-TC-044167.step2.void-return.json, TD-TC-044167.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Review:** ❌ confirmed for this example (high confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** count 00001, amount 00001500, grand total 00001500<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.232** (printed 12-18): definition of Segment 105 12.6 Totals Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=232>)<br>
**CODE-RULE-052** (compendium p.292) [AI review]: "Local totals: Purchase +count/+amount" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=292>)<br>
**CODE-RULE-052** (compendium p.292): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=292>)<br>
**CODE-RULE-053** (compendium p.292): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=292>)<br>
**SEG-RULE-058** (compendium p.39): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=39>)<br>
**SEG-RULE-059** (compendium p.39): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=39>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/wright_express_fleet/Wright_Express_Fleet_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044010** (BR78_TS9_TC12)<br>**Name:** *"BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-044010.step1.auth-only.json`, `TD-TC-044010.step2.completion.json`, `TD-TC-044010.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-044010.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `001`<br>• **Account Number** = **`5533494266094424`**<br>• **Card Discretionary Block Data** = **`31042011066333119912`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`440101`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-044010.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5533494266094424`**<br>• **Card Discretionary Block Data** = **`3104`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`440101`**<br>• **Approval Number** = **`OX09K6`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-044010.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`T2IHZ4IA`**<br>• **Software Version** = **`MNFK89VK`**<br>• **Firmware Version** = **`OLWHUSWV`**<br>• **Sequence Number** = **`440102`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`FL  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-044010.step3.totals.json line 5](<../../../../30_11_11_full_run/wright_express_fleet/test_data/TD-TC-044010.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**157 TCs** (Main)<br>TC-043738 → TD-TC-043738.step1.purchase.json, TD-TC-043738.step2.reversal.json<br>TC-043739 → TD-TC-043739.step1.purchase.json, TD-TC-043739.step2.timeout-reversal.json<br>TC-043740 → TD-TC-043740.step1.purchase.json, TD-TC-043740.step2.timeout-reversal.json<br>TC-043747 → TD-TC-043747.step1.purchase.json, TD-TC-043747.step2.timeout-reversal.json, TD-TC-043747.step3.timeout-reversal.json<br>TC-043748 → TD-TC-043748.step1.purchase.json, TD-TC-043748.step2.timeout-reversal.json<br>TC-043773 → TD-TC-043773.step1.purchase.json, TD-TC-043773.step2.reversal.json<br>TC-043774 → TD-TC-043774.step1.purchase.json, TD-TC-043774.step2.reversal.json<br>TC-043775 → TD-TC-043775.step1.purchase.json, TD-TC-043775.step2.timeout-reversal.json<br>TC-043776 → TD-TC-043776.step1.purchase.json, TD-TC-043776.step2.timeout-reversal.json<br>TC-043784 → TD-TC-043784.step1.purchase.json, TD-TC-043784.step2.timeout-reversal.json, TD-TC-043784.step3.timeout-reversal.json<br>TC-043785 → TD-TC-043785.step1.purchase.json, TD-TC-043785.step2.timeout-reversal.json<br>TC-043808 → TD-TC-043808.step1.purchase.json, TD-TC-043808.step2.reversal.json<br>TC-043809 → TD-TC-043809.step1.purchase.json, TD-TC-043809.step2.reversal.json<br>TC-043810 → TD-TC-043810.step1.purchase.json, TD-TC-043810.step2.timeout-reversal.json<br>TC-043811 → TD-TC-043811.step1.purchase.json, TD-TC-043811.step2.timeout-reversal.json<br>TC-043818 → TD-TC-043818.step1.purchase.json, TD-TC-043818.step2.timeout-reversal.json, TD-TC-043818.step3.timeout-reversal.json<br>TC-043819 → TD-TC-043819.step1.purchase.json, TD-TC-043819.step2.timeout-reversal.json<br>TC-043831 → TD-TC-043831.json<br>TC-043833 → TD-TC-043833.json<br>TC-043847 → TD-TC-043847.step1.purchase.json, TD-TC-043847.step2.reversal.json<br>TC-043848 → TD-TC-043848.step1.purchase.json, TD-TC-043848.step2.reversal.json<br>TC-043849 → TD-TC-043849.step1.purchase.json, TD-TC-043849.step2.timeout-reversal.json<br>TC-043850 → TD-TC-043850.step1.purchase.json, TD-TC-043850.step2.timeout-reversal.json<br>TC-043857 → TD-TC-043857.step1.purchase.json, TD-TC-043857.step2.timeout-reversal.json, TD-TC-043857.step3.timeout-reversal.json<br>TC-043858 → TD-TC-043858.step1.purchase.json, TD-TC-043858.step2.timeout-reversal.json<br>TC-043880 → TD-TC-043880.step1.purchase.json, TD-TC-043880.step2.reversal.json<br>TC-043881 → TD-TC-043881.step1.purchase.json, TD-TC-043881.step2.reversal.json<br>TC-043882 → TD-TC-043882.step1.purchase.json, TD-TC-043882.step2.timeout-reversal.json<br>TC-043883 → TD-TC-043883.step1.purchase.json, TD-TC-043883.step2.timeout-reversal.json<br>TC-043890 → TD-TC-043890.step1.purchase.json, TD-TC-043890.step2.timeout-reversal.json, TD-TC-043890.step3.timeout-reversal.json<br>TC-043891 → TD-TC-043891.step1.purchase.json, TD-TC-043891.step2.timeout-reversal.json<br>TC-043913 → TD-TC-043913.step1.purchase.json, TD-TC-043913.step2.reversal.json<br>TC-043914 → TD-TC-043914.step1.purchase.json, TD-TC-043914.step2.reversal.json<br>TC-043915 → TD-TC-043915.step1.purchase.json, TD-TC-043915.step2.timeout-reversal.json<br>TC-043916 → TD-TC-043916.step1.purchase.json, TD-TC-043916.step2.timeout-reversal.json<br>TC-043923 → TD-TC-043923.step1.purchase.json, TD-TC-043923.step2.timeout-reversal.json, TD-TC-043923.step3.timeout-reversal.json<br>TC-043924 → TD-TC-043924.step1.purchase.json, TD-TC-043924.step2.timeout-reversal.json<br>TC-043946 → TD-TC-043946.step1.purchase.json, TD-TC-043946.step2.reversal.json<br>TC-043947 → TD-TC-043947.step1.purchase.json, TD-TC-043947.step2.reversal.json<br>TC-043948 → TD-TC-043948.step1.purchase.json, TD-TC-043948.step2.timeout-reversal.json<br>TC-043949 → TD-TC-043949.step1.purchase.json, TD-TC-043949.step2.timeout-reversal.json<br>TC-043955 → TD-TC-043955.step1.purchase.json, TD-TC-043955.step2.timeout-reversal.json, TD-TC-043955.step3.timeout-reversal.json<br>TC-043956 → TD-TC-043956.step1.purchase.json, TD-TC-043956.step2.timeout-reversal.json<br>TC-043979 → TD-TC-043979.step1.purchase.json, TD-TC-043979.step2.reversal.json<br>TC-043980 → TD-TC-043980.step1.purchase.json, TD-TC-043980.step2.reversal.json<br>TC-043981 → TD-TC-043981.step1.purchase.json, TD-TC-043981.step2.timeout-reversal.json<br>TC-043982 → TD-TC-043982.step1.purchase.json, TD-TC-043982.step2.timeout-reversal.json<br>TC-043989 → TD-TC-043989.step1.purchase.json, TD-TC-043989.step2.timeout-reversal.json, TD-TC-043989.step3.timeout-reversal.json<br>TC-043990 → TD-TC-043990.step1.purchase.json, TD-TC-043990.step2.timeout-reversal.json<br>TC-044001 → TD-TC-044001.step1.auth-only.json, TD-TC-044001.step2.completion.json<br>TC-044002 → TD-TC-044002.step1.auth-only.json, TD-TC-044002.step2.completion.json<br>TC-044013 → TD-TC-044013.step1.auth-only.json, TD-TC-044013.step2.completion.json<br>TC-044014 → TD-TC-044014.json<br>TC-044016 → TD-TC-044016.step1.auth-only.json, TD-TC-044016.step2.completion.json<br>TC-044017 → TD-TC-044017.step1.auth-only.json, TD-TC-044017.step2.completion.json<br>TC-044028 → TD-TC-044028.step1.auth-only.json, TD-TC-044028.step2.completion.json<br>TC-044029 → TD-TC-044029.json<br>TC-044032 → TD-TC-044032.step1.auth-only.json, TD-TC-044032.step2.completion.json<br>TC-044033 → TD-TC-044033.step1.auth-only.json, TD-TC-044033.step2.completion.json<br>TC-044041 → TD-TC-044041.step1.auth-only.json, TD-TC-044041.step2.completion.json<br>TC-044042 → TD-TC-044042.json<br>TC-044044 → TD-TC-044044.step1.auth-only.json, TD-TC-044044.step2.completion.json<br>TC-044045 → TD-TC-044045.step1.auth-only.json, TD-TC-044045.step2.completion.json<br>TC-044053 → TD-TC-044053.step1.auth-only.json, TD-TC-044053.step2.completion.json<br>TC-044054 → TD-TC-044054.json<br>TC-044056 → TD-TC-044056.step1.auth-only.json, TD-TC-044056.step2.completion.json<br>TC-044057 → TD-TC-044057.step1.auth-only.json, TD-TC-044057.step2.completion.json<br>TC-044065 → TD-TC-044065.step1.auth-only.json, TD-TC-044065.step2.completion.json<br>TC-044066 → TD-TC-044066.json<br>TC-044068 → TD-TC-044068.step1.auth-only.json, TD-TC-044068.step2.completion.json<br>TC-044069 → TD-TC-044069.step1.auth-only.json, TD-TC-044069.step2.completion.json<br>TC-044077 → TD-TC-044077.step1.auth-only.json, TD-TC-044077.step2.completion.json<br>TC-044078 → TD-TC-044078.json<br>TC-044080 → TD-TC-044080.step1.auth-only.json, TD-TC-044080.step2.completion.json<br>TC-044081 → TD-TC-044081.step1.auth-only.json, TD-TC-044081.step2.completion.json<br>TC-044089 → TD-TC-044089.step1.auth-only.json, TD-TC-044089.step2.completion.json<br>TC-044090 → TD-TC-044090.json<br>TC-044092 → TD-TC-044092.step1.auth-only.json, TD-TC-044092.step2.completion.json<br>TC-044093 → TD-TC-044093.step1.auth-only.json, TD-TC-044093.step2.completion.json<br>TC-044101 → TD-TC-044101.step1.auth-only.json, TD-TC-044101.step2.completion.json<br>TC-044102 → TD-TC-044102.json<br>TC-044104 → TD-TC-044104.step1.return.json, TD-TC-044104.step2.void-return.json<br>TC-044105 → TD-TC-044105.step1.return.json, TD-TC-044105.step2.void-return.json<br>TC-044107 → TD-TC-044107.step1.return.json, TD-TC-044107.step2.void-return.json, TD-TC-044107.step3.void-return.json<br>TC-044111 → TD-TC-044111.json<br>TC-044113 → TD-TC-044113.step1.return.json, TD-TC-044113.step2.void-return.json<br>TC-044114 → TD-TC-044114.step1.return.json, TD-TC-044114.step2.void-return.json<br>TC-044116 → TD-TC-044116.step1.return.json, TD-TC-044116.step2.void-return.json, TD-TC-044116.step3.void-return.json<br>TC-044120 → TD-TC-044120.json<br>TC-044123 → TD-TC-044123.step1.return.json, TD-TC-044123.step2.void-return.json<br>TC-044124 → TD-TC-044124.step1.return.json, TD-TC-044124.step2.void-return.json<br>TC-044126 → TD-TC-044126.step1.return.json, TD-TC-044126.step2.void-return.json, TD-TC-044126.step3.void-return.json<br>TC-044129 → TD-TC-044129.json<br>TC-044131 → TD-TC-044131.step1.return.json, TD-TC-044131.step2.void-return.json<br>TC-044132 → TD-TC-044132.step1.return.json, TD-TC-044132.step2.void-return.json<br>TC-044134 → TD-TC-044134.step1.return.json, TD-TC-044134.step2.void-return.json, TD-TC-044134.step3.void-return.json<br>TC-044137 → TD-TC-044137.json<br>TC-044139 → TD-TC-044139.step1.return.json, TD-TC-044139.step2.void-return.json<br>TC-044140 → TD-TC-044140.step1.return.json, TD-TC-044140.step2.void-return.json<br>TC-044142 → TD-TC-044142.step1.return.json, TD-TC-044142.step2.void-return.json, TD-TC-044142.step3.void-return.json<br>TC-044145 → TD-TC-044145.json<br>TC-044147 → TD-TC-044147.step1.return.json, TD-TC-044147.step2.void-return.json<br>TC-044148 → TD-TC-044148.step1.return.json, TD-TC-044148.step2.void-return.json<br>TC-044150 → TD-TC-044150.step1.return.json, TD-TC-044150.step2.void-return.json, TD-TC-044150.step3.void-return.json<br>TC-044153 → TD-TC-044153.json<br>TC-044155 → TD-TC-044155.step1.return.json, TD-TC-044155.step2.void-return.json<br>TC-044156 → TD-TC-044156.step1.return.json, TD-TC-044156.step2.void-return.json<br>TC-044158 → TD-TC-044158.step1.return.json, TD-TC-044158.step2.void-return.json, TD-TC-044158.step3.void-return.json<br>TC-044161 → TD-TC-044161.json<br>TC-044163 → TD-TC-044163.step1.return.json, TD-TC-044163.step2.void-return.json<br>TC-044164 → TD-TC-044164.step1.return.json, TD-TC-044164.step2.void-return.json<br>TC-044166 → TD-TC-044166.step1.return.json, TD-TC-044166.step2.void-return.json, TD-TC-044166.step3.void-return.json<br>TC-044169 → TD-TC-044169.json<br>TC-044178 → TD-TC-044178.step1.purchase.json, TD-TC-044178.step2.reversal.json, TD-TC-044178.step3.reversal.json<br>TC-044179 → TD-TC-044179.json<br>TC-044181 → TD-TC-044181.step1.purchase.json, TD-TC-044181.step2.reversal.json, TD-TC-044181.step3.reversal.json<br>TC-044182 → TD-TC-044182.json<br>TC-044185 → TD-TC-044185.step1.purchase.json, TD-TC-044185.step2.reversal.json, TD-TC-044185.step3.reversal.json<br>TC-044186 → TD-TC-044186.json<br>TC-044188 → TD-TC-044188.step1.purchase.json, TD-TC-044188.step2.reversal.json, TD-TC-044188.step3.reversal.json<br>TC-044189 → TD-TC-044189.json<br>TC-044191 → TD-TC-044191.step1.purchase.json, TD-TC-044191.step2.reversal.json, TD-TC-044191.step3.reversal.json<br>TC-044192 → TD-TC-044192.json<br>TC-044194 → TD-TC-044194.step1.purchase.json, TD-TC-044194.step2.reversal.json, TD-TC-044194.step3.reversal.json<br>TC-044195 → TD-TC-044195.json<br>TC-044197 → TD-TC-044197.step1.purchase.json, TD-TC-044197.step2.reversal.json, TD-TC-044197.step3.reversal.json<br>TC-044198 → TD-TC-044198.json<br>TC-044201 → TD-TC-044201.json<br>TC-044204 → TD-TC-044204.json<br>TC-044207 → TD-TC-044207.json<br>TC-044210 → TD-TC-044210.json<br>TC-044213 → TD-TC-044213.json<br>TC-044216 → TD-TC-044216.json<br>TC-044219 → TD-TC-044219.json<br>TC-044227 → TD-TC-044227.json<br>TC-044229 → TD-TC-044229.json<br>TC-044230 → TD-TC-044230.json<br>TC-044231 → TD-TC-044231.json<br>TC-044232 → TD-TC-044232.json<br>TC-044233 → TD-TC-044233.json<br>TC-044234 → TD-TC-044234.json<br>TC-044235 → TD-TC-044235.json<br>TC-044236 → TD-TC-044236.json<br>TC-044237 → TD-TC-044237.json<br>TC-044238 → TD-TC-044238.json<br>TC-044239 → TD-TC-044239.json<br>TC-044240 → TD-TC-044240.json<br>TC-044241 → TD-TC-044241.json<br>TC-044242 → TD-TC-044242.json<br>TC-044243 → TD-TC-044243.json<br>TC-044244 → TD-TC-044244.json<br>TC-044245 → TD-TC-044245.json<br>TC-044247 → TD-TC-044247.json<br>TC-044251 → TD-TC-044251.json<br>TC-044252 → TD-TC-044252.json<br>TC-044253 → TD-TC-044253.json<br>TC-044254 → TD-TC-044254.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-043737.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/wright_express_fleet/Wright_Express_Fleet_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043738** (BR78_TS1_TC20)<br>**Name:** *"BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-043738.step1.purchase.json`, `TD-TC-043738.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-043738.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5533286463840462`**<br>• **Card Discretionary Block Data** = **`29072012170941979812`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`437381`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-043738.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5533286463840462`**<br>• **Card Discretionary Block Data** = **`2907`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`437381`**<br>• **Approval Number** = **`OP79J7`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-043738.step1.purchase.json line 10](<../../../../30_11_11_full_run/wright_express_fleet/test_data/TD-TC-043738.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**15 TCs** (Main)<br>TC-043946 → TD-TC-043946.step1.purchase.json, TD-TC-043946.step2.reversal.json<br>TC-043947 → TD-TC-043947.step1.purchase.json, TD-TC-043947.step2.reversal.json<br>TC-043948 → TD-TC-043948.step1.purchase.json, TD-TC-043948.step2.timeout-reversal.json<br>TC-043949 → TD-TC-043949.step1.purchase.json, TD-TC-043949.step2.timeout-reversal.json<br>TC-043955 → TD-TC-043955.step1.purchase.json, TD-TC-043955.step2.timeout-reversal.json, TD-TC-043955.step3.timeout-reversal.json<br>TC-043956 → TD-TC-043956.step1.purchase.json, TD-TC-043956.step2.timeout-reversal.json<br>TC-044080 → TD-TC-044080.step1.auth-only.json, TD-TC-044080.step2.completion.json<br>TC-044081 → TD-TC-044081.step1.auth-only.json, TD-TC-044081.step2.completion.json<br>TC-044089 → TD-TC-044089.step1.auth-only.json, TD-TC-044089.step2.completion.json<br>TC-044090 → TD-TC-044090.json<br>TC-044155 → TD-TC-044155.step1.return.json, TD-TC-044155.step2.void-return.json<br>TC-044156 → TD-TC-044156.step1.return.json, TD-TC-044156.step2.void-return.json<br>TC-044158 → TD-TC-044158.step1.return.json, TD-TC-044158.step2.void-return.json, TD-TC-044158.step3.void-return.json<br>TC-044161 → TD-TC-044161.json<br>TC-044254 → TD-TC-044254.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/wright_express_fleet/Wright_Express_Fleet_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043946** (BR78_TS7_TC12)<br>**Name:** *"BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-043946.step1.purchase.json`, `TD-TC-043946.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-043946.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5532399282955204`**<br>• **Card Discretionary Block Data** = **`0928`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`439461`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-043946.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5532399282955204`**<br>• **Card Discretionary Block Data** = **`0928`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`6PIQ8K`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-043946.step1.purchase.json line 58](<../../../../30_11_11_full_run/wright_express_fleet/test_data/TD-TC-043946.step1.purchase.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-044227 → TD-TC-044227.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Table 005 length is wrong (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Table 005 length is wrong (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '' is declared, but the table data 'AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA#' is 982 characters long.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** 982<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.243** (printed 12-29), Section 12.10 Variable Information Data Segment: "Identifies the length of Variable Information (Element No. 113)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243>)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243>)<br>
**ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548>)<br>
**Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=228>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/wright_express_fleet/Wright_Express_Fleet_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044227** (BR78_TS10_TC2)<br>**Name:** *"BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only Variable Information contains a character outside its character type (AN) → declined"*<br>**Goal:** Variable Information contains a character outside its character type (AN)<br>**File:** `TD-TC-044227.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `001`<br>• **Account Number** = **`5564821816247007`**<br>• **Card Discretionary Block Data** = **`32012015591768953712`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`442271`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `1018`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **empty**, Data = **`AAAAAAAAAAAA…`** (982 characters) ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '' is declared, but the table data 'AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA#' is 982 characters long. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = 982<br><br>**Corrected version.** 982<br><br>**Check by hand:** step 1, [TD-TC-044227.json line 58](<../../../../30_11_11_full_run/wright_express_fleet/test_data/TD-TC-044227.json#L58>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-044254 → TD-TC-044254.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.561** (printed Appendix I-19), Appendix I. Variable Information Data Layouts - POS Condition Code (Table 030): "Required for all EMV transactions, all internet based transactions (Ex: Mobile Commerce, ecommerce and In App), and all Credential on File transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=561>)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243>)<br>
**ATL105 2026-3, PDF p.561** (printed Appendix I-19): definition of Table 030 POS Condition Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=561>)<br>
**Compendium p.232**: Table 030 POS Condition Code, the table in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=232>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/wright_express_fleet/Wright_Express_Fleet_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044254** (BR78_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined"*<br>**Goal:** Enhanced Fleet Request (segment 145) omitted where p.561 requires it<br>**File:** `TD-TC-044254.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5567952295749176`**<br>• **Card Discretionary Block Data** = **`0830`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`442541`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-044254.json line 58](<../../../../30_11_11_full_run/wright_express_fleet/test_data/TD-TC-044254.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**364 TCs** (Main)<br>TC-043725 → TD-TC-043725.json<br>TC-043726 → TD-TC-043726.json<br>TC-043727 → TD-TC-043727.json<br>TC-043728 → TD-TC-043728.json<br>TC-043729 → TD-TC-043729.json<br>TC-043730 → TD-TC-043730.json<br>TC-043731 → TD-TC-043731.json<br>TC-043732 → TD-TC-043732.json<br>TC-043733 → TD-TC-043733.json<br>TC-043734 → TD-TC-043734.json<br>TC-043735 → TD-TC-043735.json<br>TC-043736 → TD-TC-043736.json<br>TC-043741 → TD-TC-043741.json<br>TC-043742 → TD-TC-043742.json<br>TC-043743 → TD-TC-043743.json<br>TC-043744 → TD-TC-043744.json<br>TC-043745 → TD-TC-043745.step1.purchase.json, TD-TC-043745.step2.reversal.json<br>TC-043746 → TD-TC-043746.step1.purchase.json, TD-TC-043746.step2.timeout-reversal.json<br>TC-043749 → TD-TC-043749.step1.purchase.json, TD-TC-043749.step2.timeout-reversal.json<br>TC-043750 → TD-TC-043750.step1.purchase.json, TD-TC-043750.step2.timeout-reversal.json<br>TC-043751 → TD-TC-043751.step1.purchase.json, TD-TC-043751.step2.timeout-reversal.json, TD-TC-043751.step3.timeout-reversal.json, TD-TC-043751.step4.timeout-reversal.json<br>TC-043752 → TD-TC-043752.step1.purchase.json, TD-TC-043752.step2.reversal.json, TD-TC-043752.step3.totals.json<br>TC-043753 → TD-TC-043753.step1.purchase.json, TD-TC-043753.step2.totals.json<br>TC-043754 → TD-TC-043754.json<br>TC-043755 → TD-TC-043755.json<br>TC-043756 → TD-TC-043756.json<br>TC-043757 → TD-TC-043757.json<br>TC-043758 → TD-TC-043758.json<br>TC-043759 → TD-TC-043759.json<br>TC-043760 → TD-TC-043760.json<br>TC-043761 → TD-TC-043761.json<br>TC-043762 → TD-TC-043762.json<br>TC-043763 → TD-TC-043763.json<br>TC-043764 → TD-TC-043764.json<br>TC-043765 → TD-TC-043765.json<br>TC-043766 → TD-TC-043766.json<br>TC-043767 → TD-TC-043767.json<br>TC-043768 → TD-TC-043768.json<br>TC-043769 → TD-TC-043769.json<br>TC-043770 → TD-TC-043770.json<br>TC-043771 → TD-TC-043771.json<br>TC-043772 → TD-TC-043772.json<br>TC-043777 → TD-TC-043777.json<br>TC-043778 → TD-TC-043778.json<br>TC-043779 → TD-TC-043779.json<br>TC-043780 → TD-TC-043780.json<br>TC-043781 → TD-TC-043781.json<br>TC-043782 → TD-TC-043782.step1.purchase.json, TD-TC-043782.step2.reversal.json<br>TC-043783 → TD-TC-043783.step1.purchase.json, TD-TC-043783.step2.timeout-reversal.json<br>TC-043786 → TD-TC-043786.step1.purchase.json, TD-TC-043786.step2.timeout-reversal.json<br>TC-043787 → TD-TC-043787.step1.purchase.json, TD-TC-043787.step2.timeout-reversal.json<br>TC-043788 → TD-TC-043788.step1.purchase.json, TD-TC-043788.step2.timeout-reversal.json, TD-TC-043788.step3.timeout-reversal.json, TD-TC-043788.step4.timeout-reversal.json<br>TC-043789 → TD-TC-043789.step1.purchase.json, TD-TC-043789.step2.reversal.json, TD-TC-043789.step3.totals.json<br>TC-043790 → TD-TC-043790.step1.purchase.json, TD-TC-043790.step2.totals.json<br>TC-043791 → TD-TC-043791.json<br>TC-043792 → TD-TC-043792.json<br>TC-043793 → TD-TC-043793.json<br>TC-043794 → TD-TC-043794.json<br>TC-043795 → TD-TC-043795.step1.purchase.json, TD-TC-043795.step2.reversal.json<br>TC-043796 → TD-TC-043796.json<br>TC-043797 → TD-TC-043797.json<br>TC-043798 → TD-TC-043798.json<br>TC-043799 → TD-TC-043799.json<br>TC-043800 → TD-TC-043800.json<br>TC-043801 → TD-TC-043801.json<br>TC-043803 → TD-TC-043803.json<br>TC-043804 → TD-TC-043804.json<br>TC-043805 → TD-TC-043805.json<br>TC-043806 → TD-TC-043806.json<br>TC-043812 → TD-TC-043812.json<br>TC-043814 → TD-TC-043814.json<br>TC-043815 → TD-TC-043815.json<br>TC-043816 → TD-TC-043816.step1.purchase.json, TD-TC-043816.step2.reversal.json<br>TC-043817 → TD-TC-043817.step1.purchase.json, TD-TC-043817.step2.timeout-reversal.json<br>TC-043820 → TD-TC-043820.step1.purchase.json, TD-TC-043820.step2.timeout-reversal.json<br>TC-043821 → TD-TC-043821.step1.purchase.json, TD-TC-043821.step2.timeout-reversal.json<br>TC-043822 → TD-TC-043822.step1.purchase.json, TD-TC-043822.step2.timeout-reversal.json, TD-TC-043822.step3.timeout-reversal.json, TD-TC-043822.step4.timeout-reversal.json<br>TC-043823 → TD-TC-043823.step1.purchase.json, TD-TC-043823.step2.reversal.json, TD-TC-043823.step3.totals.json<br>TC-043824 → TD-TC-043824.step1.purchase.json, TD-TC-043824.step2.totals.json<br>TC-043825 → TD-TC-043825.json<br>TC-043826 → TD-TC-043826.json<br>TC-043827 → TD-TC-043827.json<br>TC-043829 → TD-TC-043829.json<br>TC-043830 → TD-TC-043830.json<br>TC-043832 → TD-TC-043832.json<br>TC-043834 → TD-TC-043834.json<br>TC-043835 → TD-TC-043835.json<br>TC-043836 → TD-TC-043836.json<br>TC-043837 → TD-TC-043837.json<br>TC-043838 → TD-TC-043838.json<br>TC-043839 → TD-TC-043839.json<br>TC-043840 → TD-TC-043840.json<br>TC-043842 → TD-TC-043842.json<br>TC-043843 → TD-TC-043843.json<br>TC-043844 → TD-TC-043844.json<br>TC-043845 → TD-TC-043845.json<br>TC-043851 → TD-TC-043851.json<br>TC-043853 → TD-TC-043853.json<br>TC-043854 → TD-TC-043854.json<br>TC-043855 → TD-TC-043855.step1.purchase.json, TD-TC-043855.step2.reversal.json<br>TC-043856 → TD-TC-043856.step1.purchase.json, TD-TC-043856.step2.timeout-reversal.json<br>TC-043859 → TD-TC-043859.step1.purchase.json, TD-TC-043859.step2.timeout-reversal.json<br>TC-043860 → TD-TC-043860.step1.purchase.json, TD-TC-043860.step2.timeout-reversal.json<br>TC-043861 → TD-TC-043861.step1.purchase.json, TD-TC-043861.step2.timeout-reversal.json, TD-TC-043861.step3.timeout-reversal.json, TD-TC-043861.step4.timeout-reversal.json<br>TC-043862 → TD-TC-043862.step1.purchase.json, TD-TC-043862.step2.reversal.json, TD-TC-043862.step3.totals.json<br>TC-043863 → TD-TC-043863.step1.purchase.json, TD-TC-043863.step2.totals.json<br>TC-043864 → TD-TC-043864.json<br>TC-043865 → TD-TC-043865.json<br>TC-043866 → TD-TC-043866.json<br>TC-043868 → TD-TC-043868.json<br>TC-043869 → TD-TC-043869.json<br>TC-043870 → TD-TC-043870.json<br>TC-043871 → TD-TC-043871.json<br>TC-043872 → TD-TC-043872.json<br>TC-043873 → TD-TC-043873.json<br>TC-043875 → TD-TC-043875.json<br>TC-043876 → TD-TC-043876.json<br>TC-043877 → TD-TC-043877.json<br>TC-043878 → TD-TC-043878.json<br>TC-043884 → TD-TC-043884.json<br>TC-043886 → TD-TC-043886.json<br>TC-043887 → TD-TC-043887.json<br>TC-043888 → TD-TC-043888.step1.purchase.json, TD-TC-043888.step2.reversal.json<br>TC-043889 → TD-TC-043889.step1.purchase.json, TD-TC-043889.step2.timeout-reversal.json<br>TC-043892 → TD-TC-043892.step1.purchase.json, TD-TC-043892.step2.timeout-reversal.json<br>TC-043893 → TD-TC-043893.step1.purchase.json, TD-TC-043893.step2.timeout-reversal.json<br>TC-043894 → TD-TC-043894.step1.purchase.json, TD-TC-043894.step2.timeout-reversal.json, TD-TC-043894.step3.timeout-reversal.json, TD-TC-043894.step4.timeout-reversal.json<br>TC-043895 → TD-TC-043895.step1.purchase.json, TD-TC-043895.step2.reversal.json, TD-TC-043895.step3.totals.json<br>TC-043896 → TD-TC-043896.step1.purchase.json, TD-TC-043896.step2.totals.json<br>TC-043897 → TD-TC-043897.json<br>TC-043898 → TD-TC-043898.json<br>TC-043899 → TD-TC-043899.json<br>TC-043901 → TD-TC-043901.json<br>TC-043902 → TD-TC-043902.json<br>TC-043903 → TD-TC-043903.json<br>TC-043904 → TD-TC-043904.json<br>TC-043905 → TD-TC-043905.json<br>TC-043906 → TD-TC-043906.json<br>TC-043908 → TD-TC-043908.json<br>TC-043909 → TD-TC-043909.json<br>TC-043910 → TD-TC-043910.json<br>TC-043911 → TD-TC-043911.json<br>TC-043917 → TD-TC-043917.json<br>TC-043919 → TD-TC-043919.json<br>TC-043920 → TD-TC-043920.json<br>TC-043921 → TD-TC-043921.step1.purchase.json, TD-TC-043921.step2.reversal.json<br>TC-043922 → TD-TC-043922.step1.purchase.json, TD-TC-043922.step2.timeout-reversal.json<br>TC-043925 → TD-TC-043925.step1.purchase.json, TD-TC-043925.step2.timeout-reversal.json<br>TC-043926 → TD-TC-043926.step1.purchase.json, TD-TC-043926.step2.timeout-reversal.json<br>TC-043927 → TD-TC-043927.step1.purchase.json, TD-TC-043927.step2.timeout-reversal.json, TD-TC-043927.step3.timeout-reversal.json, TD-TC-043927.step4.timeout-reversal.json<br>TC-043928 → TD-TC-043928.step1.purchase.json, TD-TC-043928.step2.reversal.json, TD-TC-043928.step3.totals.json<br>TC-043929 → TD-TC-043929.step1.purchase.json, TD-TC-043929.step2.totals.json<br>TC-043930 → TD-TC-043930.json<br>TC-043931 → TD-TC-043931.json<br>TC-043932 → TD-TC-043932.json<br>TC-043934 → TD-TC-043934.json<br>TC-043935 → TD-TC-043935.json<br>TC-043936 → TD-TC-043936.json<br>TC-043937 → TD-TC-043937.json<br>TC-043938 → TD-TC-043938.json<br>TC-043939 → TD-TC-043939.json<br>TC-043941 → TD-TC-043941.json<br>TC-043942 → TD-TC-043942.json<br>TC-043943 → TD-TC-043943.json<br>TC-043944 → TD-TC-043944.json<br>TC-043950 → TD-TC-043950.json<br>TC-043951 → TD-TC-043951.json<br>TC-043952 → TD-TC-043952.json<br>TC-043953 → TD-TC-043953.step1.purchase.json, TD-TC-043953.step2.reversal.json<br>TC-043954 → TD-TC-043954.step1.purchase.json, TD-TC-043954.step2.timeout-reversal.json<br>TC-043957 → TD-TC-043957.step1.purchase.json, TD-TC-043957.step2.timeout-reversal.json<br>TC-043958 → TD-TC-043958.step1.purchase.json, TD-TC-043958.step2.timeout-reversal.json<br>TC-043959 → TD-TC-043959.step1.purchase.json, TD-TC-043959.step2.timeout-reversal.json, TD-TC-043959.step3.timeout-reversal.json, TD-TC-043959.step4.timeout-reversal.json<br>TC-043960 → TD-TC-043960.step1.purchase.json, TD-TC-043960.step2.reversal.json, TD-TC-043960.step3.totals.json<br>TC-043961 → TD-TC-043961.step1.purchase.json, TD-TC-043961.step2.totals.json<br>TC-043962 → TD-TC-043962.json<br>TC-043963 → TD-TC-043963.json<br>TC-043966 → TD-TC-043966.json<br>TC-043967 → TD-TC-043967.json<br>TC-043968 → TD-TC-043968.json<br>TC-043969 → TD-TC-043969.json<br>TC-043970 → TD-TC-043970.json<br>TC-043971 → TD-TC-043971.json<br>TC-043972 → TD-TC-043972.json<br>TC-043974 → TD-TC-043974.json<br>TC-043975 → TD-TC-043975.json<br>TC-043976 → TD-TC-043976.json<br>TC-043977 → TD-TC-043977.json<br>TC-043983 → TD-TC-043983.json<br>TC-043985 → TD-TC-043985.json<br>TC-043986 → TD-TC-043986.json<br>TC-043987 → TD-TC-043987.step1.purchase.json, TD-TC-043987.step2.reversal.json<br>TC-043988 → TD-TC-043988.step1.purchase.json, TD-TC-043988.step2.timeout-reversal.json<br>TC-043991 → TD-TC-043991.step1.purchase.json, TD-TC-043991.step2.timeout-reversal.json<br>TC-043992 → TD-TC-043992.step1.purchase.json, TD-TC-043992.step2.timeout-reversal.json<br>TC-043993 → TD-TC-043993.step1.purchase.json, TD-TC-043993.step2.timeout-reversal.json, TD-TC-043993.step3.timeout-reversal.json, TD-TC-043993.step4.timeout-reversal.json<br>TC-043994 → TD-TC-043994.step1.purchase.json, TD-TC-043994.step2.reversal.json, TD-TC-043994.step3.totals.json<br>TC-043995 → TD-TC-043995.step1.purchase.json, TD-TC-043995.step2.totals.json<br>TC-043996 → TD-TC-043996.json<br>TC-043997 → TD-TC-043997.json<br>TC-043998 → TD-TC-043998.json<br>TC-044000 → TD-TC-044000.json<br>TC-044003 → TD-TC-044003.step1.auth-only.json, TD-TC-044003.step2.completion.json<br>TC-044004 → TD-TC-044004.step1.auth-only.json, TD-TC-044004.step2.completion.json, TD-TC-044004.step3.reversal.json<br>TC-044005 → TD-TC-044005.step1.auth-only.json, TD-TC-044005.step2.completion.json, TD-TC-044005.step3.timeout-reversal.json<br>TC-044006 → TD-TC-044006.step1.auth-only.json, TD-TC-044006.step2.completion.json<br>TC-044007 → TD-TC-044007.step1.auth-only.json, TD-TC-044007.step2.completion.json<br>TC-044008 → TD-TC-044008.step1.auth-only.json, TD-TC-044008.step2.completion.json<br>TC-044009 → TD-TC-044009.step1.auth-only.json, TD-TC-044009.step2.completion.json<br>TC-044010 → TD-TC-044010.step1.auth-only.json, TD-TC-044010.step2.completion.json, TD-TC-044010.step3.totals.json<br>TC-044011 → TD-TC-044011.step1.auth-only.json, TD-TC-044011.step2.totals.json<br>TC-044012 → TD-TC-044012.json<br>TC-044015 → TD-TC-044015.json<br>TC-044018 → TD-TC-044018.step1.auth-only.json, TD-TC-044018.step2.completion.json<br>TC-044019 → TD-TC-044019.step1.auth-only.json, TD-TC-044019.step2.completion.json, TD-TC-044019.step3.reversal.json<br>TC-044020 → TD-TC-044020.step1.auth-only.json, TD-TC-044020.step2.completion.json, TD-TC-044020.step3.timeout-reversal.json<br>TC-044021 → TD-TC-044021.step1.auth-only.json, TD-TC-044021.step2.completion.json<br>TC-044022 → TD-TC-044022.step1.auth-only.json, TD-TC-044022.step2.completion.json<br>TC-044023 → TD-TC-044023.step1.auth-only.json, TD-TC-044023.step2.completion.json<br>TC-044024 → TD-TC-044024.step1.auth-only.json, TD-TC-044024.step2.completion.json<br>TC-044025 → TD-TC-044025.step1.auth-only.json, TD-TC-044025.step2.completion.json, TD-TC-044025.step3.totals.json<br>TC-044026 → TD-TC-044026.step1.auth-only.json, TD-TC-044026.step2.totals.json<br>TC-044027 → TD-TC-044027.json<br>TC-044030 → TD-TC-044030.step1.auth-only.json, TD-TC-044030.step2.completion.json<br>TC-044031 → TD-TC-044031.json<br>TC-044034 → TD-TC-044034.step1.auth-only.json, TD-TC-044034.step2.completion.json<br>TC-044035 → TD-TC-044035.step1.auth-only.json, TD-TC-044035.step2.completion.json, TD-TC-044035.step3.reversal.json<br>TC-044036 → TD-TC-044036.step1.auth-only.json, TD-TC-044036.step2.completion.json, TD-TC-044036.step3.timeout-reversal.json<br>TC-044037 → TD-TC-044037.step1.auth-only.json, TD-TC-044037.step2.completion.json<br>TC-044038 → TD-TC-044038.step1.auth-only.json, TD-TC-044038.step2.completion.json<br>TC-044039 → TD-TC-044039.step1.auth-only.json, TD-TC-044039.step2.completion.json, TD-TC-044039.step3.totals.json<br>TC-044040 → TD-TC-044040.step1.auth-only.json, TD-TC-044040.step2.totals.json<br>TC-044043 → TD-TC-044043.json<br>TC-044046 → TD-TC-044046.step1.auth-only.json, TD-TC-044046.step2.completion.json<br>TC-044047 → TD-TC-044047.step1.auth-only.json, TD-TC-044047.step2.completion.json, TD-TC-044047.step3.reversal.json<br>TC-044048 → TD-TC-044048.step1.auth-only.json, TD-TC-044048.step2.completion.json, TD-TC-044048.step3.timeout-reversal.json<br>TC-044049 → TD-TC-044049.step1.auth-only.json, TD-TC-044049.step2.completion.json<br>TC-044050 → TD-TC-044050.step1.auth-only.json, TD-TC-044050.step2.completion.json<br>TC-044051 → TD-TC-044051.step1.auth-only.json, TD-TC-044051.step2.completion.json, TD-TC-044051.step3.totals.json<br>TC-044052 → TD-TC-044052.step1.auth-only.json, TD-TC-044052.step2.totals.json<br>TC-044055 → TD-TC-044055.json<br>TC-044058 → TD-TC-044058.step1.auth-only.json, TD-TC-044058.step2.completion.json<br>TC-044059 → TD-TC-044059.step1.auth-only.json, TD-TC-044059.step2.completion.json, TD-TC-044059.step3.reversal.json<br>TC-044060 → TD-TC-044060.step1.auth-only.json, TD-TC-044060.step2.completion.json, TD-TC-044060.step3.timeout-reversal.json<br>TC-044061 → TD-TC-044061.step1.auth-only.json, TD-TC-044061.step2.completion.json<br>TC-044062 → TD-TC-044062.step1.auth-only.json, TD-TC-044062.step2.completion.json<br>TC-044063 → TD-TC-044063.step1.auth-only.json, TD-TC-044063.step2.completion.json, TD-TC-044063.step3.totals.json<br>TC-044064 → TD-TC-044064.step1.auth-only.json, TD-TC-044064.step2.totals.json<br>TC-044067 → TD-TC-044067.json<br>TC-044070 → TD-TC-044070.step1.auth-only.json, TD-TC-044070.step2.completion.json<br>TC-044071 → TD-TC-044071.step1.auth-only.json, TD-TC-044071.step2.completion.json, TD-TC-044071.step3.reversal.json<br>TC-044072 → TD-TC-044072.step1.auth-only.json, TD-TC-044072.step2.completion.json, TD-TC-044072.step3.timeout-reversal.json<br>TC-044073 → TD-TC-044073.step1.auth-only.json, TD-TC-044073.step2.completion.json<br>TC-044074 → TD-TC-044074.step1.auth-only.json, TD-TC-044074.step2.completion.json<br>TC-044075 → TD-TC-044075.step1.auth-only.json, TD-TC-044075.step2.completion.json, TD-TC-044075.step3.totals.json<br>TC-044076 → TD-TC-044076.step1.auth-only.json, TD-TC-044076.step2.totals.json<br>TC-044079 → TD-TC-044079.json<br>TC-044082 → TD-TC-044082.step1.auth-only.json, TD-TC-044082.step2.completion.json<br>TC-044083 → TD-TC-044083.step1.auth-only.json, TD-TC-044083.step2.completion.json, TD-TC-044083.step3.reversal.json<br>TC-044084 → TD-TC-044084.step1.auth-only.json, TD-TC-044084.step2.completion.json, TD-TC-044084.step3.timeout-reversal.json<br>TC-044085 → TD-TC-044085.step1.auth-only.json, TD-TC-044085.step2.completion.json<br>TC-044086 → TD-TC-044086.step1.auth-only.json, TD-TC-044086.step2.completion.json<br>TC-044087 → TD-TC-044087.step1.auth-only.json, TD-TC-044087.step2.completion.json, TD-TC-044087.step3.totals.json<br>TC-044088 → TD-TC-044088.step1.auth-only.json, TD-TC-044088.step2.totals.json<br>TC-044091 → TD-TC-044091.json<br>TC-044094 → TD-TC-044094.step1.auth-only.json, TD-TC-044094.step2.completion.json<br>TC-044095 → TD-TC-044095.step1.auth-only.json, TD-TC-044095.step2.completion.json, TD-TC-044095.step3.reversal.json<br>TC-044096 → TD-TC-044096.step1.auth-only.json, TD-TC-044096.step2.completion.json, TD-TC-044096.step3.timeout-reversal.json<br>TC-044097 → TD-TC-044097.step1.auth-only.json, TD-TC-044097.step2.completion.json<br>TC-044098 → TD-TC-044098.step1.auth-only.json, TD-TC-044098.step2.completion.json<br>TC-044099 → TD-TC-044099.step1.auth-only.json, TD-TC-044099.step2.completion.json, TD-TC-044099.step3.totals.json<br>TC-044100 → TD-TC-044100.step1.auth-only.json, TD-TC-044100.step2.totals.json<br>TC-044103 → TD-TC-044103.json<br>TC-044106 → TD-TC-044106.step1.return.json, TD-TC-044106.step2.void-return.json<br>TC-044108 → TD-TC-044108.step1.return.json, TD-TC-044108.step2.void-return.json, TD-TC-044108.step3.totals.json<br>TC-044109 → TD-TC-044109.step1.return.json, TD-TC-044109.step2.totals.json<br>TC-044110 → TD-TC-044110.json<br>TC-044112 → TD-TC-044112.json<br>TC-044115 → TD-TC-044115.step1.return.json, TD-TC-044115.step2.void-return.json<br>TC-044117 → TD-TC-044117.step1.return.json, TD-TC-044117.step2.void-return.json, TD-TC-044117.step3.totals.json<br>TC-044118 → TD-TC-044118.step1.return.json, TD-TC-044118.step2.totals.json<br>TC-044119 → TD-TC-044119.json<br>TC-044121 → TD-TC-044121.step1.return.json, TD-TC-044121.step2.void-return.json<br>TC-044122 → TD-TC-044122.json<br>TC-044125 → TD-TC-044125.step1.return.json, TD-TC-044125.step2.void-return.json<br>TC-044127 → TD-TC-044127.step1.return.json, TD-TC-044127.step2.void-return.json, TD-TC-044127.step3.totals.json<br>TC-044128 → TD-TC-044128.step1.return.json, TD-TC-044128.step2.totals.json<br>TC-044130 → TD-TC-044130.json<br>TC-044133 → TD-TC-044133.step1.return.json, TD-TC-044133.step2.void-return.json<br>TC-044135 → TD-TC-044135.step1.return.json, TD-TC-044135.step2.void-return.json, TD-TC-044135.step3.totals.json<br>TC-044136 → TD-TC-044136.step1.return.json, TD-TC-044136.step2.totals.json<br>TC-044138 → TD-TC-044138.json<br>TC-044141 → TD-TC-044141.step1.return.json, TD-TC-044141.step2.void-return.json<br>TC-044143 → TD-TC-044143.step1.return.json, TD-TC-044143.step2.void-return.json, TD-TC-044143.step3.totals.json<br>TC-044144 → TD-TC-044144.step1.return.json, TD-TC-044144.step2.totals.json<br>TC-044146 → TD-TC-044146.json<br>TC-044149 → TD-TC-044149.step1.return.json, TD-TC-044149.step2.void-return.json<br>TC-044151 → TD-TC-044151.step1.return.json, TD-TC-044151.step2.void-return.json, TD-TC-044151.step3.totals.json<br>TC-044152 → TD-TC-044152.step1.return.json, TD-TC-044152.step2.totals.json<br>TC-044154 → TD-TC-044154.json<br>TC-044157 → TD-TC-044157.step1.return.json, TD-TC-044157.step2.void-return.json<br>TC-044159 → TD-TC-044159.step1.return.json, TD-TC-044159.step2.void-return.json, TD-TC-044159.step3.totals.json<br>TC-044160 → TD-TC-044160.step1.return.json, TD-TC-044160.step2.totals.json<br>TC-044162 → TD-TC-044162.json<br>TC-044165 → TD-TC-044165.step1.return.json, TD-TC-044165.step2.void-return.json<br>TC-044167 → TD-TC-044167.step1.return.json, TD-TC-044167.step2.void-return.json, TD-TC-044167.step3.totals.json<br>TC-044168 → TD-TC-044168.step1.return.json, TD-TC-044168.step2.totals.json<br>TC-044170 → TD-TC-044170.json<br>TC-044171 → TD-TC-044171.json<br>TC-044172 → TD-TC-044172.json<br>TC-044173 → TD-TC-044173.json<br>TC-044174 → TD-TC-044174.json<br>TC-044175 → TD-TC-044175.json<br>TC-044176 → TD-TC-044176.json<br>TC-044177 → TD-TC-044177.json<br>TC-044180 → TD-TC-044180.json<br>TC-044183 → TD-TC-044183.json<br>TC-044187 → TD-TC-044187.json<br>TC-044190 → TD-TC-044190.json<br>TC-044193 → TD-TC-044193.json<br>TC-044196 → TD-TC-044196.json<br>TC-044199 → TD-TC-044199.json<br>TC-044200 → TD-TC-044200.json<br>TC-044202 → TD-TC-044202.json<br>TC-044203 → TD-TC-044203.json<br>TC-044205 → TD-TC-044205.json<br>TC-044206 → TD-TC-044206.json<br>TC-044208 → TD-TC-044208.json<br>TC-044209 → TD-TC-044209.json<br>TC-044211 → TD-TC-044211.json<br>TC-044212 → TD-TC-044212.json<br>TC-044214 → TD-TC-044214.json<br>TC-044215 → TD-TC-044215.json<br>TC-044217 → TD-TC-044217.json<br>TC-044218 → TD-TC-044218.json<br>TC-044220 → TD-TC-044220.json<br>TC-044221 → TD-TC-044221.json<br>TC-044222 → TD-TC-044222.json<br>TC-044223 → TD-TC-044223.json<br>TC-044224 → TD-TC-044224.json<br>TC-044225 → TD-TC-044225.json<br>TC-044226 → TD-TC-044226.json<br>TC-044255 → TD-TC-044255.json<br>TC-044256 → TD-TC-044256.json<br>TC-044257 → TD-TC-044257.json<br>TC-044258 → TD-TC-044258.json<br>TC-044259 → TD-TC-044259.json<br>TC-044260 → TD-TC-044260.json<br>TC-044261 → TD-TC-044261.json<br>TC-044262 → TD-TC-044262.json<br>TC-044263 → TD-TC-044263.json<br>TC-044264 → TD-TC-044264.json<br>TC-044265 → TD-TC-044265.json<br>TC-044266 → TD-TC-044266.json<br>TC-044267 → TD-TC-044267.json<br>TC-044268 → TD-TC-044268.json<br>TC-044269 → TD-TC-044269.json<br>TC-044270 → TD-TC-044270.json<br>TC-044271 → TD-TC-044271.json<br>TC-044272 → TD-TC-044272.json<br>TC-044273 → TD-TC-044273.json<br>TC-044274 → TD-TC-044274.json<br>TC-044275 → TD-TC-044275.json<br>TC-044276 → TD-TC-044276.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-043724.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/wright_express_fleet/Wright_Express_Fleet_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043725** (BR78_TS1_TC7)<br>**Name:** *"BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-043725.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5532651827594488`**<br>• **Card Discretionary Block Data** = **`32062013469758437812`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`437251`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `051`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• Table `006` **Currency Code**: Length = **`003`**, Data = **`840`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-043725.json line 10](<../../../../30_11_11_full_run/wright_express_fleet/test_data/TD-TC-043725.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**40 TCs** (Main)<br>TC-043753 → TD-TC-043753.step1.purchase.json, TD-TC-043753.step2.totals.json<br>TC-043790 → TD-TC-043790.step1.purchase.json, TD-TC-043790.step2.totals.json<br>TC-043824 → TD-TC-043824.step1.purchase.json, TD-TC-043824.step2.totals.json<br>TC-043863 → TD-TC-043863.step1.purchase.json, TD-TC-043863.step2.totals.json<br>TC-043896 → TD-TC-043896.step1.purchase.json, TD-TC-043896.step2.totals.json<br>TC-043929 → TD-TC-043929.step1.purchase.json, TD-TC-043929.step2.totals.json<br>TC-043961 → TD-TC-043961.step1.purchase.json, TD-TC-043961.step2.totals.json<br>TC-043995 → TD-TC-043995.step1.purchase.json, TD-TC-043995.step2.totals.json<br>TC-044010 → TD-TC-044010.step1.auth-only.json, TD-TC-044010.step2.completion.json, TD-TC-044010.step3.totals.json<br>TC-044011 → TD-TC-044011.step1.auth-only.json, TD-TC-044011.step2.totals.json<br>TC-044025 → TD-TC-044025.step1.auth-only.json, TD-TC-044025.step2.completion.json, TD-TC-044025.step3.totals.json<br>TC-044026 → TD-TC-044026.step1.auth-only.json, TD-TC-044026.step2.totals.json<br>TC-044039 → TD-TC-044039.step1.auth-only.json, TD-TC-044039.step2.completion.json, TD-TC-044039.step3.totals.json<br>TC-044040 → TD-TC-044040.step1.auth-only.json, TD-TC-044040.step2.totals.json<br>TC-044051 → TD-TC-044051.step1.auth-only.json, TD-TC-044051.step2.completion.json, TD-TC-044051.step3.totals.json<br>TC-044052 → TD-TC-044052.step1.auth-only.json, TD-TC-044052.step2.totals.json<br>TC-044063 → TD-TC-044063.step1.auth-only.json, TD-TC-044063.step2.completion.json, TD-TC-044063.step3.totals.json<br>TC-044064 → TD-TC-044064.step1.auth-only.json, TD-TC-044064.step2.totals.json<br>TC-044075 → TD-TC-044075.step1.auth-only.json, TD-TC-044075.step2.completion.json, TD-TC-044075.step3.totals.json<br>TC-044076 → TD-TC-044076.step1.auth-only.json, TD-TC-044076.step2.totals.json<br>TC-044087 → TD-TC-044087.step1.auth-only.json, TD-TC-044087.step2.completion.json, TD-TC-044087.step3.totals.json<br>TC-044088 → TD-TC-044088.step1.auth-only.json, TD-TC-044088.step2.totals.json<br>TC-044099 → TD-TC-044099.step1.auth-only.json, TD-TC-044099.step2.completion.json, TD-TC-044099.step3.totals.json<br>TC-044100 → TD-TC-044100.step1.auth-only.json, TD-TC-044100.step2.totals.json<br>TC-044108 → TD-TC-044108.step1.return.json, TD-TC-044108.step2.void-return.json, TD-TC-044108.step3.totals.json<br>TC-044109 → TD-TC-044109.step1.return.json, TD-TC-044109.step2.totals.json<br>TC-044117 → TD-TC-044117.step1.return.json, TD-TC-044117.step2.void-return.json, TD-TC-044117.step3.totals.json<br>TC-044118 → TD-TC-044118.step1.return.json, TD-TC-044118.step2.totals.json<br>TC-044127 → TD-TC-044127.step1.return.json, TD-TC-044127.step2.void-return.json, TD-TC-044127.step3.totals.json<br>TC-044128 → TD-TC-044128.step1.return.json, TD-TC-044128.step2.totals.json<br>TC-044135 → TD-TC-044135.step1.return.json, TD-TC-044135.step2.void-return.json, TD-TC-044135.step3.totals.json<br>TC-044136 → TD-TC-044136.step1.return.json, TD-TC-044136.step2.totals.json<br>TC-044143 → TD-TC-044143.step1.return.json, TD-TC-044143.step2.void-return.json, TD-TC-044143.step3.totals.json<br>TC-044144 → TD-TC-044144.step1.return.json, TD-TC-044144.step2.totals.json<br>TC-044151 → TD-TC-044151.step1.return.json, TD-TC-044151.step2.void-return.json, TD-TC-044151.step3.totals.json<br>TC-044152 → TD-TC-044152.step1.return.json, TD-TC-044152.step2.totals.json<br>TC-044159 → TD-TC-044159.step1.return.json, TD-TC-044159.step2.void-return.json, TD-TC-044159.step3.totals.json<br>TC-044160 → TD-TC-044160.step1.return.json, TD-TC-044160.step2.totals.json<br>TC-044167 → TD-TC-044167.step1.return.json, TD-TC-044167.step2.void-return.json, TD-TC-044167.step3.totals.json<br>TC-044168 → TD-TC-044168.step1.return.json, TD-TC-044168.step2.totals.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** 'FL  ' is not the CC bucket of a MasterCard Credit card.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.365** (printed 13-32), Element 13 Card Label (Chapter 13): "Fixed length of four alphanumeric characters; left-aligned and space-filled" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=60>)<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/wright_express_fleet/Wright_Express_Fleet_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043753** (BR78_TS1_TC35)<br>**Name:** *"BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-043753.step1.purchase.json`, `TD-TC-043753.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-043753.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5533781341637783`**<br>• **Card Discretionary Block Data** = **`32072015753674573112`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`437531`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-043753.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`GI8W0BM9`**<br>• **Software Version** = **`95DHAOYM`**<br>• **Firmware Version** = **`A0SL2D2P`**<br>• **Sequence Number** = **`437532`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`FL  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'FL  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `FL  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-043753.step2.totals.json line 20](<../../../../30_11_11_full_run/wright_express_fleet/test_data/TD-TC-043753.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**35 TCs** (Main)<br>TC-043934 → TD-TC-043934.json<br>TC-043935 → TD-TC-043935.json<br>TC-043936 → TD-TC-043936.json<br>TC-043937 → TD-TC-043937.json<br>TC-043938 → TD-TC-043938.json<br>TC-043939 → TD-TC-043939.json<br>TC-043941 → TD-TC-043941.json<br>TC-043942 → TD-TC-043942.json<br>TC-043943 → TD-TC-043943.json<br>TC-043944 → TD-TC-043944.json<br>TC-043950 → TD-TC-043950.json<br>TC-043951 → TD-TC-043951.json<br>TC-043952 → TD-TC-043952.json<br>TC-043953 → TD-TC-043953.step1.purchase.json, TD-TC-043953.step2.reversal.json<br>TC-043954 → TD-TC-043954.step1.purchase.json, TD-TC-043954.step2.timeout-reversal.json<br>TC-043957 → TD-TC-043957.step1.purchase.json, TD-TC-043957.step2.timeout-reversal.json<br>TC-043958 → TD-TC-043958.step1.purchase.json, TD-TC-043958.step2.timeout-reversal.json<br>TC-043959 → TD-TC-043959.step1.purchase.json, TD-TC-043959.step2.timeout-reversal.json, TD-TC-043959.step3.timeout-reversal.json, TD-TC-043959.step4.timeout-reversal.json<br>TC-043960 → TD-TC-043960.step1.purchase.json, TD-TC-043960.step2.reversal.json, TD-TC-043960.step3.totals.json<br>TC-043961 → TD-TC-043961.step1.purchase.json, TD-TC-043961.step2.totals.json<br>TC-043962 → TD-TC-043962.json<br>TC-043963 → TD-TC-043963.json<br>TC-043966 → TD-TC-043966.json<br>TC-044079 → TD-TC-044079.json<br>TC-044082 → TD-TC-044082.step1.auth-only.json, TD-TC-044082.step2.completion.json<br>TC-044083 → TD-TC-044083.step1.auth-only.json, TD-TC-044083.step2.completion.json, TD-TC-044083.step3.reversal.json<br>TC-044084 → TD-TC-044084.step1.auth-only.json, TD-TC-044084.step2.completion.json, TD-TC-044084.step3.timeout-reversal.json<br>TC-044085 → TD-TC-044085.step1.auth-only.json, TD-TC-044085.step2.completion.json<br>TC-044086 → TD-TC-044086.step1.auth-only.json, TD-TC-044086.step2.completion.json<br>TC-044087 → TD-TC-044087.step1.auth-only.json, TD-TC-044087.step2.completion.json, TD-TC-044087.step3.totals.json<br>TC-044088 → TD-TC-044088.step1.auth-only.json, TD-TC-044088.step2.totals.json<br>TC-044154 → TD-TC-044154.json<br>TC-044157 → TD-TC-044157.step1.return.json, TD-TC-044157.step2.void-return.json<br>TC-044159 → TD-TC-044159.step1.return.json, TD-TC-044159.step2.void-return.json, TD-TC-044159.step3.totals.json<br>TC-044160 → TD-TC-044160.step1.return.json, TD-TC-044160.step2.totals.json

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
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/wright_express_fleet/Wright_Express_Fleet_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043934** (BR78_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-043934.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5533118619139806`**<br>• **Card Discretionary Block Data** = **`0827`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`439341`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-043934.json line 58](<../../../../30_11_11_full_run/wright_express_fleet/test_data/TD-TC-043934.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**3 TCs** (Main)<br>TC-043832 → TD-TC-043832.json<br>TC-044260 → TD-TC-044260.json<br>TC-044271 → TD-TC-044271.json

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
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/wright_express_fleet/Wright_Express_Fleet_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043832** (BR78_TS3_TC34)<br>**Name:** *"BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-043832.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `001`<br>• **Account Number** = **`5562401892034660`**<br>• **Card Discretionary Block Data** = **`2704`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`438321`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-043832.json line 23](<../../../../30_11_11_full_run/wright_express_fleet/test_data/TD-TC-043832.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-044229 → TD-TC-044229.json<br>TC-044254 → TD-TC-044254.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Negative tests whose premise is not in ATL105 - the expected decline is not justified)<br>`C-02`

</td>
<td align="left" valign="top">

**Negative tests whose premise is not in ATL105 - the expected decline is not justified.**<br><br>**What the checker reports:** PDF p.290 (printed 12-73) does not mention Enhanced Fleet Request at all. The test case's own citation for p.290 (spec_basis, ATL105) reads "If no flags are present, this field should not be included." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-043831.<br><br>**Fix:** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "145 Enhanced Fleet Request Segment 999 C Contains data that applies to enhanced fleet offerings." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/wright_express_fleet/Wright_Express_Fleet_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044229** (BR78_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture Enhanced Fleet Request omitted where requires it → declined"*<br>**Goal:** Enhanced Fleet Request (segment 145) omitted where p.290 requires it<br>**File:** `TD-TC-044229.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5532790654959727`**<br>• **Card Discretionary Block Data** = **`27022018418689446512`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`442291`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** PDF p.290 (printed 12-73) does not mention Enhanced Fleet Request at all. The test case's own citation for p.290 (spec_basis, ATL105) reads "If no flags are present, this field should not be included." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. ⚠️<br>• **Actual** = `test_objective` = `Enhanced Fleet Request (segment 145) omitted where p.290 requires it`; expected Response Code `1`; `spec_basis[0]` = p.290: "If no flags are present, this field should not be included." ⚠️<br>• **Expected** = Remove the test or rewrite it around a rule ATL105 states.<br><br>**Corrected version.** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 480](<../../../../30_11_11_full_run/wright_express_fleet/test_cases/test_cases.jsonl#L480>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**151 TCs** (Main)<br>TC-043745 → TD-TC-043745.step1.purchase.json, TD-TC-043745.step2.reversal.json<br>TC-043746 → TD-TC-043746.step1.purchase.json, TD-TC-043746.step2.timeout-reversal.json<br>TC-043747 → TD-TC-043747.step1.purchase.json, TD-TC-043747.step2.timeout-reversal.json, TD-TC-043747.step3.timeout-reversal.json<br>TC-043749 → TD-TC-043749.step1.purchase.json, TD-TC-043749.step2.timeout-reversal.json<br>TC-043750 → TD-TC-043750.step1.purchase.json, TD-TC-043750.step2.timeout-reversal.json<br>TC-043751 → TD-TC-043751.step1.purchase.json, TD-TC-043751.step2.timeout-reversal.json, TD-TC-043751.step3.timeout-reversal.json, TD-TC-043751.step4.timeout-reversal.json<br>TC-043752 → TD-TC-043752.step1.purchase.json, TD-TC-043752.step2.reversal.json, TD-TC-043752.step3.totals.json<br>TC-043782 → TD-TC-043782.step1.purchase.json, TD-TC-043782.step2.reversal.json<br>TC-043783 → TD-TC-043783.step1.purchase.json, TD-TC-043783.step2.timeout-reversal.json<br>TC-043784 → TD-TC-043784.step1.purchase.json, TD-TC-043784.step2.timeout-reversal.json, TD-TC-043784.step3.timeout-reversal.json<br>TC-043786 → TD-TC-043786.step1.purchase.json, TD-TC-043786.step2.timeout-reversal.json<br>TC-043787 → TD-TC-043787.step1.purchase.json, TD-TC-043787.step2.timeout-reversal.json<br>TC-043788 → TD-TC-043788.step1.purchase.json, TD-TC-043788.step2.timeout-reversal.json, TD-TC-043788.step3.timeout-reversal.json, TD-TC-043788.step4.timeout-reversal.json<br>TC-043789 → TD-TC-043789.step1.purchase.json, TD-TC-043789.step2.reversal.json, TD-TC-043789.step3.totals.json<br>TC-043795 → TD-TC-043795.step1.purchase.json, TD-TC-043795.step2.reversal.json<br>TC-043816 → TD-TC-043816.step1.purchase.json, TD-TC-043816.step2.reversal.json<br>TC-043817 → TD-TC-043817.step1.purchase.json, TD-TC-043817.step2.timeout-reversal.json<br>TC-043818 → TD-TC-043818.step1.purchase.json, TD-TC-043818.step2.timeout-reversal.json, TD-TC-043818.step3.timeout-reversal.json<br>TC-043820 → TD-TC-043820.step1.purchase.json, TD-TC-043820.step2.timeout-reversal.json<br>TC-043821 → TD-TC-043821.step1.purchase.json, TD-TC-043821.step2.timeout-reversal.json<br>TC-043822 → TD-TC-043822.step1.purchase.json, TD-TC-043822.step2.timeout-reversal.json, TD-TC-043822.step3.timeout-reversal.json, TD-TC-043822.step4.timeout-reversal.json<br>TC-043823 → TD-TC-043823.step1.purchase.json, TD-TC-043823.step2.reversal.json, TD-TC-043823.step3.totals.json<br>TC-043834 → TD-TC-043834.json<br>TC-043855 → TD-TC-043855.step1.purchase.json, TD-TC-043855.step2.reversal.json<br>TC-043856 → TD-TC-043856.step1.purchase.json, TD-TC-043856.step2.timeout-reversal.json<br>TC-043857 → TD-TC-043857.step1.purchase.json, TD-TC-043857.step2.timeout-reversal.json, TD-TC-043857.step3.timeout-reversal.json<br>TC-043859 → TD-TC-043859.step1.purchase.json, TD-TC-043859.step2.timeout-reversal.json<br>TC-043860 → TD-TC-043860.step1.purchase.json, TD-TC-043860.step2.timeout-reversal.json<br>TC-043861 → TD-TC-043861.step1.purchase.json, TD-TC-043861.step2.timeout-reversal.json, TD-TC-043861.step3.timeout-reversal.json, TD-TC-043861.step4.timeout-reversal.json<br>TC-043862 → TD-TC-043862.step1.purchase.json, TD-TC-043862.step2.reversal.json, TD-TC-043862.step3.totals.json<br>TC-043888 → TD-TC-043888.step1.purchase.json, TD-TC-043888.step2.reversal.json<br>TC-043889 → TD-TC-043889.step1.purchase.json, TD-TC-043889.step2.timeout-reversal.json<br>TC-043890 → TD-TC-043890.step1.purchase.json, TD-TC-043890.step2.timeout-reversal.json, TD-TC-043890.step3.timeout-reversal.json<br>TC-043892 → TD-TC-043892.step1.purchase.json, TD-TC-043892.step2.timeout-reversal.json<br>TC-043893 → TD-TC-043893.step1.purchase.json, TD-TC-043893.step2.timeout-reversal.json<br>TC-043894 → TD-TC-043894.step1.purchase.json, TD-TC-043894.step2.timeout-reversal.json, TD-TC-043894.step3.timeout-reversal.json, TD-TC-043894.step4.timeout-reversal.json<br>TC-043895 → TD-TC-043895.step1.purchase.json, TD-TC-043895.step2.reversal.json, TD-TC-043895.step3.totals.json<br>TC-043921 → TD-TC-043921.step1.purchase.json, TD-TC-043921.step2.reversal.json<br>TC-043922 → TD-TC-043922.step1.purchase.json, TD-TC-043922.step2.timeout-reversal.json<br>TC-043923 → TD-TC-043923.step1.purchase.json, TD-TC-043923.step2.timeout-reversal.json, TD-TC-043923.step3.timeout-reversal.json<br>TC-043925 → TD-TC-043925.step1.purchase.json, TD-TC-043925.step2.timeout-reversal.json<br>TC-043926 → TD-TC-043926.step1.purchase.json, TD-TC-043926.step2.timeout-reversal.json<br>TC-043927 → TD-TC-043927.step1.purchase.json, TD-TC-043927.step2.timeout-reversal.json, TD-TC-043927.step3.timeout-reversal.json, TD-TC-043927.step4.timeout-reversal.json<br>TC-043928 → TD-TC-043928.step1.purchase.json, TD-TC-043928.step2.reversal.json, TD-TC-043928.step3.totals.json<br>TC-043953 → TD-TC-043953.step1.purchase.json, TD-TC-043953.step2.reversal.json<br>TC-043954 → TD-TC-043954.step1.purchase.json, TD-TC-043954.step2.timeout-reversal.json<br>TC-043955 → TD-TC-043955.step1.purchase.json, TD-TC-043955.step2.timeout-reversal.json, TD-TC-043955.step3.timeout-reversal.json<br>TC-043957 → TD-TC-043957.step1.purchase.json, TD-TC-043957.step2.timeout-reversal.json<br>TC-043958 → TD-TC-043958.step1.purchase.json, TD-TC-043958.step2.timeout-reversal.json<br>TC-043959 → TD-TC-043959.step1.purchase.json, TD-TC-043959.step2.timeout-reversal.json, TD-TC-043959.step3.timeout-reversal.json, TD-TC-043959.step4.timeout-reversal.json<br>TC-043960 → TD-TC-043960.step1.purchase.json, TD-TC-043960.step2.reversal.json, TD-TC-043960.step3.totals.json<br>TC-043987 → TD-TC-043987.step1.purchase.json, TD-TC-043987.step2.reversal.json<br>TC-043988 → TD-TC-043988.step1.purchase.json, TD-TC-043988.step2.timeout-reversal.json<br>TC-043989 → TD-TC-043989.step1.purchase.json, TD-TC-043989.step2.timeout-reversal.json, TD-TC-043989.step3.timeout-reversal.json<br>TC-043991 → TD-TC-043991.step1.purchase.json, TD-TC-043991.step2.timeout-reversal.json<br>TC-043992 → TD-TC-043992.step1.purchase.json, TD-TC-043992.step2.timeout-reversal.json<br>TC-043993 → TD-TC-043993.step1.purchase.json, TD-TC-043993.step2.timeout-reversal.json, TD-TC-043993.step3.timeout-reversal.json, TD-TC-043993.step4.timeout-reversal.json<br>TC-043994 → TD-TC-043994.step1.purchase.json, TD-TC-043994.step2.reversal.json, TD-TC-043994.step3.totals.json<br>TC-044004 → TD-TC-044004.step1.auth-only.json, TD-TC-044004.step2.completion.json, TD-TC-044004.step3.reversal.json<br>TC-044005 → TD-TC-044005.step1.auth-only.json, TD-TC-044005.step2.completion.json, TD-TC-044005.step3.timeout-reversal.json<br>TC-044019 → TD-TC-044019.step1.auth-only.json, TD-TC-044019.step2.completion.json, TD-TC-044019.step3.reversal.json<br>TC-044020 → TD-TC-044020.step1.auth-only.json, TD-TC-044020.step2.completion.json, TD-TC-044020.step3.timeout-reversal.json<br>TC-044035 → TD-TC-044035.step1.auth-only.json, TD-TC-044035.step2.completion.json, TD-TC-044035.step3.reversal.json<br>TC-044036 → TD-TC-044036.step1.auth-only.json, TD-TC-044036.step2.completion.json, TD-TC-044036.step3.timeout-reversal.json<br>TC-044047 → TD-TC-044047.step1.auth-only.json, TD-TC-044047.step2.completion.json, TD-TC-044047.step3.reversal.json<br>TC-044048 → TD-TC-044048.step1.auth-only.json, TD-TC-044048.step2.completion.json, TD-TC-044048.step3.timeout-reversal.json<br>TC-044059 → TD-TC-044059.step1.auth-only.json, TD-TC-044059.step2.completion.json, TD-TC-044059.step3.reversal.json<br>TC-044060 → TD-TC-044060.step1.auth-only.json, TD-TC-044060.step2.completion.json, TD-TC-044060.step3.timeout-reversal.json<br>TC-044071 → TD-TC-044071.step1.auth-only.json, TD-TC-044071.step2.completion.json, TD-TC-044071.step3.reversal.json<br>TC-044072 → TD-TC-044072.step1.auth-only.json, TD-TC-044072.step2.completion.json, TD-TC-044072.step3.timeout-reversal.json<br>TC-044083 → TD-TC-044083.step1.auth-only.json, TD-TC-044083.step2.completion.json, TD-TC-044083.step3.reversal.json<br>TC-044084 → TD-TC-044084.step1.auth-only.json, TD-TC-044084.step2.completion.json, TD-TC-044084.step3.timeout-reversal.json<br>TC-044095 → TD-TC-044095.step1.auth-only.json, TD-TC-044095.step2.completion.json, TD-TC-044095.step3.reversal.json<br>TC-044096 → TD-TC-044096.step1.auth-only.json, TD-TC-044096.step2.completion.json, TD-TC-044096.step3.timeout-reversal.json<br>TC-044103 → TD-TC-044103.json<br>TC-044104 → TD-TC-044104.step1.return.json, TD-TC-044104.step2.void-return.json<br>TC-044105 → TD-TC-044105.step1.return.json, TD-TC-044105.step2.void-return.json<br>TC-044106 → TD-TC-044106.step1.return.json, TD-TC-044106.step2.void-return.json<br>TC-044107 → TD-TC-044107.step1.return.json, TD-TC-044107.step2.void-return.json, TD-TC-044107.step3.void-return.json<br>TC-044108 → TD-TC-044108.step1.return.json, TD-TC-044108.step2.void-return.json, TD-TC-044108.step3.totals.json<br>TC-044109 → TD-TC-044109.step1.return.json, TD-TC-044109.step2.totals.json<br>TC-044110 → TD-TC-044110.json<br>TC-044112 → TD-TC-044112.json<br>TC-044113 → TD-TC-044113.step1.return.json, TD-TC-044113.step2.void-return.json<br>TC-044114 → TD-TC-044114.step1.return.json, TD-TC-044114.step2.void-return.json<br>TC-044115 → TD-TC-044115.step1.return.json, TD-TC-044115.step2.void-return.json<br>TC-044116 → TD-TC-044116.step1.return.json, TD-TC-044116.step2.void-return.json, TD-TC-044116.step3.void-return.json<br>TC-044117 → TD-TC-044117.step1.return.json, TD-TC-044117.step2.void-return.json, TD-TC-044117.step3.totals.json<br>TC-044118 → TD-TC-044118.step1.return.json, TD-TC-044118.step2.totals.json<br>TC-044119 → TD-TC-044119.json<br>TC-044121 → TD-TC-044121.step1.return.json, TD-TC-044121.step2.void-return.json<br>TC-044122 → TD-TC-044122.json<br>TC-044123 → TD-TC-044123.step1.return.json, TD-TC-044123.step2.void-return.json<br>TC-044124 → TD-TC-044124.step1.return.json, TD-TC-044124.step2.void-return.json<br>TC-044125 → TD-TC-044125.step1.return.json, TD-TC-044125.step2.void-return.json<br>TC-044126 → TD-TC-044126.step1.return.json, TD-TC-044126.step2.void-return.json, TD-TC-044126.step3.void-return.json<br>TC-044127 → TD-TC-044127.step1.return.json, TD-TC-044127.step2.void-return.json, TD-TC-044127.step3.totals.json<br>TC-044128 → TD-TC-044128.step1.return.json, TD-TC-044128.step2.totals.json<br>TC-044130 → TD-TC-044130.json<br>TC-044131 → TD-TC-044131.step1.return.json, TD-TC-044131.step2.void-return.json<br>TC-044132 → TD-TC-044132.step1.return.json, TD-TC-044132.step2.void-return.json<br>TC-044133 → TD-TC-044133.step1.return.json, TD-TC-044133.step2.void-return.json<br>TC-044134 → TD-TC-044134.step1.return.json, TD-TC-044134.step2.void-return.json, TD-TC-044134.step3.void-return.json<br>TC-044135 → TD-TC-044135.step1.return.json, TD-TC-044135.step2.void-return.json, TD-TC-044135.step3.totals.json<br>TC-044136 → TD-TC-044136.step1.return.json, TD-TC-044136.step2.totals.json<br>TC-044138 → TD-TC-044138.json<br>TC-044139 → TD-TC-044139.step1.return.json, TD-TC-044139.step2.void-return.json<br>TC-044140 → TD-TC-044140.step1.return.json, TD-TC-044140.step2.void-return.json<br>TC-044141 → TD-TC-044141.step1.return.json, TD-TC-044141.step2.void-return.json<br>TC-044142 → TD-TC-044142.step1.return.json, TD-TC-044142.step2.void-return.json, TD-TC-044142.step3.void-return.json<br>TC-044143 → TD-TC-044143.step1.return.json, TD-TC-044143.step2.void-return.json, TD-TC-044143.step3.totals.json<br>TC-044144 → TD-TC-044144.step1.return.json, TD-TC-044144.step2.totals.json<br>TC-044146 → TD-TC-044146.json<br>TC-044147 → TD-TC-044147.step1.return.json, TD-TC-044147.step2.void-return.json<br>TC-044148 → TD-TC-044148.step1.return.json, TD-TC-044148.step2.void-return.json<br>TC-044149 → TD-TC-044149.step1.return.json, TD-TC-044149.step2.void-return.json<br>TC-044150 → TD-TC-044150.step1.return.json, TD-TC-044150.step2.void-return.json, TD-TC-044150.step3.void-return.json<br>TC-044151 → TD-TC-044151.step1.return.json, TD-TC-044151.step2.void-return.json, TD-TC-044151.step3.totals.json<br>TC-044152 → TD-TC-044152.step1.return.json, TD-TC-044152.step2.totals.json<br>TC-044154 → TD-TC-044154.json<br>TC-044155 → TD-TC-044155.step1.return.json, TD-TC-044155.step2.void-return.json<br>TC-044156 → TD-TC-044156.step1.return.json, TD-TC-044156.step2.void-return.json<br>TC-044157 → TD-TC-044157.step1.return.json, TD-TC-044157.step2.void-return.json<br>TC-044158 → TD-TC-044158.step1.return.json, TD-TC-044158.step2.void-return.json, TD-TC-044158.step3.void-return.json<br>TC-044159 → TD-TC-044159.step1.return.json, TD-TC-044159.step2.void-return.json, TD-TC-044159.step3.totals.json<br>TC-044160 → TD-TC-044160.step1.return.json, TD-TC-044160.step2.totals.json<br>TC-044162 → TD-TC-044162.json<br>TC-044163 → TD-TC-044163.step1.return.json, TD-TC-044163.step2.void-return.json<br>TC-044164 → TD-TC-044164.step1.return.json, TD-TC-044164.step2.void-return.json<br>TC-044165 → TD-TC-044165.step1.return.json, TD-TC-044165.step2.void-return.json<br>TC-044166 → TD-TC-044166.step1.return.json, TD-TC-044166.step2.void-return.json, TD-TC-044166.step3.void-return.json<br>TC-044167 → TD-TC-044167.step1.return.json, TD-TC-044167.step2.void-return.json, TD-TC-044167.step3.totals.json<br>TC-044168 → TD-TC-044168.step1.return.json, TD-TC-044168.step2.totals.json<br>TC-044178 → TD-TC-044178.step1.purchase.json, TD-TC-044178.step2.reversal.json, TD-TC-044178.step3.reversal.json<br>TC-044181 → TD-TC-044181.step1.purchase.json, TD-TC-044181.step2.reversal.json, TD-TC-044181.step3.reversal.json<br>TC-044185 → TD-TC-044185.step1.purchase.json, TD-TC-044185.step2.reversal.json, TD-TC-044185.step3.reversal.json<br>TC-044188 → TD-TC-044188.step1.purchase.json, TD-TC-044188.step2.reversal.json, TD-TC-044188.step3.reversal.json<br>TC-044191 → TD-TC-044191.step1.purchase.json, TD-TC-044191.step2.reversal.json, TD-TC-044191.step3.reversal.json<br>TC-044194 → TD-TC-044194.step1.purchase.json, TD-TC-044194.step2.reversal.json, TD-TC-044194.step3.reversal.json<br>TC-044197 → TD-TC-044197.step1.purchase.json, TD-TC-044197.step2.reversal.json, TD-TC-044197.step3.reversal.json<br>TC-044220 → TD-TC-044220.json<br>TC-044221 → TD-TC-044221.json<br>TC-044222 → TD-TC-044222.json<br>TC-044223 → TD-TC-044223.json<br>TC-044224 → TD-TC-044224.json<br>TC-044225 → TD-TC-044225.json<br>TC-044226 → TD-TC-044226.json<br>TC-044260 → TD-TC-044260.json<br>TC-044261 → TD-TC-044261.json<br>TC-044271 → TD-TC-044271.json<br>TC-044272 → TD-TC-044272.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-043832.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/wright_express_fleet/Wright_Express_Fleet_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043745** (BR78_TS1_TC27)<br>**Name:** *"BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-043745.step1.purchase.json`, `TD-TC-043745.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-043745.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5532313089898483`**<br>• **Card Discretionary Block Data** = **`32112017823817426112`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`437451`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-043745.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5532313089898483`**<br>• **Card Discretionary Block Data** = **`3211`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`437451`**<br>• **Approval Number** = **`SJZ578`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 22](<../../../../30_11_11_full_run/wright_express_fleet/test_cases/test_cases.jsonl#L22>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**51 TCs** (Main)<br>TC-043724 → TD-TC-043724.json<br>TC-043731 → TD-TC-043731.json<br>TC-043732 → TD-TC-043732.json<br>TC-043741 → TD-TC-043741.json<br>TC-043760 → TD-TC-043760.json<br>TC-043767 → TD-TC-043767.json<br>TC-043768 → TD-TC-043768.json<br>TC-043777 → TD-TC-043777.json<br>TC-043796 → TD-TC-043796.json<br>TC-043803 → TD-TC-043803.json<br>TC-043812 → TD-TC-043812.json<br>TC-043835 → TD-TC-043835.json<br>TC-043842 → TD-TC-043842.json<br>TC-043851 → TD-TC-043851.json<br>TC-043868 → TD-TC-043868.json<br>TC-043875 → TD-TC-043875.json<br>TC-043884 → TD-TC-043884.json<br>TC-043901 → TD-TC-043901.json<br>TC-043908 → TD-TC-043908.json<br>TC-043917 → TD-TC-043917.json<br>TC-043934 → TD-TC-043934.json<br>TC-043941 → TD-TC-043941.json<br>TC-043950 → TD-TC-043950.json<br>TC-043967 → TD-TC-043967.json<br>TC-043974 → TD-TC-043974.json<br>TC-043983 → TD-TC-043983.json<br>TC-044227 → TD-TC-044227.json<br>TC-044229 → TD-TC-044229.json<br>TC-044230 → TD-TC-044230.json<br>TC-044231 → TD-TC-044231.json<br>TC-044232 → TD-TC-044232.json<br>TC-044233 → TD-TC-044233.json<br>TC-044234 → TD-TC-044234.json<br>TC-044235 → TD-TC-044235.json<br>TC-044236 → TD-TC-044236.json<br>TC-044237 → TD-TC-044237.json<br>TC-044238 → TD-TC-044238.json<br>TC-044239 → TD-TC-044239.json<br>TC-044240 → TD-TC-044240.json<br>TC-044241 → TD-TC-044241.json<br>TC-044242 → TD-TC-044242.json<br>TC-044243 → TD-TC-044243.json<br>TC-044244 → TD-TC-044244.json<br>TC-044245 → TD-TC-044245.json<br>TC-044247 → TD-TC-044247.json<br>TC-044248 → TD-TC-044248.json<br>TC-044249 → TD-TC-044249.json<br>TC-044251 → TD-TC-044251.json<br>TC-044252 → TD-TC-044252.json<br>TC-044253 → TD-TC-044253.json<br>TC-044254 → TD-TC-044254.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 13](<../../../../30_11_11_full_run_output/wright_express_fleet/Wright_Express_Fleet_Defect_Sheet_Easy_Read.md#p13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043724** (BR78_TS1_TC6)<br>**Name:** *"BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-043724.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5532651827594488`**<br>• **Card Discretionary Block Data** = **`32062013469758437812`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`437241`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 1](<../../../../30_11_11_full_run/wright_express_fleet/test_cases/test_cases.jsonl#L1>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-044227 → TD-TC-044227.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Outdated page cited for the POS Entry Mode table (Table 005) (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-02`

</td>
<td align="left" valign="top">

**Outdated page cited for the POS Entry Mode table (Table 005) (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case cites p.246 for the POS Entry Mode table (Table 005). In ATL105 2026-4, PDF p.246 (printed 12-29) does not contain it; it is on PDF p.555 (printed Appendix I-6).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Change the cited page from 246 to 555. The data values are not affected.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.548** (printed Appendix I-6), Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005): "Point-of-Service Entry Mode Information" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548>)<br>
**ATL105 2026-3, PDF p.419** (printed 13-86): definition of Element 113 Variable Information (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=419>)<br>
**ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548>)<br>
**Compendium p.92**: Element 113 Variable Information, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=92>)<br>
**Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=228>)<br><br>
**Detailed report:** [Main defect 14](<../../../../30_11_11_full_run_output/wright_express_fleet/Wright_Express_Fleet_Defect_Sheet_Easy_Read.md#p14>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044227** (BR78_TS10_TC2)<br>**Name:** *"BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only Variable Information contains a character outside its character type (AN) → declined"*<br>**Goal:** Variable Information contains a character outside its character type (AN)<br>**File:** `TD-TC-044227.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `001`<br>• **Account Number** = **`5564821816247007`**<br>• **Card Discretionary Block Data** = **`32012015591768953712`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`442271`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `1018`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **empty**, Data = **`AAAAAAAAAAAA…`** (982 characters) ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case cites p.246 for the POS Entry Mode table (Table 005). In ATL105 2026-4, PDF p.246 (printed 12-29) does not contain it; it is on PDF p.555 (printed Appendix I-6). ⚠️<br>• **Actual** = `request → Variable Information Data Segment → Variable Information (source_page), every step` = `null` ⚠️<br>• **Expected** = Change the cited page from 246 to 555. The data values are not affected.<br><br>**Corrected version.** Change the cited page from 246 to 555. The data values are not affected.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 479](<../../../../30_11_11_full_run/wright_express_fleet/test_cases/test_cases.jsonl#L479>)) → `request -> Variable Information Data Segment -> Variable Information (source_page), every step`

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-044253 → TD-TC-044253.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 15](<../../../../30_11_11_full_run_output/wright_express_fleet/Wright_Express_Fleet_Defect_Sheet_Easy_Read.md#p15>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044253** (BR78_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-044253.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5561185907479397`**<br>• **Card Discretionary Block Data** = **`28062014572985983412`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`442531`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 502](<../../../../30_11_11_full_run/wright_express_fleet/test_cases/test_cases.jsonl#L502>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-043724`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 102 / Segment 111 → Table 078 sub-table 14.**<br><br>Worklist main A1 (30-11): ran 'rule ELEM-B-RULE-140', opened TD-TC-043724.json and searched code 400 (General merchandise) - non-fuel products are sent in DS 102 without Table 078; the rule stresses MasterCard Enhanced Fleet EMV and does not say whether a BUYPASS fleet card must send it.<br><br>**Action:** Non-Fuel measurement code in Table 078 sub-table 14<br><br>**Recorded review:** `6d26c71d`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-B-RULE-140<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wright_express_fleet/Wright_Express_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043724** (BR78_TS1_TC6)<br>**Name:** *"BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-043724.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 102 / Segment 111 → Table 078 sub-table 14`<br><br>**Step 2: What the test data sends / setup.** `Segment 102 product code 400 (General merchandise, non-fuel); no Table 078 in any TD file; card type 001` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A1 (30-11): ran 'rule ELEM-B-RULE-140', opened TD-TC-043724.json and searched code 400 (General merchandise) - non-fuel products are sent in DS 102 without Table 078; the rule stresses MasterCard Enhanced Fleet EMV and does not say whether a BUYPASS fleet card must send it. ⚠️<br><br>**Step 4: Action.** Non-Fuel measurement code in Table 078 sub-table 14

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-043934`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 (request) / Additional Information table (response).**<br><br>Worklist main A8 (30-11): ran 'rule ADDINFO-RULE-046' and scanned every TD file of the run - Table 049 is sent only as 021C, card type 001 (BUYPASS fleet); the rule is about data returned in a response, which a request cannot certify.<br><br>**Action:** response table returned only under the rule's request condition<br><br>**Recorded review:** `dc960990`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wright_express_fleet/Wright_Express_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043934** (BR78_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-043934.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 (request) / Additional Information table (response)`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only); response not in the delivery` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): ran 'rule ADDINFO-RULE-046' and scanned every TD file of the run - Table 049 is sent only as 021C, card type 001 (BUYPASS fleet); the rule is about data returned in a response, which a request cannot certify. ⚠️<br><br>**Step 4: Action.** response table returned only under the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-043934`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 (request) / Additional Information table (response).**<br><br>Worklist main A9 (30-11): ran 'rule ADDINFO-RULE-051' and scanned every TD file of the run - Table 049 is sent only as 021C, card type 001 (BUYPASS fleet); the rule is about data returned in a response, which a request cannot certify.<br><br>**Action:** response table returned only under the rule's request condition<br><br>**Recorded review:** `2551ed28`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wright_express_fleet/Wright_Express_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043934** (BR78_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-043934.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 (request) / Additional Information table (response)`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only); response not in the delivery` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): ran 'rule ADDINFO-RULE-051' and scanned every TD file of the run - Table 049 is sent only as 021C, card type 001 (BUYPASS fleet); the rule is about data returned in a response, which a request cannot certify. ⚠️<br><br>**Step 4: Action.** response table returned only under the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-043934`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 (request) / Additional Information table (response).**<br><br>Worklist main A10 (30-11): ran 'rule ADDINFO-RULE-058' and scanned every TD file of the run - Table 049 is sent only as 021C, card type 001 (BUYPASS fleet); the rule is about data returned in a response, which a request cannot certify.<br><br>**Action:** response table returned only under the rule's request condition<br><br>**Recorded review:** `e344713c`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wright_express_fleet/Wright_Express_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043934** (BR78_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-043934.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 (request) / Additional Information table (response)`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only); response not in the delivery` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): ran 'rule ADDINFO-RULE-058' and scanned every TD file of the run - Table 049 is sent only as 021C, card type 001 (BUYPASS fleet); the rule is about data returned in a response, which a request cannot certify. ⚠️<br><br>**Step 4: Action.** response table returned only under the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-043934`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 (request) / Additional Information table (response).**<br><br>Worklist main A11 (30-11): ran 'rule ADDINFO-RULE-060' and scanned every TD file of the run - Table 049 is sent only as 021C, card type 001 (BUYPASS fleet); the rule is about data returned in a response, which a request cannot certify.<br><br>**Action:** response table returned only under the rule's request condition<br><br>**Recorded review:** `91082752`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wright_express_fleet/Wright_Express_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043934** (BR78_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-043934.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 (request) / Additional Information table (response)`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only); response not in the delivery` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): ran 'rule ADDINFO-RULE-060' and scanned every TD file of the run - Table 049 is sent only as 021C, card type 001 (BUYPASS fleet); the rule is about data returned in a response, which a request cannot certify. ⚠️<br><br>**Step 4: Action.** response table returned only under the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-043934`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 (request) / Additional Information table (response).**<br><br>Worklist main A12 (30-11): ran 'rule ADDINFO-RULE-061' and scanned every TD file of the run - Table 049 is sent only as 021C, card type 001 (BUYPASS fleet); the rule is about data returned in a response, which a request cannot certify.<br><br>**Action:** response table returned only under the rule's request condition<br><br>**Recorded review:** `515ec7c3`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wright_express_fleet/Wright_Express_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043934** (BR78_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-043934.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 (request) / Additional Information table (response)`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only); response not in the delivery` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): ran 'rule ADDINFO-RULE-061' and scanned every TD file of the run - Table 049 is sent only as 021C, card type 001 (BUYPASS fleet); the rule is about data returned in a response, which a request cannot certify. ⚠️<br><br>**Step 4: Action.** response table returned only under the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-043934`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 (request) / Additional Information table (response).**<br><br>Worklist main A13 (30-11): ran 'rule ADDINFO-RULE-062' and scanned every TD file of the run - Table 049 is sent only as 021C, card type 001 (BUYPASS fleet); the rule is about data returned in a response, which a request cannot certify.<br><br>**Action:** response table returned only under the rule's request condition<br><br>**Recorded review:** `6aaab38c`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wright_express_fleet/Wright_Express_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043934** (BR78_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-043934.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 (request) / Additional Information table (response)`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only); response not in the delivery` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): ran 'rule ADDINFO-RULE-062' and scanned every TD file of the run - Table 049 is sent only as 021C, card type 001 (BUYPASS fleet); the rule is about data returned in a response, which a request cannot certify. ⚠️<br><br>**Step 4: Action.** response table returned only under the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-043934`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 (request) / Additional Information table (response).**<br><br>Worklist main A14 (30-11): ran 'rule ADDINFO-RULE-063' and scanned every TD file of the run - Table 049 is sent only as 021C, card type 001 (BUYPASS fleet); the rule is about data returned in a response, which a request cannot certify.<br><br>**Action:** response table returned only under the rule's request condition<br><br>**Recorded review:** `2a0f44c9`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wright_express_fleet/Wright_Express_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043934** (BR78_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-043934.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 (request) / Additional Information table (response)`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only); response not in the delivery` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A14 (30-11): ran 'rule ADDINFO-RULE-063' and scanned every TD file of the run - Table 049 is sent only as 021C, card type 001 (BUYPASS fleet); the rule is about data returned in a response, which a request cannot certify. ⚠️<br><br>**Step 4: Action.** response table returned only under the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-043737`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened TC-043737 step1/step2 and ran 'code E-2b 001' / page 274 - the validator expects 020 Credit, which does not fit a Wright Express fleet card, but whether 001 BUYPASS fleet or 059 Wright Express is the right Appendix E code is not decided by the files.<br><br>**Action:** Transaction Type 0 + the card type BUYPASS assigns this program (001 BUYPASS fleet or 059 Wright Express)<br><br>**Recorded review:** `7d79520c`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-A-RULE-040<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wright_express_fleet/Wright_Express_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043737** (BR78_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-043737.step1.purchase.json`, `TD-TC-043737.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TC-043737 step1 purchase → Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0001` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TC-043737 step1/step2 and ran 'code E-2b 001' / page 274 - the validator expects 020 Credit, which does not fit a Wright Express fleet card, but whether 001 BUYPASS fleet or 059 Wright Express is the right Appendix E code is not decided by the files. ⚠️<br><br>**Step 4: Action.** Transaction Type 0 + the card type BUYPASS assigns this program (001 BUYPASS fleet or 059 Wright Express)

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-043831`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TC-043831 and its TD and ran spec-find - I found no ATL105 list of supported transactions for this fleet program that excludes Mail/Phone Reversal (only EBT 10.5.3 has one), so whether the decline premise holds needs BUYPASS.<br><br>**Action:** premise stated in ATL105<br><br>**Recorded review:** `805e22ea`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wright_express_fleet/Wright_Express_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043831** (BR78_TS3_TC33)<br>**Name:** *"BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Wright Express Fleet card (transaction not supported) → declined<br>**File:** `TD-TC-043831.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (C001) on the fleet card → declined (to confirm)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TC-043831 and its TD and ran spec-find - I found no ATL105 list of supported transactions for this fleet program that excludes Mail/Phone Reversal (only EBT 10.5.3 has one), so whether the decline premise holds needs BUYPASS. ⚠️<br><br>**Step 4: Action.** premise stated in ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-043724`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): opened TC-043724 TD and checked Appendix E (001 BUYPASS fleet, 059 Wright Express) - the expected 020 Credit is not supported, but which fleet card type applies is a BUYPASS/client setup question.<br><br>**Action:** valid Appendix E card type for this program<br><br>**Recorded review:** `5c896b44`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-A-RULE-040<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wright_express_fleet/Wright_Express_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043724** (BR78_TS1_TC6)<br>**Name:** *"BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-043724.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TC-043724 → Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0001` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TC-043724 TD and checked Appendix E (001 BUYPASS fleet, 059 Wright Express) - the expected 020 Credit is not supported, but which fleet card type applies is a BUYPASS/client setup question. ⚠️<br><br>**Step 4: Action.** valid Appendix E card type for this program

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-043832`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened TC-043832 (Cancellation, support to confirm) - several approval codes are accepted with no stated host setup (precedent C-04).<br><br>**Action:** one expected Response Code<br><br>**Recorded review:** `969c598b`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wright_express_fleet/Wright_Express_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043832** (BR78_TS3_TC34)<br>**Name:** *"BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-043832.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `acceptable_values 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC-043832 (Cancellation, support to confirm) - several approval codes are accepted with no stated host setup (precedent C-04). ⚠️<br><br>**Step 4: Action.** one expected Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-043934`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TC-043934 TD (T005 101, T032 08001C) - no rule opened states the expiry format for entry mode 10; to confirm with BUYPASS.<br><br>**Action:** expiry format for stored credentials<br><br>**Recorded review:** `f0fad36c`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wright_express_fleet/Wright_Express_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043934** (BR78_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-043934.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `0827` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TC-043934 TD (T005 101, T032 08001C) - no rule opened states the expiry format for entry mode 10; to confirm with BUYPASS. ⚠️<br><br>**Step 4: Action.** expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

**Main**<br>`TC-044010`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C9 (30-11): opened TC-044010 step1 (EMV auth-only with Segment 130) and step2 completion (no Segment 130) - no rule I opened decides whether the completion needs chip data; to confirm with BUYPASS.<br><br>**Action:** chip data on completion of an EMV authorization?<br><br>**Recorded review:** `74e67bd8`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wright_express_fleet/Wright_Express_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044010** (BR78_TS9_TC12)<br>**Name:** *"BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-044010.step1.auth-only.json`, `TD-TC-044010.step2.completion.json`, `TD-TC-044010.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-044010.step2.completion.json → Segment 130`<br><br>**Step 2: What the test data sends / setup.** `(absent)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TC-044010 step1 (EMV auth-only with Segment 130) and step2 completion (no Segment 130) - no rule I opened decides whether the completion needs chip data; to confirm with BUYPASS. ⚠️<br><br>**Step 4: Action.** chip data on completion of an EMV authorization?

</td>
</tr>
<tr>
<td align="left" valign="top">

30

</td>
<td align="left" valign="top">

**Main**<br>`TC-044010`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C10 (30-11): opened the auth-only, completion and totals TD of TC-044010 - whether an AO bucket remains after the authorization is completed is not decided by a rule I opened; to confirm with BUYPASS.<br><br>**Action:** AO bucket after completion?<br><br>**Recorded review:** `62b518ac`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wright_express_fleet/Wright_Express_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044010** (BR78_TS9_TC12)<br>**Name:** *"BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-044010.step1.auth-only.json`, `TD-TC-044010.step2.completion.json`, `TD-TC-044010.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TC-044010 step3 totals → Segment 105`<br><br>**Step 2: What the test data sends / setup.** `only FL bucket after Authorization Only + completion` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): opened the auth-only, completion and totals TD of TC-044010 - whether an AO bucket remains after the authorization is completed is not decided by a rule I opened; to confirm with BUYPASS. ⚠️<br><br>**Step 4: Action.** AO bucket after completion?

</td>
</tr>
<tr>
<td align="left" valign="top">

31

</td>
<td align="left" valign="top">

**Main**<br>`TC-044109`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C11 (30-11): opened the return and totals TD of TC-044109 and the sidecar - ATL105 defines no sign for a negative bucket amount; to confirm with BUYPASS.<br><br>**Action:** sign of a negative net totals amount<br><br>**Recorded review:** `63a817cd`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wright_express_fleet/Wright_Express_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044109** (BR78_TS17_TC9)<br>**Name:** *"BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-044109.step1.return.json`, `TD-TC-044109.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TC-044109 step2 totals → Segment 105 → FL bucket`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C11 (30-11): opened the return and totals TD of TC-044109 and the sidecar - ATL105 defines no sign for a negative bucket amount; to confirm with BUYPASS. ⚠️<br><br>**Step 4: Action.** sign of a negative net totals amount

</td>
</tr>
<tr>
<td align="left" valign="top">

32

</td>
<td align="left" valign="top">

**33 TCs** (Main)<br>TC-043740 → TD-TC-043740.step1.purchase.json, TD-TC-043740.step2.timeout-reversal.json<br>TC-043774 → TD-TC-043774.step1.purchase.json, TD-TC-043774.step2.reversal.json<br>TC-043776 → TD-TC-043776.step1.purchase.json, TD-TC-043776.step2.timeout-reversal.json<br>TC-043809 → TD-TC-043809.step1.purchase.json, TD-TC-043809.step2.reversal.json<br>TC-043811 → TD-TC-043811.step1.purchase.json, TD-TC-043811.step2.timeout-reversal.json<br>TC-043848 → TD-TC-043848.step1.purchase.json, TD-TC-043848.step2.reversal.json<br>TC-043850 → TD-TC-043850.step1.purchase.json, TD-TC-043850.step2.timeout-reversal.json<br>TC-043881 → TD-TC-043881.step1.purchase.json, TD-TC-043881.step2.reversal.json<br>TC-043883 → TD-TC-043883.step1.purchase.json, TD-TC-043883.step2.timeout-reversal.json<br>TC-043914 → TD-TC-043914.step1.purchase.json, TD-TC-043914.step2.reversal.json<br>TC-043916 → TD-TC-043916.step1.purchase.json, TD-TC-043916.step2.timeout-reversal.json<br>TC-043947 → TD-TC-043947.step1.purchase.json, TD-TC-043947.step2.reversal.json<br>TC-043949 → TD-TC-043949.step1.purchase.json, TD-TC-043949.step2.timeout-reversal.json<br>TC-043980 → TD-TC-043980.step1.purchase.json, TD-TC-043980.step2.reversal.json<br>TC-043982 → TD-TC-043982.step1.purchase.json, TD-TC-043982.step2.timeout-reversal.json<br>TC-044002 → TD-TC-044002.step1.auth-only.json, TD-TC-044002.step2.completion.json<br>TC-044017 → TD-TC-044017.step1.auth-only.json, TD-TC-044017.step2.completion.json<br>TC-044033 → TD-TC-044033.step1.auth-only.json, TD-TC-044033.step2.completion.json<br>TC-044045 → TD-TC-044045.step1.auth-only.json, TD-TC-044045.step2.completion.json<br>TC-044057 → TD-TC-044057.step1.auth-only.json, TD-TC-044057.step2.completion.json<br>TC-044069 → TD-TC-044069.step1.auth-only.json, TD-TC-044069.step2.completion.json<br>TC-044081 → TD-TC-044081.step1.auth-only.json, TD-TC-044081.step2.completion.json<br>TC-044093 → TD-TC-044093.step1.auth-only.json, TD-TC-044093.step2.completion.json<br>TC-044105 → TD-TC-044105.step1.return.json, TD-TC-044105.step2.void-return.json<br>TC-044114 → TD-TC-044114.step1.return.json, TD-TC-044114.step2.void-return.json<br>TC-044124 → TD-TC-044124.step1.return.json, TD-TC-044124.step2.void-return.json<br>TC-044132 → TD-TC-044132.step1.return.json, TD-TC-044132.step2.void-return.json<br>TC-044140 → TD-TC-044140.step1.return.json, TD-TC-044140.step2.void-return.json<br>TC-044148 → TD-TC-044148.step1.return.json, TD-TC-044148.step2.void-return.json<br>TC-044156 → TD-TC-044156.step1.return.json, TD-TC-044156.step2.void-return.json<br>TC-044164 → TD-TC-044164.step1.return.json, TD-TC-044164.step2.void-return.json<br>TC-044241 → TD-TC-044241.json<br>TC-044242 → TD-TC-044242.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/wright_express_fleet/Wright_Express_Fleet_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043740** (BR78_TS1_TC22)<br>**Name:** *"BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-043740.step1.purchase.json`, `TD-TC-043740.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-043740.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

33

</td>
<td align="left" valign="top">

**Main**<br>`TC-043738`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): opened both steps of TC-043738 - step 2 deliberately uses a different Terminal Identifier (the single broken rule); per the recorded BA/dev decision (part D, C-07) the generated terminal is an environment value, not a test data defect.<br><br>**Conclusion:** second terminal assigned by BUYPASS at execution<br><br>**Recorded review:** `49f57e11`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wright_express_fleet/Wright_Express_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043738** (BR78_TS1_TC20)<br>**Name:** *"BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-043738.step1.purchase.json`, `TD-TC-043738.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TC-043738 step2 reversal → Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened both steps of TC-043738 - step 2 deliberately uses a different Terminal Identifier (the single broken rule); per the recorded BA/dev decision (part D, C-07) the generated terminal is an environment value, not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** second terminal assigned by BUYPASS at execution

</td>
</tr>
</tbody>
</table>
