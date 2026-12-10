# Run Set 30-11-2026: Defect Sheet (Cardlock (BP PayPoint) Fleet, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl>) (378 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/cardlock_bp_paypoint_fleet/test_data>) (619 files)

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

**Main:** `atl105-full-generated-dec4da6106`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `cardlock_bp_paypoint_fleet:main:20261130-222131-7a26ee` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** BLOCKED 2 · FAIL 376

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [Cardlock_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/cardlock_bp_paypoint_fleet/Cardlock_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md>) · easy-read: [Cardlock_(BP_PayPoint)_Fleet_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/cardlock_bp_paypoint_fleet/Cardlock_(BP_PayPoint)_Fleet_Defect_Sheet_Easy_Read.md>)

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

11-13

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

14-29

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

30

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (15 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

14-29

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (1 results)

</td>
<td align="left" valign="top">

30

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

6 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 4 CONFIRMED / NEW_DEFECT results; 3 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `cardlock_bp_paypoint_fleet@20261130-222131-7a26ee`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**59 TCs** (Main)<br>TC-023853 → TD-TC-023853.step1.purchase.json, TD-TC-023853.step2.reversal.json<br>TC-023854 → TD-TC-023854.step1.purchase.json, TD-TC-023854.step2.reversal.json<br>TC-023855 → TD-TC-023855.step1.purchase.json, TD-TC-023855.step2.timeout-reversal.json<br>TC-023856 → TD-TC-023856.step1.purchase.json, TD-TC-023856.step2.timeout-reversal.json<br>TC-023862 → TD-TC-023862.step1.purchase.json, TD-TC-023862.step2.reversal.json<br>TC-023863 → TD-TC-023863.step1.purchase.json, TD-TC-023863.step2.timeout-reversal.json<br>TC-023864 → TD-TC-023864.step1.purchase.json, TD-TC-023864.step2.timeout-reversal.json, TD-TC-023864.step3.timeout-reversal.json<br>TC-023865 → TD-TC-023865.step1.purchase.json, TD-TC-023865.step2.timeout-reversal.json<br>TC-023866 → TD-TC-023866.step1.purchase.json, TD-TC-023866.step2.timeout-reversal.json<br>TC-023867 → TD-TC-023867.step1.purchase.json, TD-TC-023867.step2.timeout-reversal.json<br>TC-023868 → TD-TC-023868.step1.purchase.json, TD-TC-023868.step2.timeout-reversal.json, TD-TC-023868.step3.timeout-reversal.json, TD-TC-023868.step4.timeout-reversal.json<br>TC-023869 → TD-TC-023869.step1.purchase.json, TD-TC-023869.step2.reversal.json, TD-TC-023869.step3.totals.json<br>TC-023886 → TD-TC-023886.step1.purchase.json, TD-TC-023886.step2.reversal.json<br>TC-023887 → TD-TC-023887.step1.purchase.json, TD-TC-023887.step2.reversal.json<br>TC-023888 → TD-TC-023888.step1.purchase.json, TD-TC-023888.step2.timeout-reversal.json<br>TC-023889 → TD-TC-023889.step1.purchase.json, TD-TC-023889.step2.timeout-reversal.json<br>TC-023895 → TD-TC-023895.step1.purchase.json, TD-TC-023895.step2.reversal.json<br>TC-023896 → TD-TC-023896.step1.purchase.json, TD-TC-023896.step2.timeout-reversal.json<br>TC-023897 → TD-TC-023897.step1.purchase.json, TD-TC-023897.step2.timeout-reversal.json, TD-TC-023897.step3.timeout-reversal.json<br>TC-023898 → TD-TC-023898.step1.purchase.json, TD-TC-023898.step2.timeout-reversal.json<br>TC-023899 → TD-TC-023899.step1.purchase.json, TD-TC-023899.step2.timeout-reversal.json<br>TC-023900 → TD-TC-023900.step1.purchase.json, TD-TC-023900.step2.timeout-reversal.json<br>TC-023901 → TD-TC-023901.step1.purchase.json, TD-TC-023901.step2.timeout-reversal.json, TD-TC-023901.step3.timeout-reversal.json, TD-TC-023901.step4.timeout-reversal.json<br>TC-023902 → TD-TC-023902.step1.purchase.json, TD-TC-023902.step2.reversal.json, TD-TC-023902.step3.totals.json<br>TC-023919 → TD-TC-023919.step1.purchase.json, TD-TC-023919.step2.reversal.json<br>TC-023920 → TD-TC-023920.step1.purchase.json, TD-TC-023920.step2.reversal.json<br>TC-023921 → TD-TC-023921.step1.purchase.json, TD-TC-023921.step2.timeout-reversal.json<br>TC-023922 → TD-TC-023922.step1.purchase.json, TD-TC-023922.step2.timeout-reversal.json<br>TC-023926 → TD-TC-023926.step1.purchase.json, TD-TC-023926.step2.reversal.json<br>TC-023927 → TD-TC-023927.step1.purchase.json, TD-TC-023927.step2.timeout-reversal.json<br>TC-023928 → TD-TC-023928.step1.purchase.json, TD-TC-023928.step2.timeout-reversal.json, TD-TC-023928.step3.timeout-reversal.json<br>TC-023929 → TD-TC-023929.step1.purchase.json, TD-TC-023929.step2.timeout-reversal.json<br>TC-023930 → TD-TC-023930.step1.purchase.json, TD-TC-023930.step2.timeout-reversal.json<br>TC-023931 → TD-TC-023931.step1.purchase.json, TD-TC-023931.step2.timeout-reversal.json<br>TC-023932 → TD-TC-023932.step1.purchase.json, TD-TC-023932.step2.timeout-reversal.json, TD-TC-023932.step3.timeout-reversal.json, TD-TC-023932.step4.timeout-reversal.json<br>TC-023933 → TD-TC-023933.step1.purchase.json, TD-TC-023933.step2.reversal.json, TD-TC-023933.step3.totals.json<br>TC-024004 → TD-TC-024004.step1.auth-only.json, TD-TC-024004.step2.completion.json, TD-TC-024004.step3.reversal.json<br>TC-024005 → TD-TC-024005.step1.auth-only.json, TD-TC-024005.step2.completion.json, TD-TC-024005.step3.timeout-reversal.json<br>TC-024017 → TD-TC-024017.step1.auth-only.json, TD-TC-024017.step2.completion.json, TD-TC-024017.step3.reversal.json<br>TC-024018 → TD-TC-024018.step1.auth-only.json, TD-TC-024018.step2.completion.json, TD-TC-024018.step3.timeout-reversal.json<br>TC-024030 → TD-TC-024030.step1.auth-only.json, TD-TC-024030.step2.completion.json, TD-TC-024030.step3.reversal.json<br>TC-024031 → TD-TC-024031.step1.auth-only.json, TD-TC-024031.step2.completion.json, TD-TC-024031.step3.timeout-reversal.json<br>TC-024071 → TD-TC-024071.step1.return.json, TD-TC-024071.step2.void-return.json<br>TC-024072 → TD-TC-024072.step1.return.json, TD-TC-024072.step2.void-return.json<br>TC-024073 → TD-TC-024073.step1.return.json, TD-TC-024073.step2.void-return.json<br>TC-024074 → TD-TC-024074.step1.return.json, TD-TC-024074.step2.void-return.json, TD-TC-024074.step3.void-return.json<br>TC-024075 → TD-TC-024075.step1.return.json, TD-TC-024075.step2.void-return.json, TD-TC-024075.step3.totals.json<br>TC-024080 → TD-TC-024080.step1.return.json, TD-TC-024080.step2.void-return.json<br>TC-024081 → TD-TC-024081.step1.return.json, TD-TC-024081.step2.void-return.json<br>TC-024082 → TD-TC-024082.step1.return.json, TD-TC-024082.step2.void-return.json<br>TC-024083 → TD-TC-024083.step1.return.json, TD-TC-024083.step2.void-return.json, TD-TC-024083.step3.void-return.json<br>TC-024084 → TD-TC-024084.step1.return.json, TD-TC-024084.step2.void-return.json, TD-TC-024084.step3.totals.json<br>TC-024089 → TD-TC-024089.step1.return.json, TD-TC-024089.step2.void-return.json<br>TC-024090 → TD-TC-024090.step1.return.json, TD-TC-024090.step2.void-return.json<br>TC-024091 → TD-TC-024091.step1.return.json, TD-TC-024091.step2.void-return.json<br>TC-024092 → TD-TC-024092.step1.return.json, TD-TC-024092.step2.void-return.json, TD-TC-024092.step3.void-return.json<br>TC-024093 → TD-TC-024093.step1.return.json, TD-TC-024093.step2.void-return.json, TD-TC-024093.step3.totals.json<br>TC-024118 → TD-TC-024118.step1.purchase.json, TD-TC-024118.step2.reversal.json, TD-TC-024118.step3.reversal.json<br>TC-024121 → TD-TC-024121.step1.purchase.json, TD-TC-024121.step2.reversal.json, TD-TC-024121.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0732' (July 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3207'; the file repeats '0732', which read as YYMM is month '32' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 3207 (YYMM)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/cardlock_bp_paypoint_fleet/Cardlock_(BP_PayPoint)_Fleet_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023853** (BR28_TS3_TC12)<br>**Name:** *"BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-023853.step1.purchase.json`, `TD-TC-023853.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-023853.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5562011237613837`**<br>• **Card Discretionary Block Data** = **`0732`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`238531`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-023853.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5562011237613837`**<br>• **Card Discretionary Block Data** = **`0732`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`M1NKG5`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0732' (July 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3207'; the file repeats '0732', which read as YYMM is month '32' - not a valid month. ❌<br>• **Actual** = `0732` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `3207` - the expiry as YYMM (the original's MMYY `0732` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 3207 (YYMM)<br><br>**Check by hand:** step 2, [TD-TC-023853.step2.reversal.json line 15](<../../../../30_11_11_full_run/cardlock_bp_paypoint_fleet/test_data/TD-TC-023853.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**18 TCs** (Main)<br>TC-023982 → TD-TC-023982.step1.auth-only.json, TD-TC-023982.step2.completion.json, TD-TC-023982.step3.totals.json<br>TC-023983 → TD-TC-023983.step1.auth-only.json, TD-TC-023983.step2.totals.json<br>TC-023995 → TD-TC-023995.step1.auth-only.json, TD-TC-023995.step2.completion.json, TD-TC-023995.step3.totals.json<br>TC-023996 → TD-TC-023996.step1.auth-only.json, TD-TC-023996.step2.totals.json<br>TC-024008 → TD-TC-024008.step1.auth-only.json, TD-TC-024008.step2.completion.json, TD-TC-024008.step3.totals.json<br>TC-024009 → TD-TC-024009.step1.auth-only.json, TD-TC-024009.step2.totals.json<br>TC-024021 → TD-TC-024021.step1.auth-only.json, TD-TC-024021.step2.completion.json, TD-TC-024021.step3.totals.json<br>TC-024022 → TD-TC-024022.step1.auth-only.json, TD-TC-024022.step2.totals.json<br>TC-024034 → TD-TC-024034.step1.auth-only.json, TD-TC-024034.step2.completion.json, TD-TC-024034.step3.totals.json<br>TC-024035 → TD-TC-024035.step1.auth-only.json, TD-TC-024035.step2.totals.json<br>TC-024046 → TD-TC-024046.step1.auth-only.json, TD-TC-024046.step2.completion.json, TD-TC-024046.step3.totals.json<br>TC-024047 → TD-TC-024047.step1.auth-only.json, TD-TC-024047.step2.totals.json<br>TC-024057 → TD-TC-024057.step1.return.json, TD-TC-024057.step2.void-return.json, TD-TC-024057.step3.totals.json<br>TC-024066 → TD-TC-024066.step1.return.json, TD-TC-024066.step2.void-return.json, TD-TC-024066.step3.totals.json<br>TC-024075 → TD-TC-024075.step1.return.json, TD-TC-024075.step2.void-return.json, TD-TC-024075.step3.totals.json<br>TC-024084 → TD-TC-024084.step1.return.json, TD-TC-024084.step2.void-return.json, TD-TC-024084.step3.totals.json<br>TC-024093 → TD-TC-024093.step1.return.json, TD-TC-024093.step2.void-return.json, TD-TC-024093.step3.totals.json<br>TC-024101 → TD-TC-024101.step1.return.json, TD-TC-024101.step2.void-return.json, TD-TC-024101.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Review:** ❌ confirmed for this example (high confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** amount 00001500, grand total 00001500<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/cardlock_bp_paypoint_fleet/Cardlock_(BP_PayPoint)_Fleet_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023982** (BR28_TS7_TC11)<br>**Name:** *"BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-023982.step1.auth-only.json`, `TD-TC-023982.step2.completion.json`, `TD-TC-023982.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-023982.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `001`<br>• **Account Number** = **`5561148244191356`**<br>• **Card Discretionary Block Data** = **`31111016123175570612`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`239821`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-023982.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5561148244191356`**<br>• **Card Discretionary Block Data** = **`3111`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`239821`**<br>• **Approval Number** = **`TIE5LV`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-023982.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`T7T5CW7R`**<br>• **Software Version** = **`4AAU7HED`**<br>• **Firmware Version** = **`C2DN1E9W`**<br>• **Sequence Number** = **`239822`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`FL  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-023982.step3.totals.json line 5](<../../../../30_11_11_full_run/cardlock_bp_paypoint_fleet/test_data/TD-TC-023982.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**115 TCs** (Main)<br>TC-023782 → TD-TC-023782.step1.purchase.json, TD-TC-023782.step2.reversal.json<br>TC-023783 → TD-TC-023783.step1.purchase.json, TD-TC-023783.step2.timeout-reversal.json<br>TC-023784 → TD-TC-023784.step1.purchase.json, TD-TC-023784.step2.timeout-reversal.json<br>TC-023792 → TD-TC-023792.step1.purchase.json, TD-TC-023792.step2.timeout-reversal.json, TD-TC-023792.step3.timeout-reversal.json<br>TC-023793 → TD-TC-023793.step1.purchase.json, TD-TC-023793.step2.timeout-reversal.json<br>TC-023804 → TD-TC-023804.json<br>TC-023806 → TD-TC-023806.json<br>TC-023820 → TD-TC-023820.step1.purchase.json, TD-TC-023820.step2.reversal.json<br>TC-023821 → TD-TC-023821.step1.purchase.json, TD-TC-023821.step2.reversal.json<br>TC-023822 → TD-TC-023822.step1.purchase.json, TD-TC-023822.step2.timeout-reversal.json<br>TC-023823 → TD-TC-023823.step1.purchase.json, TD-TC-023823.step2.timeout-reversal.json<br>TC-023831 → TD-TC-023831.step1.purchase.json, TD-TC-023831.step2.timeout-reversal.json, TD-TC-023831.step3.timeout-reversal.json<br>TC-023832 → TD-TC-023832.step1.purchase.json, TD-TC-023832.step2.timeout-reversal.json<br>TC-023853 → TD-TC-023853.step1.purchase.json, TD-TC-023853.step2.reversal.json<br>TC-023854 → TD-TC-023854.step1.purchase.json, TD-TC-023854.step2.reversal.json<br>TC-023855 → TD-TC-023855.step1.purchase.json, TD-TC-023855.step2.timeout-reversal.json<br>TC-023856 → TD-TC-023856.step1.purchase.json, TD-TC-023856.step2.timeout-reversal.json<br>TC-023864 → TD-TC-023864.step1.purchase.json, TD-TC-023864.step2.timeout-reversal.json, TD-TC-023864.step3.timeout-reversal.json<br>TC-023865 → TD-TC-023865.step1.purchase.json, TD-TC-023865.step2.timeout-reversal.json<br>TC-023886 → TD-TC-023886.step1.purchase.json, TD-TC-023886.step2.reversal.json<br>TC-023887 → TD-TC-023887.step1.purchase.json, TD-TC-023887.step2.reversal.json<br>TC-023888 → TD-TC-023888.step1.purchase.json, TD-TC-023888.step2.timeout-reversal.json<br>TC-023889 → TD-TC-023889.step1.purchase.json, TD-TC-023889.step2.timeout-reversal.json<br>TC-023897 → TD-TC-023897.step1.purchase.json, TD-TC-023897.step2.timeout-reversal.json, TD-TC-023897.step3.timeout-reversal.json<br>TC-023898 → TD-TC-023898.step1.purchase.json, TD-TC-023898.step2.timeout-reversal.json<br>TC-023919 → TD-TC-023919.step1.purchase.json, TD-TC-023919.step2.reversal.json<br>TC-023920 → TD-TC-023920.step1.purchase.json, TD-TC-023920.step2.reversal.json<br>TC-023921 → TD-TC-023921.step1.purchase.json, TD-TC-023921.step2.timeout-reversal.json<br>TC-023922 → TD-TC-023922.step1.purchase.json, TD-TC-023922.step2.timeout-reversal.json<br>TC-023928 → TD-TC-023928.step1.purchase.json, TD-TC-023928.step2.timeout-reversal.json, TD-TC-023928.step3.timeout-reversal.json<br>TC-023929 → TD-TC-023929.step1.purchase.json, TD-TC-023929.step2.timeout-reversal.json<br>TC-023952 → TD-TC-023952.step1.purchase.json, TD-TC-023952.step2.reversal.json<br>TC-023953 → TD-TC-023953.step1.purchase.json, TD-TC-023953.step2.reversal.json<br>TC-023954 → TD-TC-023954.step1.purchase.json, TD-TC-023954.step2.timeout-reversal.json<br>TC-023955 → TD-TC-023955.step1.purchase.json, TD-TC-023955.step2.timeout-reversal.json<br>TC-023963 → TD-TC-023963.step1.purchase.json, TD-TC-023963.step2.timeout-reversal.json, TD-TC-023963.step3.timeout-reversal.json<br>TC-023964 → TD-TC-023964.step1.purchase.json, TD-TC-023964.step2.timeout-reversal.json<br>TC-023975 → TD-TC-023975.step1.auth-only.json, TD-TC-023975.step2.completion.json<br>TC-023976 → TD-TC-023976.step1.auth-only.json, TD-TC-023976.step2.completion.json<br>TC-023985 → TD-TC-023985.step1.auth-only.json, TD-TC-023985.step2.completion.json<br>TC-023986 → TD-TC-023986.json<br>TC-023988 → TD-TC-023988.step1.auth-only.json, TD-TC-023988.step2.completion.json<br>TC-023989 → TD-TC-023989.step1.auth-only.json, TD-TC-023989.step2.completion.json<br>TC-023998 → TD-TC-023998.step1.auth-only.json, TD-TC-023998.step2.completion.json<br>TC-023999 → TD-TC-023999.json<br>TC-024001 → TD-TC-024001.step1.auth-only.json, TD-TC-024001.step2.completion.json<br>TC-024002 → TD-TC-024002.step1.auth-only.json, TD-TC-024002.step2.completion.json<br>TC-024011 → TD-TC-024011.step1.auth-only.json, TD-TC-024011.step2.completion.json<br>TC-024012 → TD-TC-024012.json<br>TC-024014 → TD-TC-024014.step1.auth-only.json, TD-TC-024014.step2.completion.json<br>TC-024015 → TD-TC-024015.step1.auth-only.json, TD-TC-024015.step2.completion.json<br>TC-024024 → TD-TC-024024.step1.auth-only.json, TD-TC-024024.step2.completion.json<br>TC-024025 → TD-TC-024025.json<br>TC-024027 → TD-TC-024027.step1.auth-only.json, TD-TC-024027.step2.completion.json<br>TC-024028 → TD-TC-024028.step1.auth-only.json, TD-TC-024028.step2.completion.json<br>TC-024036 → TD-TC-024036.step1.auth-only.json, TD-TC-024036.step2.completion.json<br>TC-024037 → TD-TC-024037.json<br>TC-024039 → TD-TC-024039.step1.auth-only.json, TD-TC-024039.step2.completion.json<br>TC-024040 → TD-TC-024040.step1.auth-only.json, TD-TC-024040.step2.completion.json<br>TC-024049 → TD-TC-024049.step1.auth-only.json, TD-TC-024049.step2.completion.json<br>TC-024050 → TD-TC-024050.json<br>TC-024053 → TD-TC-024053.step1.return.json, TD-TC-024053.step2.void-return.json<br>TC-024054 → TD-TC-024054.step1.return.json, TD-TC-024054.step2.void-return.json<br>TC-024056 → TD-TC-024056.step1.return.json, TD-TC-024056.step2.void-return.json, TD-TC-024056.step3.void-return.json<br>TC-024060 → TD-TC-024060.json<br>TC-024062 → TD-TC-024062.step1.return.json, TD-TC-024062.step2.void-return.json<br>TC-024063 → TD-TC-024063.step1.return.json, TD-TC-024063.step2.void-return.json<br>TC-024065 → TD-TC-024065.step1.return.json, TD-TC-024065.step2.void-return.json, TD-TC-024065.step3.void-return.json<br>TC-024069 → TD-TC-024069.json<br>TC-024071 → TD-TC-024071.step1.return.json, TD-TC-024071.step2.void-return.json<br>TC-024072 → TD-TC-024072.step1.return.json, TD-TC-024072.step2.void-return.json<br>TC-024074 → TD-TC-024074.step1.return.json, TD-TC-024074.step2.void-return.json, TD-TC-024074.step3.void-return.json<br>TC-024078 → TD-TC-024078.json<br>TC-024080 → TD-TC-024080.step1.return.json, TD-TC-024080.step2.void-return.json<br>TC-024081 → TD-TC-024081.step1.return.json, TD-TC-024081.step2.void-return.json<br>TC-024083 → TD-TC-024083.step1.return.json, TD-TC-024083.step2.void-return.json, TD-TC-024083.step3.void-return.json<br>TC-024087 → TD-TC-024087.json<br>TC-024089 → TD-TC-024089.step1.return.json, TD-TC-024089.step2.void-return.json<br>TC-024090 → TD-TC-024090.step1.return.json, TD-TC-024090.step2.void-return.json<br>TC-024092 → TD-TC-024092.step1.return.json, TD-TC-024092.step2.void-return.json, TD-TC-024092.step3.void-return.json<br>TC-024095 → TD-TC-024095.json<br>TC-024097 → TD-TC-024097.step1.return.json, TD-TC-024097.step2.void-return.json<br>TC-024098 → TD-TC-024098.step1.return.json, TD-TC-024098.step2.void-return.json<br>TC-024100 → TD-TC-024100.step1.return.json, TD-TC-024100.step2.void-return.json, TD-TC-024100.step3.void-return.json<br>TC-024104 → TD-TC-024104.json<br>TC-024112 → TD-TC-024112.step1.purchase.json, TD-TC-024112.step2.reversal.json, TD-TC-024112.step3.reversal.json<br>TC-024113 → TD-TC-024113.json<br>TC-024115 → TD-TC-024115.step1.purchase.json, TD-TC-024115.step2.reversal.json, TD-TC-024115.step3.reversal.json<br>TC-024116 → TD-TC-024116.json<br>TC-024118 → TD-TC-024118.step1.purchase.json, TD-TC-024118.step2.reversal.json, TD-TC-024118.step3.reversal.json<br>TC-024119 → TD-TC-024119.json<br>TC-024121 → TD-TC-024121.step1.purchase.json, TD-TC-024121.step2.reversal.json, TD-TC-024121.step3.reversal.json<br>TC-024122 → TD-TC-024122.json<br>TC-024124 → TD-TC-024124.step1.purchase.json, TD-TC-024124.step2.reversal.json, TD-TC-024124.step3.reversal.json<br>TC-024125 → TD-TC-024125.json<br>TC-024128 → TD-TC-024128.json<br>TC-024131 → TD-TC-024131.json<br>TC-024134 → TD-TC-024134.json<br>TC-024137 → TD-TC-024137.json<br>TC-024140 → TD-TC-024140.json<br>TC-024147 → TD-TC-024147.json<br>TC-024148 → TD-TC-024148.json<br>TC-024149 → TD-TC-024149.json<br>TC-024150 → TD-TC-024150.json<br>TC-024151 → TD-TC-024151.json<br>TC-024152 → TD-TC-024152.json<br>TC-024153 → TD-TC-024153.json<br>TC-024154 → TD-TC-024154.json<br>TC-024155 → TD-TC-024155.json<br>TC-024156 → TD-TC-024156.json<br>TC-024157 → TD-TC-024157.json<br>TC-024158 → TD-TC-024158.json<br>TC-024159 → TD-TC-024159.json<br>TC-024162 → TD-TC-024162.json<br>TC-024163 → TD-TC-024163.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-023781.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/cardlock_bp_paypoint_fleet/Cardlock_(BP_PayPoint)_Fleet_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023782** (BR28_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-023782.step1.purchase.json`, `TD-TC-023782.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-023782.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5560947909283320`**<br>• **Card Discretionary Block Data** = **`28081013424826003812`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`237821`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-023782.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5560947909283320`**<br>• **Card Discretionary Block Data** = **`2808`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`237821`**<br>• **Approval Number** = **`DPZD3Q`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-023782.step1.purchase.json line 10](<../../../../30_11_11_full_run/cardlock_bp_paypoint_fleet/test_data/TD-TC-023782.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**15 TCs** (Main)<br>TC-023919 → TD-TC-023919.step1.purchase.json, TD-TC-023919.step2.reversal.json<br>TC-023920 → TD-TC-023920.step1.purchase.json, TD-TC-023920.step2.reversal.json<br>TC-023921 → TD-TC-023921.step1.purchase.json, TD-TC-023921.step2.timeout-reversal.json<br>TC-023922 → TD-TC-023922.step1.purchase.json, TD-TC-023922.step2.timeout-reversal.json<br>TC-023928 → TD-TC-023928.step1.purchase.json, TD-TC-023928.step2.timeout-reversal.json, TD-TC-023928.step3.timeout-reversal.json<br>TC-023929 → TD-TC-023929.step1.purchase.json, TD-TC-023929.step2.timeout-reversal.json<br>TC-024027 → TD-TC-024027.step1.auth-only.json, TD-TC-024027.step2.completion.json<br>TC-024028 → TD-TC-024028.step1.auth-only.json, TD-TC-024028.step2.completion.json<br>TC-024036 → TD-TC-024036.step1.auth-only.json, TD-TC-024036.step2.completion.json<br>TC-024037 → TD-TC-024037.json<br>TC-024089 → TD-TC-024089.step1.return.json, TD-TC-024089.step2.void-return.json<br>TC-024090 → TD-TC-024090.step1.return.json, TD-TC-024090.step2.void-return.json<br>TC-024092 → TD-TC-024092.step1.return.json, TD-TC-024092.step2.void-return.json, TD-TC-024092.step3.void-return.json<br>TC-024095 → TD-TC-024095.json<br>TC-024163 → TD-TC-024163.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/cardlock_bp_paypoint_fleet/Cardlock_(BP_PayPoint)_Fleet_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023919** (BR28_TS5_TC12)<br>**Name:** *"BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-023919.step1.purchase.json`, `TD-TC-023919.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-023919.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5565655143228796`**<br>• **Card Discretionary Block Data** = **`0927`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`239191`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-023919.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5565655143228796`**<br>• **Card Discretionary Block Data** = **`0927`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`K73FKJ`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-023919.step1.purchase.json line 58](<../../../../30_11_11_full_run/cardlock_bp_paypoint_fleet/test_data/TD-TC-023919.step1.purchase.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-024153 → TD-TC-024153.json<br>TC-024159 → TD-TC-024159.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Table 005 value is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Table 005 value is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** 021<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.548** (printed Appendix I-6), Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005): "Point-of-Service Entry Mode Information" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548>)<br>
**ATL105 2026-3, PDF p.631** (printed Appendix J-1), Appendix J. Valid Point-of-Service Entry Mode Codes: "02 Magnetic stripe read with partial track data" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=631>)<br>
**ATL105 2026-3, PDF p.632** (printed Appendix J-2), Appendix J. Valid Point-of-Service Entry Mode Codes: "1 PIN entry capability (including both EMV Contact and Contactless)" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=632>)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243>)<br>
**ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548>)<br>
**Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=228>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/cardlock_bp_paypoint_fleet/Cardlock_(BP_PayPoint)_Fleet_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024153** (BR28_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Partial Approval Indicator one byte over its documented maximum length (1) → declined"*<br>**Goal:** Partial Approval Indicator one byte over its documented maximum length (1)<br>**File:** `TD-TC-024153.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `089`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `001`<br>• **Account Number** = **`5560949409930962`**<br>• **Card Discretionary Block Data** = **`32121013737576064112`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`241531`**<br>• **Partial Approval Indicator** = **`00`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-024153.json line 58](<../../../../30_11_11_full_run/cardlock_bp_paypoint_fleet/test_data/TD-TC-024153.json#L58>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-024163 → TD-TC-024163.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/cardlock_bp_paypoint_fleet/Cardlock_(BP_PayPoint)_Fleet_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024163** (BR28_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined"*<br>**Goal:** Enhanced Fleet Request (segment 145) omitted where p.561 requires it<br>**File:** `TD-TC-024163.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5561009449567032`**<br>• **Card Discretionary Block Data** = **`0430`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`241631`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-024163.json line 58](<../../../../30_11_11_full_run/cardlock_bp_paypoint_fleet/test_data/TD-TC-024163.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**259 TCs** (Main)<br>TC-023769 → TD-TC-023769.json<br>TC-023770 → TD-TC-023770.json<br>TC-023771 → TD-TC-023771.json<br>TC-023772 → TD-TC-023772.json<br>TC-023773 → TD-TC-023773.json<br>TC-023774 → TD-TC-023774.json<br>TC-023776 → TD-TC-023776.json<br>TC-023777 → TD-TC-023777.json<br>TC-023778 → TD-TC-023778.json<br>TC-023779 → TD-TC-023779.json<br>TC-023785 → TD-TC-023785.json<br>TC-023787 → TD-TC-023787.json<br>TC-023788 → TD-TC-023788.json<br>TC-023789 → TD-TC-023789.json<br>TC-023790 → TD-TC-023790.step1.purchase.json, TD-TC-023790.step2.reversal.json<br>TC-023791 → TD-TC-023791.step1.purchase.json, TD-TC-023791.step2.timeout-reversal.json<br>TC-023794 → TD-TC-023794.step1.purchase.json, TD-TC-023794.step2.timeout-reversal.json<br>TC-023795 → TD-TC-023795.step1.purchase.json, TD-TC-023795.step2.timeout-reversal.json<br>TC-023796 → TD-TC-023796.step1.purchase.json, TD-TC-023796.step2.timeout-reversal.json, TD-TC-023796.step3.timeout-reversal.json, TD-TC-023796.step4.timeout-reversal.json<br>TC-023797 → TD-TC-023797.step1.purchase.json, TD-TC-023797.step2.reversal.json, TD-TC-023797.step3.totals.json<br>TC-023798 → TD-TC-023798.step1.purchase.json, TD-TC-023798.step2.totals.json<br>TC-023799 → TD-TC-023799.json<br>TC-023800 → TD-TC-023800.json<br>TC-023802 → TD-TC-023802.json<br>TC-023803 → TD-TC-023803.json<br>TC-023805 → TD-TC-023805.json<br>TC-023807 → TD-TC-023807.json<br>TC-023808 → TD-TC-023808.json<br>TC-023809 → TD-TC-023809.json<br>TC-023810 → TD-TC-023810.json<br>TC-023811 → TD-TC-023811.json<br>TC-023812 → TD-TC-023812.json<br>TC-023813 → TD-TC-023813.json<br>TC-023815 → TD-TC-023815.json<br>TC-023816 → TD-TC-023816.json<br>TC-023817 → TD-TC-023817.json<br>TC-023818 → TD-TC-023818.json<br>TC-023824 → TD-TC-023824.json<br>TC-023826 → TD-TC-023826.json<br>TC-023827 → TD-TC-023827.json<br>TC-023828 → TD-TC-023828.json<br>TC-023829 → TD-TC-023829.step1.purchase.json, TD-TC-023829.step2.reversal.json<br>TC-023830 → TD-TC-023830.step1.purchase.json, TD-TC-023830.step2.timeout-reversal.json<br>TC-023833 → TD-TC-023833.step1.purchase.json, TD-TC-023833.step2.timeout-reversal.json<br>TC-023834 → TD-TC-023834.step1.purchase.json, TD-TC-023834.step2.timeout-reversal.json<br>TC-023835 → TD-TC-023835.step1.purchase.json, TD-TC-023835.step2.timeout-reversal.json, TD-TC-023835.step3.timeout-reversal.json, TD-TC-023835.step4.timeout-reversal.json<br>TC-023836 → TD-TC-023836.step1.purchase.json, TD-TC-023836.step2.reversal.json, TD-TC-023836.step3.totals.json<br>TC-023837 → TD-TC-023837.step1.purchase.json, TD-TC-023837.step2.totals.json<br>TC-023838 → TD-TC-023838.json<br>TC-023839 → TD-TC-023839.json<br>TC-023841 → TD-TC-023841.json<br>TC-023842 → TD-TC-023842.json<br>TC-023843 → TD-TC-023843.json<br>TC-023844 → TD-TC-023844.json<br>TC-023845 → TD-TC-023845.json<br>TC-023846 → TD-TC-023846.json<br>TC-023848 → TD-TC-023848.json<br>TC-023849 → TD-TC-023849.json<br>TC-023850 → TD-TC-023850.json<br>TC-023851 → TD-TC-023851.json<br>TC-023857 → TD-TC-023857.json<br>TC-023859 → TD-TC-023859.json<br>TC-023860 → TD-TC-023860.json<br>TC-023861 → TD-TC-023861.json<br>TC-023862 → TD-TC-023862.step1.purchase.json, TD-TC-023862.step2.reversal.json<br>TC-023863 → TD-TC-023863.step1.purchase.json, TD-TC-023863.step2.timeout-reversal.json<br>TC-023866 → TD-TC-023866.step1.purchase.json, TD-TC-023866.step2.timeout-reversal.json<br>TC-023867 → TD-TC-023867.step1.purchase.json, TD-TC-023867.step2.timeout-reversal.json<br>TC-023868 → TD-TC-023868.step1.purchase.json, TD-TC-023868.step2.timeout-reversal.json, TD-TC-023868.step3.timeout-reversal.json, TD-TC-023868.step4.timeout-reversal.json<br>TC-023869 → TD-TC-023869.step1.purchase.json, TD-TC-023869.step2.reversal.json, TD-TC-023869.step3.totals.json<br>TC-023870 → TD-TC-023870.step1.purchase.json, TD-TC-023870.step2.totals.json<br>TC-023871 → TD-TC-023871.json<br>TC-023872 → TD-TC-023872.json<br>TC-023874 → TD-TC-023874.json<br>TC-023875 → TD-TC-023875.json<br>TC-023876 → TD-TC-023876.json<br>TC-023877 → TD-TC-023877.json<br>TC-023878 → TD-TC-023878.json<br>TC-023879 → TD-TC-023879.json<br>TC-023881 → TD-TC-023881.json<br>TC-023882 → TD-TC-023882.json<br>TC-023883 → TD-TC-023883.json<br>TC-023884 → TD-TC-023884.json<br>TC-023890 → TD-TC-023890.json<br>TC-023892 → TD-TC-023892.json<br>TC-023893 → TD-TC-023893.json<br>TC-023894 → TD-TC-023894.json<br>TC-023895 → TD-TC-023895.step1.purchase.json, TD-TC-023895.step2.reversal.json<br>TC-023896 → TD-TC-023896.step1.purchase.json, TD-TC-023896.step2.timeout-reversal.json<br>TC-023899 → TD-TC-023899.step1.purchase.json, TD-TC-023899.step2.timeout-reversal.json<br>TC-023900 → TD-TC-023900.step1.purchase.json, TD-TC-023900.step2.timeout-reversal.json<br>TC-023901 → TD-TC-023901.step1.purchase.json, TD-TC-023901.step2.timeout-reversal.json, TD-TC-023901.step3.timeout-reversal.json, TD-TC-023901.step4.timeout-reversal.json<br>TC-023902 → TD-TC-023902.step1.purchase.json, TD-TC-023902.step2.reversal.json, TD-TC-023902.step3.totals.json<br>TC-023903 → TD-TC-023903.step1.purchase.json, TD-TC-023903.step2.totals.json<br>TC-023904 → TD-TC-023904.json<br>TC-023905 → TD-TC-023905.json<br>TC-023907 → TD-TC-023907.json<br>TC-023908 → TD-TC-023908.json<br>TC-023909 → TD-TC-023909.json<br>TC-023910 → TD-TC-023910.json<br>TC-023911 → TD-TC-023911.json<br>TC-023912 → TD-TC-023912.json<br>TC-023914 → TD-TC-023914.json<br>TC-023915 → TD-TC-023915.json<br>TC-023916 → TD-TC-023916.json<br>TC-023917 → TD-TC-023917.json<br>TC-023923 → TD-TC-023923.json<br>TC-023924 → TD-TC-023924.json<br>TC-023925 → TD-TC-023925.json<br>TC-023926 → TD-TC-023926.step1.purchase.json, TD-TC-023926.step2.reversal.json<br>TC-023927 → TD-TC-023927.step1.purchase.json, TD-TC-023927.step2.timeout-reversal.json<br>TC-023930 → TD-TC-023930.step1.purchase.json, TD-TC-023930.step2.timeout-reversal.json<br>TC-023931 → TD-TC-023931.step1.purchase.json, TD-TC-023931.step2.timeout-reversal.json<br>TC-023932 → TD-TC-023932.step1.purchase.json, TD-TC-023932.step2.timeout-reversal.json, TD-TC-023932.step3.timeout-reversal.json, TD-TC-023932.step4.timeout-reversal.json<br>TC-023933 → TD-TC-023933.step1.purchase.json, TD-TC-023933.step2.reversal.json, TD-TC-023933.step3.totals.json<br>TC-023934 → TD-TC-023934.step1.purchase.json, TD-TC-023934.step2.totals.json<br>TC-023935 → TD-TC-023935.json<br>TC-023936 → TD-TC-023936.json<br>TC-023939 → TD-TC-023939.json<br>TC-023940 → TD-TC-023940.json<br>TC-023941 → TD-TC-023941.json<br>TC-023942 → TD-TC-023942.json<br>TC-023943 → TD-TC-023943.json<br>TC-023944 → TD-TC-023944.json<br>TC-023945 → TD-TC-023945.json<br>TC-023947 → TD-TC-023947.json<br>TC-023948 → TD-TC-023948.json<br>TC-023949 → TD-TC-023949.json<br>TC-023950 → TD-TC-023950.json<br>TC-023956 → TD-TC-023956.json<br>TC-023958 → TD-TC-023958.json<br>TC-023959 → TD-TC-023959.json<br>TC-023960 → TD-TC-023960.json<br>TC-023961 → TD-TC-023961.step1.purchase.json, TD-TC-023961.step2.reversal.json<br>TC-023962 → TD-TC-023962.step1.purchase.json, TD-TC-023962.step2.timeout-reversal.json<br>TC-023965 → TD-TC-023965.step1.purchase.json, TD-TC-023965.step2.timeout-reversal.json<br>TC-023966 → TD-TC-023966.step1.purchase.json, TD-TC-023966.step2.timeout-reversal.json<br>TC-023967 → TD-TC-023967.step1.purchase.json, TD-TC-023967.step2.timeout-reversal.json, TD-TC-023967.step3.timeout-reversal.json, TD-TC-023967.step4.timeout-reversal.json<br>TC-023968 → TD-TC-023968.step1.purchase.json, TD-TC-023968.step2.reversal.json, TD-TC-023968.step3.totals.json<br>TC-023969 → TD-TC-023969.step1.purchase.json, TD-TC-023969.step2.totals.json<br>TC-023970 → TD-TC-023970.json<br>TC-023971 → TD-TC-023971.json<br>TC-023973 → TD-TC-023973.step1.auth-only.json, TD-TC-023973.step2.completion.json<br>TC-023974 → TD-TC-023974.json<br>TC-023977 → TD-TC-023977.step1.auth-only.json, TD-TC-023977.step2.completion.json<br>TC-023978 → TD-TC-023978.step1.auth-only.json, TD-TC-023978.step2.completion.json, TD-TC-023978.step3.reversal.json<br>TC-023979 → TD-TC-023979.step1.auth-only.json, TD-TC-023979.step2.completion.json, TD-TC-023979.step3.timeout-reversal.json<br>TC-023980 → TD-TC-023980.step1.auth-only.json, TD-TC-023980.step2.completion.json<br>TC-023981 → TD-TC-023981.step1.auth-only.json, TD-TC-023981.step2.completion.json<br>TC-023982 → TD-TC-023982.step1.auth-only.json, TD-TC-023982.step2.completion.json, TD-TC-023982.step3.totals.json<br>TC-023983 → TD-TC-023983.step1.auth-only.json, TD-TC-023983.step2.totals.json<br>TC-023987 → TD-TC-023987.json<br>TC-023990 → TD-TC-023990.step1.auth-only.json, TD-TC-023990.step2.completion.json<br>TC-023991 → TD-TC-023991.step1.auth-only.json, TD-TC-023991.step2.completion.json, TD-TC-023991.step3.reversal.json<br>TC-023992 → TD-TC-023992.step1.auth-only.json, TD-TC-023992.step2.completion.json, TD-TC-023992.step3.timeout-reversal.json<br>TC-023993 → TD-TC-023993.step1.auth-only.json, TD-TC-023993.step2.completion.json<br>TC-023994 → TD-TC-023994.step1.auth-only.json, TD-TC-023994.step2.completion.json<br>TC-023995 → TD-TC-023995.step1.auth-only.json, TD-TC-023995.step2.completion.json, TD-TC-023995.step3.totals.json<br>TC-023996 → TD-TC-023996.step1.auth-only.json, TD-TC-023996.step2.totals.json<br>TC-024000 → TD-TC-024000.json<br>TC-024003 → TD-TC-024003.step1.auth-only.json, TD-TC-024003.step2.completion.json<br>TC-024004 → TD-TC-024004.step1.auth-only.json, TD-TC-024004.step2.completion.json, TD-TC-024004.step3.reversal.json<br>TC-024005 → TD-TC-024005.step1.auth-only.json, TD-TC-024005.step2.completion.json, TD-TC-024005.step3.timeout-reversal.json<br>TC-024006 → TD-TC-024006.step1.auth-only.json, TD-TC-024006.step2.completion.json<br>TC-024007 → TD-TC-024007.step1.auth-only.json, TD-TC-024007.step2.completion.json<br>TC-024008 → TD-TC-024008.step1.auth-only.json, TD-TC-024008.step2.completion.json, TD-TC-024008.step3.totals.json<br>TC-024009 → TD-TC-024009.step1.auth-only.json, TD-TC-024009.step2.totals.json<br>TC-024013 → TD-TC-024013.json<br>TC-024016 → TD-TC-024016.step1.auth-only.json, TD-TC-024016.step2.completion.json<br>TC-024017 → TD-TC-024017.step1.auth-only.json, TD-TC-024017.step2.completion.json, TD-TC-024017.step3.reversal.json<br>TC-024018 → TD-TC-024018.step1.auth-only.json, TD-TC-024018.step2.completion.json, TD-TC-024018.step3.timeout-reversal.json<br>TC-024019 → TD-TC-024019.step1.auth-only.json, TD-TC-024019.step2.completion.json<br>TC-024020 → TD-TC-024020.step1.auth-only.json, TD-TC-024020.step2.completion.json<br>TC-024021 → TD-TC-024021.step1.auth-only.json, TD-TC-024021.step2.completion.json, TD-TC-024021.step3.totals.json<br>TC-024022 → TD-TC-024022.step1.auth-only.json, TD-TC-024022.step2.totals.json<br>TC-024026 → TD-TC-024026.json<br>TC-024029 → TD-TC-024029.step1.auth-only.json, TD-TC-024029.step2.completion.json<br>TC-024030 → TD-TC-024030.step1.auth-only.json, TD-TC-024030.step2.completion.json, TD-TC-024030.step3.reversal.json<br>TC-024031 → TD-TC-024031.step1.auth-only.json, TD-TC-024031.step2.completion.json, TD-TC-024031.step3.timeout-reversal.json<br>TC-024032 → TD-TC-024032.step1.auth-only.json, TD-TC-024032.step2.completion.json<br>TC-024033 → TD-TC-024033.step1.auth-only.json, TD-TC-024033.step2.completion.json<br>TC-024034 → TD-TC-024034.step1.auth-only.json, TD-TC-024034.step2.completion.json, TD-TC-024034.step3.totals.json<br>TC-024035 → TD-TC-024035.step1.auth-only.json, TD-TC-024035.step2.totals.json<br>TC-024038 → TD-TC-024038.json<br>TC-024041 → TD-TC-024041.step1.auth-only.json, TD-TC-024041.step2.completion.json<br>TC-024042 → TD-TC-024042.step1.auth-only.json, TD-TC-024042.step2.completion.json, TD-TC-024042.step3.reversal.json<br>TC-024043 → TD-TC-024043.step1.auth-only.json, TD-TC-024043.step2.completion.json, TD-TC-024043.step3.timeout-reversal.json<br>TC-024044 → TD-TC-024044.step1.auth-only.json, TD-TC-024044.step2.completion.json<br>TC-024045 → TD-TC-024045.step1.auth-only.json, TD-TC-024045.step2.completion.json<br>TC-024046 → TD-TC-024046.step1.auth-only.json, TD-TC-024046.step2.completion.json, TD-TC-024046.step3.totals.json<br>TC-024047 → TD-TC-024047.step1.auth-only.json, TD-TC-024047.step2.totals.json<br>TC-024051 → TD-TC-024051.step1.return.json, TD-TC-024051.step2.void-return.json<br>TC-024052 → TD-TC-024052.json<br>TC-024055 → TD-TC-024055.step1.return.json, TD-TC-024055.step2.void-return.json<br>TC-024057 → TD-TC-024057.step1.return.json, TD-TC-024057.step2.void-return.json, TD-TC-024057.step3.totals.json<br>TC-024058 → TD-TC-024058.step1.return.json, TD-TC-024058.step2.totals.json<br>TC-024061 → TD-TC-024061.json<br>TC-024064 → TD-TC-024064.step1.return.json, TD-TC-024064.step2.void-return.json<br>TC-024066 → TD-TC-024066.step1.return.json, TD-TC-024066.step2.void-return.json, TD-TC-024066.step3.totals.json<br>TC-024067 → TD-TC-024067.step1.return.json, TD-TC-024067.step2.totals.json<br>TC-024070 → TD-TC-024070.json<br>TC-024073 → TD-TC-024073.step1.return.json, TD-TC-024073.step2.void-return.json<br>TC-024075 → TD-TC-024075.step1.return.json, TD-TC-024075.step2.void-return.json, TD-TC-024075.step3.totals.json<br>TC-024076 → TD-TC-024076.step1.return.json, TD-TC-024076.step2.totals.json<br>TC-024079 → TD-TC-024079.json<br>TC-024082 → TD-TC-024082.step1.return.json, TD-TC-024082.step2.void-return.json<br>TC-024084 → TD-TC-024084.step1.return.json, TD-TC-024084.step2.void-return.json, TD-TC-024084.step3.totals.json<br>TC-024085 → TD-TC-024085.step1.return.json, TD-TC-024085.step2.totals.json<br>TC-024088 → TD-TC-024088.json<br>TC-024091 → TD-TC-024091.step1.return.json, TD-TC-024091.step2.void-return.json<br>TC-024093 → TD-TC-024093.step1.return.json, TD-TC-024093.step2.void-return.json, TD-TC-024093.step3.totals.json<br>TC-024094 → TD-TC-024094.step1.return.json, TD-TC-024094.step2.totals.json<br>TC-024096 → TD-TC-024096.json<br>TC-024099 → TD-TC-024099.step1.return.json, TD-TC-024099.step2.void-return.json<br>TC-024101 → TD-TC-024101.step1.return.json, TD-TC-024101.step2.void-return.json, TD-TC-024101.step3.totals.json<br>TC-024102 → TD-TC-024102.step1.return.json, TD-TC-024102.step2.totals.json<br>TC-024105 → TD-TC-024105.json<br>TC-024106 → TD-TC-024106.json<br>TC-024107 → TD-TC-024107.json<br>TC-024108 → TD-TC-024108.json<br>TC-024109 → TD-TC-024109.json<br>TC-024110 → TD-TC-024110.json<br>TC-024114 → TD-TC-024114.json<br>TC-024117 → TD-TC-024117.json<br>TC-024120 → TD-TC-024120.json<br>TC-024123 → TD-TC-024123.json<br>TC-024126 → TD-TC-024126.json<br>TC-024127 → TD-TC-024127.json<br>TC-024129 → TD-TC-024129.json<br>TC-024130 → TD-TC-024130.json<br>TC-024132 → TD-TC-024132.json<br>TC-024133 → TD-TC-024133.json<br>TC-024135 → TD-TC-024135.json<br>TC-024136 → TD-TC-024136.json<br>TC-024138 → TD-TC-024138.json<br>TC-024139 → TD-TC-024139.json<br>TC-024141 → TD-TC-024141.json<br>TC-024142 → TD-TC-024142.json<br>TC-024143 → TD-TC-024143.json<br>TC-024144 → TD-TC-024144.json<br>TC-024145 → TD-TC-024145.json<br>TC-024164 → TD-TC-024164.json<br>TC-024165 → TD-TC-024165.json<br>TC-024166 → TD-TC-024166.json<br>TC-024167 → TD-TC-024167.json<br>TC-024168 → TD-TC-024168.json<br>TC-024169 → TD-TC-024169.json<br>TC-024170 → TD-TC-024170.json<br>TC-024171 → TD-TC-024171.json<br>TC-024172 → TD-TC-024172.json<br>TC-024173 → TD-TC-024173.json<br>TC-024174 → TD-TC-024174.json<br>TC-024175 → TD-TC-024175.json<br>TC-024176 → TD-TC-024176.json<br>TC-024177 → TD-TC-024177.json<br>TC-024178 → TD-TC-024178.json<br>TC-024179 → TD-TC-024179.json<br>TC-024180 → TD-TC-024180.json<br>TC-024181 → TD-TC-024181.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-023768.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/cardlock_bp_paypoint_fleet/Cardlock_(BP_PayPoint)_Fleet_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023769** (BR28_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-023769.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5562957182719161`**<br>• **Card Discretionary Block Data** = **`31051010840117175512`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`237691`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-023769.json line 10](<../../../../30_11_11_full_run/cardlock_bp_paypoint_fleet/test_data/TD-TC-023769.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**35 TCs** (Main)<br>TC-023907 → TD-TC-023907.json<br>TC-023908 → TD-TC-023908.json<br>TC-023909 → TD-TC-023909.json<br>TC-023910 → TD-TC-023910.json<br>TC-023911 → TD-TC-023911.json<br>TC-023912 → TD-TC-023912.json<br>TC-023914 → TD-TC-023914.json<br>TC-023915 → TD-TC-023915.json<br>TC-023916 → TD-TC-023916.json<br>TC-023917 → TD-TC-023917.json<br>TC-023923 → TD-TC-023923.json<br>TC-023924 → TD-TC-023924.json<br>TC-023925 → TD-TC-023925.json<br>TC-023926 → TD-TC-023926.step1.purchase.json, TD-TC-023926.step2.reversal.json<br>TC-023927 → TD-TC-023927.step1.purchase.json, TD-TC-023927.step2.timeout-reversal.json<br>TC-023930 → TD-TC-023930.step1.purchase.json, TD-TC-023930.step2.timeout-reversal.json<br>TC-023931 → TD-TC-023931.step1.purchase.json, TD-TC-023931.step2.timeout-reversal.json<br>TC-023932 → TD-TC-023932.step1.purchase.json, TD-TC-023932.step2.timeout-reversal.json, TD-TC-023932.step3.timeout-reversal.json, TD-TC-023932.step4.timeout-reversal.json<br>TC-023933 → TD-TC-023933.step1.purchase.json, TD-TC-023933.step2.reversal.json, TD-TC-023933.step3.totals.json<br>TC-023934 → TD-TC-023934.step1.purchase.json, TD-TC-023934.step2.totals.json<br>TC-023935 → TD-TC-023935.json<br>TC-023936 → TD-TC-023936.json<br>TC-023939 → TD-TC-023939.json<br>TC-024026 → TD-TC-024026.json<br>TC-024029 → TD-TC-024029.step1.auth-only.json, TD-TC-024029.step2.completion.json<br>TC-024030 → TD-TC-024030.step1.auth-only.json, TD-TC-024030.step2.completion.json, TD-TC-024030.step3.reversal.json<br>TC-024031 → TD-TC-024031.step1.auth-only.json, TD-TC-024031.step2.completion.json, TD-TC-024031.step3.timeout-reversal.json<br>TC-024032 → TD-TC-024032.step1.auth-only.json, TD-TC-024032.step2.completion.json<br>TC-024033 → TD-TC-024033.step1.auth-only.json, TD-TC-024033.step2.completion.json<br>TC-024034 → TD-TC-024034.step1.auth-only.json, TD-TC-024034.step2.completion.json, TD-TC-024034.step3.totals.json<br>TC-024035 → TD-TC-024035.step1.auth-only.json, TD-TC-024035.step2.totals.json<br>TC-024088 → TD-TC-024088.json<br>TC-024091 → TD-TC-024091.step1.return.json, TD-TC-024091.step2.void-return.json<br>TC-024093 → TD-TC-024093.step1.return.json, TD-TC-024093.step2.void-return.json, TD-TC-024093.step3.totals.json<br>TC-024094 → TD-TC-024094.step1.return.json, TD-TC-024094.step2.totals.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/cardlock_bp_paypoint_fleet/Cardlock_(BP_PayPoint)_Fleet_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023907** (BR28_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-023907.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5565256453019956`**<br>• **Card Discretionary Block Data** = **`0529`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`239071`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-023907.json line 58](<../../../../30_11_11_full_run/cardlock_bp_paypoint_fleet/test_data/TD-TC-023907.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**30 TCs** (Main)<br>TC-023798 → TD-TC-023798.step1.purchase.json, TD-TC-023798.step2.totals.json<br>TC-023837 → TD-TC-023837.step1.purchase.json, TD-TC-023837.step2.totals.json<br>TC-023870 → TD-TC-023870.step1.purchase.json, TD-TC-023870.step2.totals.json<br>TC-023903 → TD-TC-023903.step1.purchase.json, TD-TC-023903.step2.totals.json<br>TC-023934 → TD-TC-023934.step1.purchase.json, TD-TC-023934.step2.totals.json<br>TC-023969 → TD-TC-023969.step1.purchase.json, TD-TC-023969.step2.totals.json<br>TC-023982 → TD-TC-023982.step1.auth-only.json, TD-TC-023982.step2.completion.json, TD-TC-023982.step3.totals.json<br>TC-023983 → TD-TC-023983.step1.auth-only.json, TD-TC-023983.step2.totals.json<br>TC-023995 → TD-TC-023995.step1.auth-only.json, TD-TC-023995.step2.completion.json, TD-TC-023995.step3.totals.json<br>TC-023996 → TD-TC-023996.step1.auth-only.json, TD-TC-023996.step2.totals.json<br>TC-024008 → TD-TC-024008.step1.auth-only.json, TD-TC-024008.step2.completion.json, TD-TC-024008.step3.totals.json<br>TC-024009 → TD-TC-024009.step1.auth-only.json, TD-TC-024009.step2.totals.json<br>TC-024021 → TD-TC-024021.step1.auth-only.json, TD-TC-024021.step2.completion.json, TD-TC-024021.step3.totals.json<br>TC-024022 → TD-TC-024022.step1.auth-only.json, TD-TC-024022.step2.totals.json<br>TC-024034 → TD-TC-024034.step1.auth-only.json, TD-TC-024034.step2.completion.json, TD-TC-024034.step3.totals.json<br>TC-024035 → TD-TC-024035.step1.auth-only.json, TD-TC-024035.step2.totals.json<br>TC-024046 → TD-TC-024046.step1.auth-only.json, TD-TC-024046.step2.completion.json, TD-TC-024046.step3.totals.json<br>TC-024047 → TD-TC-024047.step1.auth-only.json, TD-TC-024047.step2.totals.json<br>TC-024057 → TD-TC-024057.step1.return.json, TD-TC-024057.step2.void-return.json, TD-TC-024057.step3.totals.json<br>TC-024058 → TD-TC-024058.step1.return.json, TD-TC-024058.step2.totals.json<br>TC-024066 → TD-TC-024066.step1.return.json, TD-TC-024066.step2.void-return.json, TD-TC-024066.step3.totals.json<br>TC-024067 → TD-TC-024067.step1.return.json, TD-TC-024067.step2.totals.json<br>TC-024075 → TD-TC-024075.step1.return.json, TD-TC-024075.step2.void-return.json, TD-TC-024075.step3.totals.json<br>TC-024076 → TD-TC-024076.step1.return.json, TD-TC-024076.step2.totals.json<br>TC-024084 → TD-TC-024084.step1.return.json, TD-TC-024084.step2.void-return.json, TD-TC-024084.step3.totals.json<br>TC-024085 → TD-TC-024085.step1.return.json, TD-TC-024085.step2.totals.json<br>TC-024093 → TD-TC-024093.step1.return.json, TD-TC-024093.step2.void-return.json, TD-TC-024093.step3.totals.json<br>TC-024094 → TD-TC-024094.step1.return.json, TD-TC-024094.step2.totals.json<br>TC-024101 → TD-TC-024101.step1.return.json, TD-TC-024101.step2.void-return.json, TD-TC-024101.step3.totals.json<br>TC-024102 → TD-TC-024102.step1.return.json, TD-TC-024102.step2.totals.json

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
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/cardlock_bp_paypoint_fleet/Cardlock_(BP_PayPoint)_Fleet_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023798** (BR28_TS1_TC29)<br>**Name:** *"BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-023798.step1.purchase.json`, `TD-TC-023798.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-023798.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5532789214127502`**<br>• **Card Discretionary Block Data** = **`28051015512449153212`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`237981`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-023798.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`9RMT0BAL`**<br>• **Software Version** = **`JD60LNBI`**<br>• **Firmware Version** = **`WHZVFKS4`**<br>• **Sequence Number** = **`237982`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`FL  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'FL  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `FL  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-023798.step2.totals.json line 20](<../../../../30_11_11_full_run/cardlock_bp_paypoint_fleet/test_data/TD-TC-023798.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**3 TCs** (Main)<br>TC-023805 → TD-TC-023805.json<br>TC-024167 → TD-TC-024167.json<br>TC-024176 → TD-TC-024176.json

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
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/cardlock_bp_paypoint_fleet/Cardlock_(BP_PayPoint)_Fleet_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023805** (BR28_TS1_TC35)<br>**Name:** *"BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-023805.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `001`<br>• **Account Number** = **`5560884653131530`**<br>• **Card Discretionary Block Data** = **`3109`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`238051`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-023805.json line 23](<../../../../30_11_11_full_run/cardlock_bp_paypoint_fleet/test_data/TD-TC-023805.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-024147 → TD-TC-024147.json<br>TC-024163 → TD-TC-024163.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Negative tests whose premise is not in ATL105 - the expected decline is not justified)<br>`C-02`

</td>
<td align="left" valign="top">

**Negative tests whose premise is not in ATL105 - the expected decline is not justified.**<br><br>**What the checker reports:** PDF p.290 (printed 12-73) does not mention Enhanced Fleet Request at all. The test case's own citation for p.290 (spec_basis, ATL105) reads "If no flags are present, this field should not be included." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-023804.<br><br>**Fix:** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "145 Enhanced Fleet Request Segment 999 C Contains data that applies to enhanced fleet offerings." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/cardlock_bp_paypoint_fleet/Cardlock_(BP_PayPoint)_Fleet_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024147** (BR28_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture Enhanced Fleet Request omitted where requires it → declined"*<br>**Goal:** Enhanced Fleet Request (segment 145) omitted where p.290 requires it<br>**File:** `TD-TC-024147.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5565919093212345`**<br>• **Card Discretionary Block Data** = **`32021016390020549512`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`241471`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** PDF p.290 (printed 12-73) does not mention Enhanced Fleet Request at all. The test case's own citation for p.290 (spec_basis, ATL105) reads "If no flags are present, this field should not be included." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. ⚠️<br>• **Actual** = `test_objective` = `Enhanced Fleet Request (segment 145) omitted where p.290 requires it`; expected Response Code `1`; `spec_basis[0]` = p.290: "If no flags are present, this field should not be included." ⚠️<br>• **Expected** = Remove the test or rewrite it around a rule ATL105 states.<br><br>**Corrected version.** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 344](<../../../../30_11_11_full_run/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L344>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**113 TCs** (Main)<br>TC-023790 → TD-TC-023790.step1.purchase.json, TD-TC-023790.step2.reversal.json<br>TC-023791 → TD-TC-023791.step1.purchase.json, TD-TC-023791.step2.timeout-reversal.json<br>TC-023792 → TD-TC-023792.step1.purchase.json, TD-TC-023792.step2.timeout-reversal.json, TD-TC-023792.step3.timeout-reversal.json<br>TC-023794 → TD-TC-023794.step1.purchase.json, TD-TC-023794.step2.timeout-reversal.json<br>TC-023795 → TD-TC-023795.step1.purchase.json, TD-TC-023795.step2.timeout-reversal.json<br>TC-023796 → TD-TC-023796.step1.purchase.json, TD-TC-023796.step2.timeout-reversal.json, TD-TC-023796.step3.timeout-reversal.json, TD-TC-023796.step4.timeout-reversal.json<br>TC-023797 → TD-TC-023797.step1.purchase.json, TD-TC-023797.step2.reversal.json, TD-TC-023797.step3.totals.json<br>TC-023805 → TD-TC-023805.json<br>TC-023807 → TD-TC-023807.json<br>TC-023829 → TD-TC-023829.step1.purchase.json, TD-TC-023829.step2.reversal.json<br>TC-023830 → TD-TC-023830.step1.purchase.json, TD-TC-023830.step2.timeout-reversal.json<br>TC-023831 → TD-TC-023831.step1.purchase.json, TD-TC-023831.step2.timeout-reversal.json, TD-TC-023831.step3.timeout-reversal.json<br>TC-023833 → TD-TC-023833.step1.purchase.json, TD-TC-023833.step2.timeout-reversal.json<br>TC-023834 → TD-TC-023834.step1.purchase.json, TD-TC-023834.step2.timeout-reversal.json<br>TC-023835 → TD-TC-023835.step1.purchase.json, TD-TC-023835.step2.timeout-reversal.json, TD-TC-023835.step3.timeout-reversal.json, TD-TC-023835.step4.timeout-reversal.json<br>TC-023836 → TD-TC-023836.step1.purchase.json, TD-TC-023836.step2.reversal.json, TD-TC-023836.step3.totals.json<br>TC-023862 → TD-TC-023862.step1.purchase.json, TD-TC-023862.step2.reversal.json<br>TC-023863 → TD-TC-023863.step1.purchase.json, TD-TC-023863.step2.timeout-reversal.json<br>TC-023864 → TD-TC-023864.step1.purchase.json, TD-TC-023864.step2.timeout-reversal.json, TD-TC-023864.step3.timeout-reversal.json<br>TC-023866 → TD-TC-023866.step1.purchase.json, TD-TC-023866.step2.timeout-reversal.json<br>TC-023867 → TD-TC-023867.step1.purchase.json, TD-TC-023867.step2.timeout-reversal.json<br>TC-023868 → TD-TC-023868.step1.purchase.json, TD-TC-023868.step2.timeout-reversal.json, TD-TC-023868.step3.timeout-reversal.json, TD-TC-023868.step4.timeout-reversal.json<br>TC-023869 → TD-TC-023869.step1.purchase.json, TD-TC-023869.step2.reversal.json, TD-TC-023869.step3.totals.json<br>TC-023895 → TD-TC-023895.step1.purchase.json, TD-TC-023895.step2.reversal.json<br>TC-023896 → TD-TC-023896.step1.purchase.json, TD-TC-023896.step2.timeout-reversal.json<br>TC-023897 → TD-TC-023897.step1.purchase.json, TD-TC-023897.step2.timeout-reversal.json, TD-TC-023897.step3.timeout-reversal.json<br>TC-023899 → TD-TC-023899.step1.purchase.json, TD-TC-023899.step2.timeout-reversal.json<br>TC-023900 → TD-TC-023900.step1.purchase.json, TD-TC-023900.step2.timeout-reversal.json<br>TC-023901 → TD-TC-023901.step1.purchase.json, TD-TC-023901.step2.timeout-reversal.json, TD-TC-023901.step3.timeout-reversal.json, TD-TC-023901.step4.timeout-reversal.json<br>TC-023902 → TD-TC-023902.step1.purchase.json, TD-TC-023902.step2.reversal.json, TD-TC-023902.step3.totals.json<br>TC-023926 → TD-TC-023926.step1.purchase.json, TD-TC-023926.step2.reversal.json<br>TC-023927 → TD-TC-023927.step1.purchase.json, TD-TC-023927.step2.timeout-reversal.json<br>TC-023928 → TD-TC-023928.step1.purchase.json, TD-TC-023928.step2.timeout-reversal.json, TD-TC-023928.step3.timeout-reversal.json<br>TC-023930 → TD-TC-023930.step1.purchase.json, TD-TC-023930.step2.timeout-reversal.json<br>TC-023931 → TD-TC-023931.step1.purchase.json, TD-TC-023931.step2.timeout-reversal.json<br>TC-023932 → TD-TC-023932.step1.purchase.json, TD-TC-023932.step2.timeout-reversal.json, TD-TC-023932.step3.timeout-reversal.json, TD-TC-023932.step4.timeout-reversal.json<br>TC-023933 → TD-TC-023933.step1.purchase.json, TD-TC-023933.step2.reversal.json, TD-TC-023933.step3.totals.json<br>TC-023961 → TD-TC-023961.step1.purchase.json, TD-TC-023961.step2.reversal.json<br>TC-023962 → TD-TC-023962.step1.purchase.json, TD-TC-023962.step2.timeout-reversal.json<br>TC-023963 → TD-TC-023963.step1.purchase.json, TD-TC-023963.step2.timeout-reversal.json, TD-TC-023963.step3.timeout-reversal.json<br>TC-023965 → TD-TC-023965.step1.purchase.json, TD-TC-023965.step2.timeout-reversal.json<br>TC-023966 → TD-TC-023966.step1.purchase.json, TD-TC-023966.step2.timeout-reversal.json<br>TC-023967 → TD-TC-023967.step1.purchase.json, TD-TC-023967.step2.timeout-reversal.json, TD-TC-023967.step3.timeout-reversal.json, TD-TC-023967.step4.timeout-reversal.json<br>TC-023968 → TD-TC-023968.step1.purchase.json, TD-TC-023968.step2.reversal.json, TD-TC-023968.step3.totals.json<br>TC-023978 → TD-TC-023978.step1.auth-only.json, TD-TC-023978.step2.completion.json, TD-TC-023978.step3.reversal.json<br>TC-023979 → TD-TC-023979.step1.auth-only.json, TD-TC-023979.step2.completion.json, TD-TC-023979.step3.timeout-reversal.json<br>TC-023991 → TD-TC-023991.step1.auth-only.json, TD-TC-023991.step2.completion.json, TD-TC-023991.step3.reversal.json<br>TC-023992 → TD-TC-023992.step1.auth-only.json, TD-TC-023992.step2.completion.json, TD-TC-023992.step3.timeout-reversal.json<br>TC-024004 → TD-TC-024004.step1.auth-only.json, TD-TC-024004.step2.completion.json, TD-TC-024004.step3.reversal.json<br>TC-024005 → TD-TC-024005.step1.auth-only.json, TD-TC-024005.step2.completion.json, TD-TC-024005.step3.timeout-reversal.json<br>TC-024017 → TD-TC-024017.step1.auth-only.json, TD-TC-024017.step2.completion.json, TD-TC-024017.step3.reversal.json<br>TC-024018 → TD-TC-024018.step1.auth-only.json, TD-TC-024018.step2.completion.json, TD-TC-024018.step3.timeout-reversal.json<br>TC-024030 → TD-TC-024030.step1.auth-only.json, TD-TC-024030.step2.completion.json, TD-TC-024030.step3.reversal.json<br>TC-024031 → TD-TC-024031.step1.auth-only.json, TD-TC-024031.step2.completion.json, TD-TC-024031.step3.timeout-reversal.json<br>TC-024042 → TD-TC-024042.step1.auth-only.json, TD-TC-024042.step2.completion.json, TD-TC-024042.step3.reversal.json<br>TC-024043 → TD-TC-024043.step1.auth-only.json, TD-TC-024043.step2.completion.json, TD-TC-024043.step3.timeout-reversal.json<br>TC-024051 → TD-TC-024051.step1.return.json, TD-TC-024051.step2.void-return.json<br>TC-024052 → TD-TC-024052.json<br>TC-024053 → TD-TC-024053.step1.return.json, TD-TC-024053.step2.void-return.json<br>TC-024054 → TD-TC-024054.step1.return.json, TD-TC-024054.step2.void-return.json<br>TC-024055 → TD-TC-024055.step1.return.json, TD-TC-024055.step2.void-return.json<br>TC-024056 → TD-TC-024056.step1.return.json, TD-TC-024056.step2.void-return.json, TD-TC-024056.step3.void-return.json<br>TC-024057 → TD-TC-024057.step1.return.json, TD-TC-024057.step2.void-return.json, TD-TC-024057.step3.totals.json<br>TC-024058 → TD-TC-024058.step1.return.json, TD-TC-024058.step2.totals.json<br>TC-024061 → TD-TC-024061.json<br>TC-024062 → TD-TC-024062.step1.return.json, TD-TC-024062.step2.void-return.json<br>TC-024063 → TD-TC-024063.step1.return.json, TD-TC-024063.step2.void-return.json<br>TC-024064 → TD-TC-024064.step1.return.json, TD-TC-024064.step2.void-return.json<br>TC-024065 → TD-TC-024065.step1.return.json, TD-TC-024065.step2.void-return.json, TD-TC-024065.step3.void-return.json<br>TC-024066 → TD-TC-024066.step1.return.json, TD-TC-024066.step2.void-return.json, TD-TC-024066.step3.totals.json<br>TC-024067 → TD-TC-024067.step1.return.json, TD-TC-024067.step2.totals.json<br>TC-024070 → TD-TC-024070.json<br>TC-024071 → TD-TC-024071.step1.return.json, TD-TC-024071.step2.void-return.json<br>TC-024072 → TD-TC-024072.step1.return.json, TD-TC-024072.step2.void-return.json<br>TC-024073 → TD-TC-024073.step1.return.json, TD-TC-024073.step2.void-return.json<br>TC-024074 → TD-TC-024074.step1.return.json, TD-TC-024074.step2.void-return.json, TD-TC-024074.step3.void-return.json<br>TC-024075 → TD-TC-024075.step1.return.json, TD-TC-024075.step2.void-return.json, TD-TC-024075.step3.totals.json<br>TC-024076 → TD-TC-024076.step1.return.json, TD-TC-024076.step2.totals.json<br>TC-024079 → TD-TC-024079.json<br>TC-024080 → TD-TC-024080.step1.return.json, TD-TC-024080.step2.void-return.json<br>TC-024081 → TD-TC-024081.step1.return.json, TD-TC-024081.step2.void-return.json<br>TC-024082 → TD-TC-024082.step1.return.json, TD-TC-024082.step2.void-return.json<br>TC-024083 → TD-TC-024083.step1.return.json, TD-TC-024083.step2.void-return.json, TD-TC-024083.step3.void-return.json<br>TC-024084 → TD-TC-024084.step1.return.json, TD-TC-024084.step2.void-return.json, TD-TC-024084.step3.totals.json<br>TC-024085 → TD-TC-024085.step1.return.json, TD-TC-024085.step2.totals.json<br>TC-024088 → TD-TC-024088.json<br>TC-024089 → TD-TC-024089.step1.return.json, TD-TC-024089.step2.void-return.json<br>TC-024090 → TD-TC-024090.step1.return.json, TD-TC-024090.step2.void-return.json<br>TC-024091 → TD-TC-024091.step1.return.json, TD-TC-024091.step2.void-return.json<br>TC-024092 → TD-TC-024092.step1.return.json, TD-TC-024092.step2.void-return.json, TD-TC-024092.step3.void-return.json<br>TC-024093 → TD-TC-024093.step1.return.json, TD-TC-024093.step2.void-return.json, TD-TC-024093.step3.totals.json<br>TC-024094 → TD-TC-024094.step1.return.json, TD-TC-024094.step2.totals.json<br>TC-024096 → TD-TC-024096.json<br>TC-024097 → TD-TC-024097.step1.return.json, TD-TC-024097.step2.void-return.json<br>TC-024098 → TD-TC-024098.step1.return.json, TD-TC-024098.step2.void-return.json<br>TC-024099 → TD-TC-024099.step1.return.json, TD-TC-024099.step2.void-return.json<br>TC-024100 → TD-TC-024100.step1.return.json, TD-TC-024100.step2.void-return.json, TD-TC-024100.step3.void-return.json<br>TC-024101 → TD-TC-024101.step1.return.json, TD-TC-024101.step2.void-return.json, TD-TC-024101.step3.totals.json<br>TC-024102 → TD-TC-024102.step1.return.json, TD-TC-024102.step2.totals.json<br>TC-024112 → TD-TC-024112.step1.purchase.json, TD-TC-024112.step2.reversal.json, TD-TC-024112.step3.reversal.json<br>TC-024115 → TD-TC-024115.step1.purchase.json, TD-TC-024115.step2.reversal.json, TD-TC-024115.step3.reversal.json<br>TC-024118 → TD-TC-024118.step1.purchase.json, TD-TC-024118.step2.reversal.json, TD-TC-024118.step3.reversal.json<br>TC-024121 → TD-TC-024121.step1.purchase.json, TD-TC-024121.step2.reversal.json, TD-TC-024121.step3.reversal.json<br>TC-024124 → TD-TC-024124.step1.purchase.json, TD-TC-024124.step2.reversal.json, TD-TC-024124.step3.reversal.json<br>TC-024141 → TD-TC-024141.json<br>TC-024142 → TD-TC-024142.json<br>TC-024143 → TD-TC-024143.json<br>TC-024144 → TD-TC-024144.json<br>TC-024145 → TD-TC-024145.json<br>TC-024167 → TD-TC-024167.json<br>TC-024168 → TD-TC-024168.json<br>TC-024176 → TD-TC-024176.json<br>TC-024177 → TD-TC-024177.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-023768.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/cardlock_bp_paypoint_fleet/Cardlock_(BP_PayPoint)_Fleet_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023790** (BR28_TS1_TC21)<br>**Name:** *"BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-023790.step1.purchase.json`, `TD-TC-023790.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-023790.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5562491563023423`**<br>• **Card Discretionary Block Data** = **`27041013125246493312`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`237901`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-023790.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5562491563023423`**<br>• **Card Discretionary Block Data** = **`2704`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`237901`**<br>• **Approval Number** = **`AOXGUT`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 20](<../../../../30_11_11_full_run/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L20>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**35 TCs** (Main)<br>TC-023769 → TD-TC-023769.json<br>TC-023776 → TD-TC-023776.json<br>TC-023785 → TD-TC-023785.json<br>TC-023808 → TD-TC-023808.json<br>TC-023815 → TD-TC-023815.json<br>TC-023824 → TD-TC-023824.json<br>TC-023841 → TD-TC-023841.json<br>TC-023848 → TD-TC-023848.json<br>TC-023857 → TD-TC-023857.json<br>TC-023874 → TD-TC-023874.json<br>TC-023881 → TD-TC-023881.json<br>TC-023890 → TD-TC-023890.json<br>TC-023907 → TD-TC-023907.json<br>TC-023914 → TD-TC-023914.json<br>TC-023923 → TD-TC-023923.json<br>TC-023940 → TD-TC-023940.json<br>TC-023947 → TD-TC-023947.json<br>TC-023956 → TD-TC-023956.json<br>TC-024147 → TD-TC-024147.json<br>TC-024148 → TD-TC-024148.json<br>TC-024149 → TD-TC-024149.json<br>TC-024150 → TD-TC-024150.json<br>TC-024151 → TD-TC-024151.json<br>TC-024152 → TD-TC-024152.json<br>TC-024153 → TD-TC-024153.json<br>TC-024154 → TD-TC-024154.json<br>TC-024155 → TD-TC-024155.json<br>TC-024156 → TD-TC-024156.json<br>TC-024157 → TD-TC-024157.json<br>TC-024158 → TD-TC-024158.json<br>TC-024159 → TD-TC-024159.json<br>TC-024160 → TD-TC-024160.json<br>TC-024161 → TD-TC-024161.json<br>TC-024162 → TD-TC-024162.json<br>TC-024163 → TD-TC-024163.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)<br>`Q-03`

</td>
<td align="left" valign="top">

**ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 13](<../../../../30_11_11_full_run_output/cardlock_bp_paypoint_fleet/Cardlock_(BP_PayPoint)_Fleet_Defect_Sheet_Easy_Read.md#p13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023769** (BR28_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-023769.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5562957182719161`**<br>• **Card Discretionary Block Data** = **`31051010840117175512`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`237691`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-023788`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 082.**<br><br>Worklist main A5 (30-11): Opened TC-023788/023827/023860 and sidecars: each is a single request whose Table 082 value is a declared client stand-in; a single original cannot show uniqueness per terminal or retention across a series.<br><br>**Action:** unique per original and repeated on subsequent IA transactions<br><br>**Recorded review:** `cf1fdb1c`; **NEEDS_SME**; confidence `medium`; rules read: VARINFO-RULE-196<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/cardlock_bp_paypoint_fleet/Cardlock_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023788** (BR28_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-023788.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 082`<br><br>**Step 2: What the test data sends / setup.** `1788 / 6340 / 4294 (declared awaiting_client_value)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A5 (30-11): Opened TC-023788/023827/023860 and sidecars: each is a single request whose Table 082 value is a declared client stand-in; a single original cannot show uniqueness per terminal or retention across a series. ⚠️<br><br>**Step 4: Action.** unique per original and repeated on subsequent IA transactions

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-023907`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 / Segment 112 → Table 034.**<br><br>Worklist main A8 (30-11): Opened TC-023907/023908/023909: Table 049 carries only sub-table 02 (C), no I-049/18. The rule is about returned response data; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Table 034 in the response per the rule<br><br>**Recorded review:** `8de99a65`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/cardlock_bp_paypoint_fleet/Cardlock_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023907** (BR28_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-023907.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 / Segment 112 → Table 034`<br><br>**Step 2: What the test data sends / setup.** `T049 D=021C (sub-table 02 only) in TC-023907/023908/023909; no I-049/18` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): Opened TC-023907/023908/023909: Table 049 carries only sub-table 02 (C), no I-049/18. The rule is about returned response data; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 034 in the response per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-023907`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 / Segment 112 → Table 038.**<br><br>Worklist main A9 (30-11): Opened TC-023907/023908/023909: Table 049 carries only sub-table 02 (C), no I-049/22. The rule is about returned response data; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Table 038 in the response per the rule<br><br>**Recorded review:** `c33e1c9b`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/cardlock_bp_paypoint_fleet/Cardlock_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023907** (BR28_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-023907.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 / Segment 112 → Table 038`<br><br>**Step 2: What the test data sends / setup.** `T049 D=021C (sub-table 02 only) in TC-023907/023908/023909; no I-049/22` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): Opened TC-023907/023908/023909: Table 049 carries only sub-table 02 (C), no I-049/22. The rule is about returned response data; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 038 in the response per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-023907`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 / Segment 112 → Table 039.**<br><br>Worklist main A10 (30-11): Opened TC-023907/023908/023909: Table 049 carries only sub-table 02 (C), no I-049/26. The rule is about returned response data; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Table 039 in the response per the rule<br><br>**Recorded review:** `40a924af`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/cardlock_bp_paypoint_fleet/Cardlock_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023907** (BR28_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-023907.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 / Segment 112 → Table 039`<br><br>**Step 2: What the test data sends / setup.** `T049 D=021C (sub-table 02 only) in TC-023907/023908/023909; no I-049/26` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): Opened TC-023907/023908/023909: Table 049 carries only sub-table 02 (C), no I-049/26. The rule is about returned response data; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 039 in the response per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-023907`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 / Segment 112 → Table 044.**<br><br>Worklist main A11 (30-11): Opened TC-023907/023908/023909: Table 049 carries only sub-table 02 (C), no I-049/25. The rule is about returned response data; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Table 044 in the response per the rule<br><br>**Recorded review:** `faa88e0c`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/cardlock_bp_paypoint_fleet/Cardlock_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023907** (BR28_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-023907.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 / Segment 112 → Table 044`<br><br>**Step 2: What the test data sends / setup.** `T049 D=021C (sub-table 02 only) in TC-023907/023908/023909; no I-049/25` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): Opened TC-023907/023908/023909: Table 049 carries only sub-table 02 (C), no I-049/25. The rule is about returned response data; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 044 in the response per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-023907`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 / Segment 112 → Table 045.**<br><br>Worklist main A12 (30-11): Opened TC-023907/023908/023909: Table 049 carries only sub-table 02 (C), no I-049/27. The rule is about returned response data; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Table 045 in the response per the rule<br><br>**Recorded review:** `20139686`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/cardlock_bp_paypoint_fleet/Cardlock_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023907** (BR28_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-023907.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 / Segment 112 → Table 045`<br><br>**Step 2: What the test data sends / setup.** `T049 D=021C (sub-table 02 only) in TC-023907/023908/023909; no I-049/27` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): Opened TC-023907/023908/023909: Table 049 carries only sub-table 02 (C), no I-049/27. The rule is about returned response data; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 045 in the response per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-023907`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 / Segment 112 → Table 046.**<br><br>Worklist main A13 (30-11): Opened TC-023907/023908/023909: Table 049 carries only sub-table 02 (C), no I-049/28. The rule is about returned response data; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Table 046 in the response per the rule<br><br>**Recorded review:** `461a25c9`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/cardlock_bp_paypoint_fleet/Cardlock_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023907** (BR28_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-023907.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 / Segment 112 → Table 046`<br><br>**Step 2: What the test data sends / setup.** `T049 D=021C (sub-table 02 only) in TC-023907/023908/023909; no I-049/28` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): Opened TC-023907/023908/023909: Table 049 carries only sub-table 02 (C), no I-049/28. The rule is about returned response data; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 046 in the response per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-023907`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 / Segment 112 → Table 047.**<br><br>Worklist main A14 (30-11): Opened TC-023907/023908/023909: Table 049 carries only sub-table 02 (C), no I-049/30. The rule is about returned response data; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Table 047 in the response per the rule<br><br>**Recorded review:** `056989c5`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/cardlock_bp_paypoint_fleet/Cardlock_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023907** (BR28_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-023907.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 / Segment 112 → Table 047`<br><br>**Step 2: What the test data sends / setup.** `T049 D=021C (sub-table 02 only) in TC-023907/023908/023909; no I-049/30` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A14 (30-11): Opened TC-023907/023908/023909: Table 049 carries only sub-table 02 (C), no I-049/30. The rule is about returned response data; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 047 in the response per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-023781`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): Opened both steps: Card Type 001 (BUYPASS fleet) is a valid Appendix E 2b financial code, so 020 Credit is not required by the rule; whether this Cardlock (BP PayPoint) card is 001 or 083 (Cardlock Fuel System) is not decided by ATL105.<br><br>**Action:** validator: Card Type 020 (Credit)<br><br>**Recorded review:** `a652a77b`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-A-RULE-040<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/cardlock_bp_paypoint_fleet/Cardlock_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023781** (BR28_TS1_TC13)<br>**Name:** *"BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-023781.step1.purchase.json`, `TD-TC-023781.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0001 / 8001 (Card Type 001)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): Opened both steps: Card Type 001 (BUYPASS fleet) is a valid Appendix E 2b financial code, so 020 Credit is not required by the rule; whether this Cardlock (BP PayPoint) card is 001 or 083 (Cardlock Fuel System) is not decided by ATL105. ⚠️<br><br>**Step 4: Action.** validator: Card Type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-023804`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): Opened TC-023804 and TD-TC-023804.json: the validator cites the credit-card list (PDF p.81), but this is a fleet card and Section 10.6 defers fleet requirements to other BUYPASS documents, so ATL105 neither supports nor rejects the premise.<br><br>**Action:** premise grounded in ATL105<br><br>**Recorded review:** `aaf9a5ac`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/cardlock_bp_paypoint_fleet/Cardlock_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023804** (BR28_TS1_TC34)<br>**Name:** *"BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Cardlock (BP PayPoint) Fleet card (transaction not supported) → declined<br>**File:** `TD-TC-023804.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (Prompt Code C001) on a Cardlock fleet card → declined` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): Opened TC-023804 and TD-TC-023804.json: the validator cites the credit-card list (PDF p.81), but this is a fleet card and Section 10.6 defers fleet requirements to other BUYPASS documents, so ATL105 neither supports nor rejects the premise. ⚠️<br><br>**Step 4: Action.** premise grounded in ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-023768`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): Opened both steps: Card Type 001 (BUYPASS fleet) is in Appendix E 2b, so the rule does not require 020 Credit; which card type this Cardlock (BP PayPoint) card uses (001 vs 083) is a BUYPASS setup question.<br><br>**Action:** validator: Card Type 020 (Credit)<br><br>**Recorded review:** `4a6c8f9f`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-A-RULE-040<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/cardlock_bp_paypoint_fleet/Cardlock_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023768** (BR28_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-023768.step1.purchase.json`, `TD-TC-023768.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0001 / 8001 (Card Type 001)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): Opened both steps: Card Type 001 (BUYPASS fleet) is in Appendix E 2b, so the rule does not require 020 Credit; which card type this Cardlock (BP PayPoint) card uses (001 vs 083) is a BUYPASS setup question. ⚠️<br><br>**Step 4: Action.** validator: Card Type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-023768`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): Opened the test case and both legs: the response code is INFER with no single value and no host setup stated; choosing one needs a BUYPASS oracle (precedent C-04).<br><br>**Action:** one stated Response Code<br><br>**Recorded review:** `0b6ef519`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/cardlock_bp_paypoint_fleet/Cardlock_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023768** (BR28_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-023768.step1.purchase.json`, `TD-TC-023768.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response → response_code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2 (INFER, no value)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): Opened the test case and both legs: the response code is INFER with no single value and no host setup stated; choosing one needs a BUYPASS oracle (precedent C-04). ⚠️<br><br>**Step 4: Action.** one stated Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-023907`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): Opened TD-TC-023907.json: entry mode 10 (stored credential) with a 4-digit expiry; no compendium rule states the COF expiry layout (precedent S-xx).<br><br>**Action:** expiry format for stored credentials<br><br>**Recorded review:** `c1acb355`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/cardlock_bp_paypoint_fleet/Cardlock_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023907** (BR28_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-023907.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0529 with Table 005 = 101 (entry mode 10)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): Opened TD-TC-023907.json: entry mode 10 (stored credential) with a 4-digit expiry; no compendium rule states the COF expiry layout (precedent S-xx). ⚠️<br><br>**Step 4: Action.** expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-023982`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C9 (30-11): Opened the three legs: the totals send only an FL bucket. The rule says the grand total excludes AO but does not settle whether an AO bucket remains after the authorization is completed.<br><br>**Action:** AO bucket after the completed Authorization Only (to confirm)<br><br>**Recorded review:** `a696d88d`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-053<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/cardlock_bp_paypoint_fleet/Cardlock_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023982** (BR28_TS7_TC11)<br>**Name:** *"BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-023982.step1.auth-only.json`, `TD-TC-023982.step2.completion.json`, `TD-TC-023982.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 3 Segment 105 → CardLabel`<br><br>**Step 2: What the test data sends / setup.** `FL only` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): Opened the three legs: the totals send only an FL bucket. The rule says the grand total excludes AO but does not settle whether an AO bucket remains after the authorization is completed. ⚠️<br><br>**Step 4: Action.** AO bucket after the completed Authorization Only (to confirm)

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-024058`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C10 (30-11): Opened both legs and the sidecar: a 1500 Merchandise Return reduces the amount, but no signed representation of the totals amount is defined; the sidecar itself says the representation is not stated.<br><br>**Action:** negative net amount (representation not stated)<br><br>**Recorded review:** `709afb48`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/cardlock_bp_paypoint_fleet/Cardlock_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024058** (BR28_TS13_TC8)<br>**Name:** *"BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-024058.step1.return.json`, `TD-TC-024058.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Segment 105 → CardTypeTotalAmount / GrandTotal`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000 after a 1500 Merchandise Return` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): Opened both legs and the sidecar: a 1500 Merchandise Return reduces the amount, but no signed representation of the totals amount is defined; the sidecar itself says the representation is not stated. ⚠️<br><br>**Step 4: Action.** negative net amount (representation not stated)

</td>
</tr>
<tr>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

**25 TCs** (Main)<br>TC-023784 → TD-TC-023784.step1.purchase.json, TD-TC-023784.step2.timeout-reversal.json<br>TC-023821 → TD-TC-023821.step1.purchase.json, TD-TC-023821.step2.reversal.json<br>TC-023823 → TD-TC-023823.step1.purchase.json, TD-TC-023823.step2.timeout-reversal.json<br>TC-023854 → TD-TC-023854.step1.purchase.json, TD-TC-023854.step2.reversal.json<br>TC-023856 → TD-TC-023856.step1.purchase.json, TD-TC-023856.step2.timeout-reversal.json<br>TC-023887 → TD-TC-023887.step1.purchase.json, TD-TC-023887.step2.reversal.json<br>TC-023889 → TD-TC-023889.step1.purchase.json, TD-TC-023889.step2.timeout-reversal.json<br>TC-023920 → TD-TC-023920.step1.purchase.json, TD-TC-023920.step2.reversal.json<br>TC-023922 → TD-TC-023922.step1.purchase.json, TD-TC-023922.step2.timeout-reversal.json<br>TC-023953 → TD-TC-023953.step1.purchase.json, TD-TC-023953.step2.reversal.json<br>TC-023955 → TD-TC-023955.step1.purchase.json, TD-TC-023955.step2.timeout-reversal.json<br>TC-023976 → TD-TC-023976.step1.auth-only.json, TD-TC-023976.step2.completion.json<br>TC-023989 → TD-TC-023989.step1.auth-only.json, TD-TC-023989.step2.completion.json<br>TC-024002 → TD-TC-024002.step1.auth-only.json, TD-TC-024002.step2.completion.json<br>TC-024015 → TD-TC-024015.step1.auth-only.json, TD-TC-024015.step2.completion.json<br>TC-024028 → TD-TC-024028.step1.auth-only.json, TD-TC-024028.step2.completion.json<br>TC-024040 → TD-TC-024040.step1.auth-only.json, TD-TC-024040.step2.completion.json<br>TC-024054 → TD-TC-024054.step1.return.json, TD-TC-024054.step2.void-return.json<br>TC-024063 → TD-TC-024063.step1.return.json, TD-TC-024063.step2.void-return.json<br>TC-024072 → TD-TC-024072.step1.return.json, TD-TC-024072.step2.void-return.json<br>TC-024081 → TD-TC-024081.step1.return.json, TD-TC-024081.step2.void-return.json<br>TC-024090 → TD-TC-024090.step1.return.json, TD-TC-024090.step2.void-return.json<br>TC-024098 → TD-TC-024098.step1.return.json, TD-TC-024098.step2.void-return.json<br>TC-024157 → TD-TC-024157.json<br>TC-024158 → TD-TC-024158.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/cardlock_bp_paypoint_fleet/Cardlock_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023784** (BR28_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-023784.step1.purchase.json`, `TD-TC-023784.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-023784.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

30

</td>
<td align="left" valign="top">

**Main**<br>`TC-023782`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): Opened both steps: the reversal deliberately uses a different generated Terminal Identifier as the single broken rule; the part D decision (ba_dev_filter C-07) classes this generated terminal as an environment value, not a test data defect.<br><br>**Conclusion:** second real terminal<br><br>**Recorded review:** `1e504bba`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/cardlock_bp_paypoint_fleet/Cardlock_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023782** (BR28_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-023782.step1.purchase.json`, `TD-TC-023782.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): Opened both steps: the reversal deliberately uses a different generated Terminal Identifier as the single broken rule; the part D decision (ba_dev_filter C-07) classes this generated terminal as an environment value, not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** second real terminal

</td>
</tr>
</tbody>
</table>
