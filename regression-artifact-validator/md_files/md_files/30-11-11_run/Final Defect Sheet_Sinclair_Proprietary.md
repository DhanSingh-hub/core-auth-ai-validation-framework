# Run Set 30-11-2026: Defect Sheet (Sinclair Proprietary, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/sinclair_proprietary/test_cases/test_cases.jsonl>) (373 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/sinclair_proprietary/test_data>) (663 files)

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

**Main:** `atl105-full-generated-24a3ff0857`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `sinclair_proprietary:main:20261201-155325-858f44` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** BLOCKED 1 · FAIL 372

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [Sinclair_Proprietary_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/sinclair_proprietary/Sinclair_Proprietary_Defect_Demo_Sheet.md>) · easy-read: [Sinclair_Proprietary_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/sinclair_proprietary/Sinclair_Proprietary_Defect_Sheet_Easy_Read.md>)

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

11-12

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

13-25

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

26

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

§ Main: all 12 finalized easy-read defect cards

</td>
<td align="left" valign="top">

1-12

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

13-25

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (1 results)

</td>
<td align="left" valign="top">

26

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

6 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 7 CONFIRMED / NEW_DEFECT results; 3 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `sinclair_proprietary@20261201-155325-858f44`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**80 TCs** (Main)<br>TC-045632 → TD-TC-045632.step1.purchase.json, TD-TC-045632.step2.reversal.json<br>TC-045633 → TD-TC-045633.step1.purchase.json, TD-TC-045633.step2.reversal.json<br>TC-045634 → TD-TC-045634.step1.purchase.json, TD-TC-045634.step2.timeout-reversal.json<br>TC-045635 → TD-TC-045635.step1.purchase.json, TD-TC-045635.step2.timeout-reversal.json<br>TC-045640 → TD-TC-045640.step1.purchase.json, TD-TC-045640.step2.reversal.json<br>TC-045641 → TD-TC-045641.step1.purchase.json, TD-TC-045641.step2.timeout-reversal.json<br>TC-045642 → TD-TC-045642.step1.purchase.json, TD-TC-045642.step2.timeout-reversal.json, TD-TC-045642.step3.timeout-reversal.json<br>TC-045643 → TD-TC-045643.step1.purchase.json, TD-TC-045643.step2.timeout-reversal.json<br>TC-045644 → TD-TC-045644.step1.purchase.json, TD-TC-045644.step2.timeout-reversal.json<br>TC-045645 → TD-TC-045645.step1.purchase.json, TD-TC-045645.step2.timeout-reversal.json<br>TC-045646 → TD-TC-045646.step1.purchase.json, TD-TC-045646.step2.timeout-reversal.json, TD-TC-045646.step3.timeout-reversal.json, TD-TC-045646.step4.timeout-reversal.json<br>TC-045647 → TD-TC-045647.step1.purchase.json, TD-TC-045647.step2.reversal.json, TD-TC-045647.step3.totals.json<br>TC-045662 → TD-TC-045662.step1.purchase.json, TD-TC-045662.step2.reversal.json<br>TC-045663 → TD-TC-045663.step1.purchase.json, TD-TC-045663.step2.reversal.json<br>TC-045664 → TD-TC-045664.step1.purchase.json, TD-TC-045664.step2.timeout-reversal.json<br>TC-045665 → TD-TC-045665.step1.purchase.json, TD-TC-045665.step2.timeout-reversal.json<br>TC-045670 → TD-TC-045670.step1.purchase.json, TD-TC-045670.step2.reversal.json<br>TC-045671 → TD-TC-045671.step1.purchase.json, TD-TC-045671.step2.timeout-reversal.json<br>TC-045672 → TD-TC-045672.step1.purchase.json, TD-TC-045672.step2.timeout-reversal.json, TD-TC-045672.step3.timeout-reversal.json<br>TC-045673 → TD-TC-045673.step1.purchase.json, TD-TC-045673.step2.timeout-reversal.json<br>TC-045674 → TD-TC-045674.step1.purchase.json, TD-TC-045674.step2.timeout-reversal.json<br>TC-045675 → TD-TC-045675.step1.purchase.json, TD-TC-045675.step2.timeout-reversal.json<br>TC-045676 → TD-TC-045676.step1.purchase.json, TD-TC-045676.step2.timeout-reversal.json, TD-TC-045676.step3.timeout-reversal.json, TD-TC-045676.step4.timeout-reversal.json<br>TC-045677 → TD-TC-045677.step1.purchase.json, TD-TC-045677.step2.reversal.json, TD-TC-045677.step3.totals.json<br>TC-045692 → TD-TC-045692.step1.purchase.json, TD-TC-045692.step2.reversal.json<br>TC-045693 → TD-TC-045693.step1.purchase.json, TD-TC-045693.step2.reversal.json<br>TC-045694 → TD-TC-045694.step1.purchase.json, TD-TC-045694.step2.timeout-reversal.json<br>TC-045695 → TD-TC-045695.step1.purchase.json, TD-TC-045695.step2.timeout-reversal.json<br>TC-045698 → TD-TC-045698.step1.purchase.json, TD-TC-045698.step2.reversal.json<br>TC-045699 → TD-TC-045699.step1.purchase.json, TD-TC-045699.step2.timeout-reversal.json<br>TC-045700 → TD-TC-045700.step1.purchase.json, TD-TC-045700.step2.timeout-reversal.json, TD-TC-045700.step3.timeout-reversal.json<br>TC-045701 → TD-TC-045701.step1.purchase.json, TD-TC-045701.step2.timeout-reversal.json<br>TC-045702 → TD-TC-045702.step1.purchase.json, TD-TC-045702.step2.timeout-reversal.json<br>TC-045703 → TD-TC-045703.step1.purchase.json, TD-TC-045703.step2.timeout-reversal.json<br>TC-045704 → TD-TC-045704.step1.purchase.json, TD-TC-045704.step2.timeout-reversal.json, TD-TC-045704.step3.timeout-reversal.json, TD-TC-045704.step4.timeout-reversal.json<br>TC-045705 → TD-TC-045705.step1.purchase.json, TD-TC-045705.step2.reversal.json, TD-TC-045705.step3.totals.json<br>TC-045742 → TD-TC-045742.step1.moto-purchase.json, TD-TC-045742.step2.moto-reversal.json<br>TC-045744 → TD-TC-045744.step1.moto-purchase.json, TD-TC-045744.step2.moto-reversal.json<br>TC-045745 → TD-TC-045745.step1.moto-purchase.json, TD-TC-045745.step2.moto-reversal.json<br>TC-045746 → TD-TC-045746.step1.moto-purchase.json, TD-TC-045746.step2.timeout-reversal.json<br>TC-045747 → TD-TC-045747.step1.moto-purchase.json, TD-TC-045747.step2.timeout-reversal.json<br>TC-045749 → TD-TC-045749.step1.moto-purchase.json, TD-TC-045749.step2.moto-reversal.json<br>TC-045750 → TD-TC-045750.step1.moto-purchase.json, TD-TC-045750.step2.timeout-reversal.json<br>TC-045751 → TD-TC-045751.step1.moto-purchase.json, TD-TC-045751.step2.moto-reversal.json, TD-TC-045751.step3.moto-reversal.json<br>TC-045752 → TD-TC-045752.step1.moto-purchase.json, TD-TC-045752.step2.timeout-reversal.json, TD-TC-045752.step3.timeout-reversal.json<br>TC-045753 → TD-TC-045753.step1.moto-purchase.json, TD-TC-045753.step2.timeout-reversal.json<br>TC-045754 → TD-TC-045754.step1.moto-purchase.json, TD-TC-045754.step2.moto-reversal.json, TD-TC-045754.step3.totals.json<br>TC-045759 → TD-TC-045759.step1.moto-purchase.json, TD-TC-045759.step2.moto-reversal.json<br>TC-045760 → TD-TC-045760.step1.moto-purchase.json, TD-TC-045760.step2.moto-reversal.json<br>TC-045761 → TD-TC-045761.step1.moto-purchase.json, TD-TC-045761.step2.timeout-reversal.json<br>TC-045762 → TD-TC-045762.step1.moto-purchase.json, TD-TC-045762.step2.timeout-reversal.json<br>TC-045764 → TD-TC-045764.step1.moto-purchase.json, TD-TC-045764.step2.moto-reversal.json<br>TC-045765 → TD-TC-045765.step1.moto-purchase.json, TD-TC-045765.step2.timeout-reversal.json<br>TC-045766 → TD-TC-045766.step1.moto-purchase.json, TD-TC-045766.step2.moto-reversal.json, TD-TC-045766.step3.moto-reversal.json<br>TC-045767 → TD-TC-045767.step1.moto-purchase.json, TD-TC-045767.step2.timeout-reversal.json, TD-TC-045767.step3.timeout-reversal.json<br>TC-045768 → TD-TC-045768.step1.moto-purchase.json, TD-TC-045768.step2.timeout-reversal.json<br>TC-045769 → TD-TC-045769.step1.moto-purchase.json, TD-TC-045769.step2.moto-reversal.json, TD-TC-045769.step3.totals.json<br>TC-045803 → TD-TC-045803.step1.auth-only.json, TD-TC-045803.step2.completion.json, TD-TC-045803.step3.reversal.json<br>TC-045804 → TD-TC-045804.step1.auth-only.json, TD-TC-045804.step2.completion.json, TD-TC-045804.step3.timeout-reversal.json<br>TC-045816 → TD-TC-045816.step1.auth-only.json, TD-TC-045816.step2.completion.json, TD-TC-045816.step3.reversal.json<br>TC-045817 → TD-TC-045817.step1.auth-only.json, TD-TC-045817.step2.completion.json, TD-TC-045817.step3.timeout-reversal.json<br>TC-045829 → TD-TC-045829.step1.auth-only.json, TD-TC-045829.step2.completion.json, TD-TC-045829.step3.reversal.json<br>TC-045830 → TD-TC-045830.step1.auth-only.json, TD-TC-045830.step2.completion.json, TD-TC-045830.step3.timeout-reversal.json<br>TC-045891 → TD-TC-045891.step1.return.json, TD-TC-045891.step2.void-return.json<br>TC-045892 → TD-TC-045892.step1.return.json, TD-TC-045892.step2.void-return.json<br>TC-045893 → TD-TC-045893.step1.return.json, TD-TC-045893.step2.void-return.json<br>TC-045894 → TD-TC-045894.step1.return.json, TD-TC-045894.step2.void-return.json, TD-TC-045894.step3.void-return.json<br>TC-045895 → TD-TC-045895.step1.return.json, TD-TC-045895.step2.void-return.json, TD-TC-045895.step3.totals.json<br>TC-045900 → TD-TC-045900.step1.return.json, TD-TC-045900.step2.void-return.json<br>TC-045901 → TD-TC-045901.step1.return.json, TD-TC-045901.step2.void-return.json<br>TC-045902 → TD-TC-045902.step1.return.json, TD-TC-045902.step2.void-return.json<br>TC-045903 → TD-TC-045903.step1.return.json, TD-TC-045903.step2.void-return.json, TD-TC-045903.step3.void-return.json<br>TC-045904 → TD-TC-045904.step1.return.json, TD-TC-045904.step2.void-return.json, TD-TC-045904.step3.totals.json<br>TC-045909 → TD-TC-045909.step1.return.json, TD-TC-045909.step2.void-return.json<br>TC-045910 → TD-TC-045910.step1.return.json, TD-TC-045910.step2.void-return.json<br>TC-045911 → TD-TC-045911.step1.return.json, TD-TC-045911.step2.void-return.json<br>TC-045912 → TD-TC-045912.step1.return.json, TD-TC-045912.step2.void-return.json, TD-TC-045912.step3.void-return.json<br>TC-045913 → TD-TC-045913.step1.return.json, TD-TC-045913.step2.void-return.json, TD-TC-045913.step3.totals.json<br>TC-045960 → TD-TC-045960.step1.purchase.json, TD-TC-045960.step2.reversal.json, TD-TC-045960.step3.reversal.json<br>TC-045963 → TD-TC-045963.step1.purchase.json, TD-TC-045963.step2.reversal.json, TD-TC-045963.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-045632.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0527' (May 2027). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2705'; the file repeats '0527', which read as YYMM is month '27' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** a format-valid YYMM stand-in, e.g. 2705<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/sinclair_proprietary/Sinclair_Proprietary_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045632** (BR82_TS3_TC10)<br>**Name:** *"BUYPASS ATL105 Sinclair Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-045632.step1.purchase.json`, `TD-TC-045632.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-045632.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5533292680541743`**<br>• **Card Discretionary Block Data** = **`0527`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`456321`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-045632.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5533292680541743`**<br>• **Card Discretionary Block Data** = **`0527`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`8AVH2X`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-045632.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0527' (May 2027). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2705'; the file repeats '0527', which read as YYMM is month '27' - not a valid month. ❌<br>• **Actual** = `0527` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `2705` - the expiry as YYMM (the original's MMYY `0527` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** a format-valid YYMM stand-in, e.g. 2705<br><br>**Check by hand:** step 2, [TD-TC-045632.step2.reversal.json line 15](<../../../../30_11_11_full_run/sinclair_proprietary/test_data/TD-TC-045632.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**102 TCs** (Main)<br>TC-045570 → TD-TC-045570.step1.purchase.json, TD-TC-045570.step2.reversal.json<br>TC-045571 → TD-TC-045571.step1.purchase.json, TD-TC-045571.step2.reversal.json<br>TC-045572 → TD-TC-045572.step1.purchase.json, TD-TC-045572.step2.timeout-reversal.json<br>TC-045573 → TD-TC-045573.step1.purchase.json, TD-TC-045573.step2.timeout-reversal.json<br>TC-045580 → TD-TC-045580.step1.purchase.json, TD-TC-045580.step2.timeout-reversal.json, TD-TC-045580.step3.timeout-reversal.json<br>TC-045581 → TD-TC-045581.step1.purchase.json, TD-TC-045581.step2.timeout-reversal.json<br>TC-045591 → TD-TC-045591.json<br>TC-045602 → TD-TC-045602.step1.purchase.json, TD-TC-045602.step2.reversal.json<br>TC-045603 → TD-TC-045603.step1.purchase.json, TD-TC-045603.step2.reversal.json<br>TC-045604 → TD-TC-045604.step1.purchase.json, TD-TC-045604.step2.timeout-reversal.json<br>TC-045605 → TD-TC-045605.step1.purchase.json, TD-TC-045605.step2.timeout-reversal.json<br>TC-045612 → TD-TC-045612.step1.purchase.json, TD-TC-045612.step2.timeout-reversal.json, TD-TC-045612.step3.timeout-reversal.json<br>TC-045613 → TD-TC-045613.step1.purchase.json, TD-TC-045613.step2.timeout-reversal.json<br>TC-045632 → TD-TC-045632.step1.purchase.json, TD-TC-045632.step2.reversal.json<br>TC-045633 → TD-TC-045633.step1.purchase.json, TD-TC-045633.step2.reversal.json<br>TC-045634 → TD-TC-045634.step1.purchase.json, TD-TC-045634.step2.timeout-reversal.json<br>TC-045635 → TD-TC-045635.step1.purchase.json, TD-TC-045635.step2.timeout-reversal.json<br>TC-045642 → TD-TC-045642.step1.purchase.json, TD-TC-045642.step2.timeout-reversal.json, TD-TC-045642.step3.timeout-reversal.json<br>TC-045643 → TD-TC-045643.step1.purchase.json, TD-TC-045643.step2.timeout-reversal.json<br>TC-045662 → TD-TC-045662.step1.purchase.json, TD-TC-045662.step2.reversal.json<br>TC-045663 → TD-TC-045663.step1.purchase.json, TD-TC-045663.step2.reversal.json<br>TC-045664 → TD-TC-045664.step1.purchase.json, TD-TC-045664.step2.timeout-reversal.json<br>TC-045665 → TD-TC-045665.step1.purchase.json, TD-TC-045665.step2.timeout-reversal.json<br>TC-045672 → TD-TC-045672.step1.purchase.json, TD-TC-045672.step2.timeout-reversal.json, TD-TC-045672.step3.timeout-reversal.json<br>TC-045673 → TD-TC-045673.step1.purchase.json, TD-TC-045673.step2.timeout-reversal.json<br>TC-045692 → TD-TC-045692.step1.purchase.json, TD-TC-045692.step2.reversal.json<br>TC-045693 → TD-TC-045693.step1.purchase.json, TD-TC-045693.step2.reversal.json<br>TC-045694 → TD-TC-045694.step1.purchase.json, TD-TC-045694.step2.timeout-reversal.json<br>TC-045695 → TD-TC-045695.step1.purchase.json, TD-TC-045695.step2.timeout-reversal.json<br>TC-045700 → TD-TC-045700.step1.purchase.json, TD-TC-045700.step2.timeout-reversal.json, TD-TC-045700.step3.timeout-reversal.json<br>TC-045701 → TD-TC-045701.step1.purchase.json, TD-TC-045701.step2.timeout-reversal.json<br>TC-045722 → TD-TC-045722.step1.purchase.json, TD-TC-045722.step2.reversal.json<br>TC-045723 → TD-TC-045723.step1.purchase.json, TD-TC-045723.step2.reversal.json<br>TC-045724 → TD-TC-045724.step1.purchase.json, TD-TC-045724.step2.timeout-reversal.json<br>TC-045725 → TD-TC-045725.step1.purchase.json, TD-TC-045725.step2.timeout-reversal.json<br>TC-045732 → TD-TC-045732.step1.purchase.json, TD-TC-045732.step2.timeout-reversal.json, TD-TC-045732.step3.timeout-reversal.json<br>TC-045733 → TD-TC-045733.step1.purchase.json, TD-TC-045733.step2.timeout-reversal.json<br>TC-045744 → TD-TC-045744.step1.moto-purchase.json, TD-TC-045744.step2.moto-reversal.json<br>TC-045745 → TD-TC-045745.step1.moto-purchase.json, TD-TC-045745.step2.moto-reversal.json<br>TC-045746 → TD-TC-045746.step1.moto-purchase.json, TD-TC-045746.step2.timeout-reversal.json<br>TC-045747 → TD-TC-045747.step1.moto-purchase.json, TD-TC-045747.step2.timeout-reversal.json<br>TC-045751 → TD-TC-045751.step1.moto-purchase.json, TD-TC-045751.step2.moto-reversal.json, TD-TC-045751.step3.moto-reversal.json<br>TC-045752 → TD-TC-045752.step1.moto-purchase.json, TD-TC-045752.step2.timeout-reversal.json, TD-TC-045752.step3.timeout-reversal.json<br>TC-045759 → TD-TC-045759.step1.moto-purchase.json, TD-TC-045759.step2.moto-reversal.json<br>TC-045760 → TD-TC-045760.step1.moto-purchase.json, TD-TC-045760.step2.moto-reversal.json<br>TC-045761 → TD-TC-045761.step1.moto-purchase.json, TD-TC-045761.step2.timeout-reversal.json<br>TC-045762 → TD-TC-045762.step1.moto-purchase.json, TD-TC-045762.step2.timeout-reversal.json<br>TC-045766 → TD-TC-045766.step1.moto-purchase.json, TD-TC-045766.step2.moto-reversal.json, TD-TC-045766.step3.moto-reversal.json<br>TC-045767 → TD-TC-045767.step1.moto-purchase.json, TD-TC-045767.step2.timeout-reversal.json, TD-TC-045767.step3.timeout-reversal.json<br>TC-045774 → TD-TC-045774.step1.auth-only.json, TD-TC-045774.step2.completion.json<br>TC-045775 → TD-TC-045775.step1.auth-only.json, TD-TC-045775.step2.completion.json<br>TC-045784 → TD-TC-045784.step1.auth-only.json, TD-TC-045784.step2.completion.json<br>TC-045787 → TD-TC-045787.step1.auth-only.json, TD-TC-045787.step2.completion.json<br>TC-045788 → TD-TC-045788.step1.auth-only.json, TD-TC-045788.step2.completion.json<br>TC-045797 → TD-TC-045797.step1.auth-only.json, TD-TC-045797.step2.completion.json<br>TC-045800 → TD-TC-045800.step1.auth-only.json, TD-TC-045800.step2.completion.json<br>TC-045801 → TD-TC-045801.step1.auth-only.json, TD-TC-045801.step2.completion.json<br>TC-045810 → TD-TC-045810.step1.auth-only.json, TD-TC-045810.step2.completion.json<br>TC-045813 → TD-TC-045813.step1.auth-only.json, TD-TC-045813.step2.completion.json<br>TC-045814 → TD-TC-045814.step1.auth-only.json, TD-TC-045814.step2.completion.json<br>TC-045823 → TD-TC-045823.step1.auth-only.json, TD-TC-045823.step2.completion.json<br>TC-045826 → TD-TC-045826.step1.auth-only.json, TD-TC-045826.step2.completion.json<br>TC-045827 → TD-TC-045827.step1.auth-only.json, TD-TC-045827.step2.completion.json<br>TC-045835 → TD-TC-045835.step1.auth-only.json, TD-TC-045835.step2.completion.json<br>TC-045838 → TD-TC-045838.step1.auth-only.json, TD-TC-045838.step2.completion.json<br>TC-045839 → TD-TC-045839.step1.auth-only.json, TD-TC-045839.step2.completion.json<br>TC-045848 → TD-TC-045848.step1.auth-only.json, TD-TC-045848.step2.completion.json<br>TC-045851 → TD-TC-045851.step1.moto-auth-only.json, TD-TC-045851.step2.completion.json<br>TC-045852 → TD-TC-045852.step1.moto-auth-only.json, TD-TC-045852.step2.completion.json<br>TC-045857 → TD-TC-045857.step1.moto-auth-only.json, TD-TC-045857.step2.completion.json<br>TC-045859 → TD-TC-045859.json<br>TC-045860 → TD-TC-045860.json<br>TC-045861 → TD-TC-045861.json<br>TC-045862 → TD-TC-045862.json<br>TC-045864 → TD-TC-045864.step1.moto-auth-only.json, TD-TC-045864.step2.completion.json<br>TC-045865 → TD-TC-045865.step1.moto-auth-only.json, TD-TC-045865.step2.completion.json<br>TC-045869 → TD-TC-045869.step1.moto-auth-only.json, TD-TC-045869.step2.completion.json<br>TC-045873 → TD-TC-045873.step1.return.json, TD-TC-045873.step2.void-return.json<br>TC-045874 → TD-TC-045874.step1.return.json, TD-TC-045874.step2.void-return.json<br>TC-045876 → TD-TC-045876.step1.return.json, TD-TC-045876.step2.void-return.json, TD-TC-045876.step3.void-return.json<br>TC-045882 → TD-TC-045882.step1.return.json, TD-TC-045882.step2.void-return.json<br>TC-045883 → TD-TC-045883.step1.return.json, TD-TC-045883.step2.void-return.json<br>TC-045885 → TD-TC-045885.step1.return.json, TD-TC-045885.step2.void-return.json, TD-TC-045885.step3.void-return.json<br>TC-045891 → TD-TC-045891.step1.return.json, TD-TC-045891.step2.void-return.json<br>TC-045892 → TD-TC-045892.step1.return.json, TD-TC-045892.step2.void-return.json<br>TC-045894 → TD-TC-045894.step1.return.json, TD-TC-045894.step2.void-return.json, TD-TC-045894.step3.void-return.json<br>TC-045900 → TD-TC-045900.step1.return.json, TD-TC-045900.step2.void-return.json<br>TC-045901 → TD-TC-045901.step1.return.json, TD-TC-045901.step2.void-return.json<br>TC-045903 → TD-TC-045903.step1.return.json, TD-TC-045903.step2.void-return.json, TD-TC-045903.step3.void-return.json<br>TC-045909 → TD-TC-045909.step1.return.json, TD-TC-045909.step2.void-return.json<br>TC-045910 → TD-TC-045910.step1.return.json, TD-TC-045910.step2.void-return.json<br>TC-045912 → TD-TC-045912.step1.return.json, TD-TC-045912.step2.void-return.json, TD-TC-045912.step3.void-return.json<br>TC-045917 → TD-TC-045917.step1.return.json, TD-TC-045917.step2.void-return.json<br>TC-045918 → TD-TC-045918.step1.return.json, TD-TC-045918.step2.void-return.json<br>TC-045920 → TD-TC-045920.step1.return.json, TD-TC-045920.step2.void-return.json, TD-TC-045920.step3.void-return.json<br>TC-045954 → TD-TC-045954.step1.purchase.json, TD-TC-045954.step2.reversal.json, TD-TC-045954.step3.reversal.json<br>TC-045957 → TD-TC-045957.step1.purchase.json, TD-TC-045957.step2.reversal.json, TD-TC-045957.step3.reversal.json<br>TC-045960 → TD-TC-045960.step1.purchase.json, TD-TC-045960.step2.reversal.json, TD-TC-045960.step3.reversal.json<br>TC-045963 → TD-TC-045963.step1.purchase.json, TD-TC-045963.step2.reversal.json, TD-TC-045963.step3.reversal.json<br>TC-045966 → TD-TC-045966.step1.purchase.json, TD-TC-045966.step2.reversal.json, TD-TC-045966.step3.reversal.json<br>TC-045983 → TD-TC-045983.json<br>TC-045984 → TD-TC-045984.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>'0050' has Card Type '050', not 020 (Credit).<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** Card Type 084 (Sinclair) per Appendix E, not 050<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/sinclair_proprietary/Sinclair_Proprietary_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045570** (BR82_TS1_TC11)<br>**Name:** *"BUYPASS ATL105 Sinclair Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-045570.step1.purchase.json`, `TD-TC-045570.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-045570.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050` ❌<br>• **Account Number** = **`5564299782260355`**<br>• **Card Discretionary Block Data** = **`27111012836903991010`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`455701`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-045570.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5564299782260355`**<br>• **Card Discretionary Block Data** = **`2711`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`LHI9AT`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** '0050' has Card Type '050', not 020 (Credit). ❌<br>• **Actual** = `0050` ❌<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Corrected version.** Card Type 084 (Sinclair) per Appendix E, not 050<br><br>**Check by hand:** step 1, [TD-TC-045570.step1.purchase.json line 10](<../../../../30_11_11_full_run/sinclair_proprietary/test_data/TD-TC-045570.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-045781 → TD-TC-045781.step1.auth-only.json, TD-TC-045781.step2.completion.json, TD-TC-045781.step3.totals.json<br>TC-045782 → TD-TC-045782.step1.auth-only.json, TD-TC-045782.step2.totals.json<br>TC-045794 → TD-TC-045794.step1.auth-only.json, TD-TC-045794.step2.completion.json, TD-TC-045794.step3.totals.json<br>TC-045795 → TD-TC-045795.step1.auth-only.json, TD-TC-045795.step2.totals.json<br>TC-045807 → TD-TC-045807.step1.auth-only.json, TD-TC-045807.step2.completion.json, TD-TC-045807.step3.totals.json<br>TC-045808 → TD-TC-045808.step1.auth-only.json, TD-TC-045808.step2.totals.json<br>TC-045820 → TD-TC-045820.step1.auth-only.json, TD-TC-045820.step2.completion.json, TD-TC-045820.step3.totals.json<br>TC-045821 → TD-TC-045821.step1.auth-only.json, TD-TC-045821.step2.totals.json<br>TC-045833 → TD-TC-045833.step1.auth-only.json, TD-TC-045833.step2.completion.json, TD-TC-045833.step3.totals.json<br>TC-045834 → TD-TC-045834.step1.auth-only.json, TD-TC-045834.step2.totals.json<br>TC-045845 → TD-TC-045845.step1.auth-only.json, TD-TC-045845.step2.completion.json, TD-TC-045845.step3.totals.json<br>TC-045846 → TD-TC-045846.step1.auth-only.json, TD-TC-045846.step2.totals.json<br>TC-045854 → TD-TC-045854.step1.moto-auth-only.json, TD-TC-045854.step2.completion.json, TD-TC-045854.step3.totals.json<br>TC-045855 → TD-TC-045855.step1.moto-auth-only.json, TD-TC-045855.step2.totals.json<br>TC-045867 → TD-TC-045867.step1.moto-auth-only.json, TD-TC-045867.step2.completion.json, TD-TC-045867.step3.totals.json<br>TC-045868 → TD-TC-045868.step1.moto-auth-only.json, TD-TC-045868.step2.totals.json<br>TC-045877 → TD-TC-045877.step1.return.json, TD-TC-045877.step2.void-return.json, TD-TC-045877.step3.totals.json<br>TC-045886 → TD-TC-045886.step1.return.json, TD-TC-045886.step2.void-return.json, TD-TC-045886.step3.totals.json<br>TC-045895 → TD-TC-045895.step1.return.json, TD-TC-045895.step2.void-return.json, TD-TC-045895.step3.totals.json<br>TC-045904 → TD-TC-045904.step1.return.json, TD-TC-045904.step2.void-return.json, TD-TC-045904.step3.totals.json<br>TC-045913 → TD-TC-045913.step1.return.json, TD-TC-045913.step2.void-return.json, TD-TC-045913.step3.totals.json<br>TC-045921 → TD-TC-045921.step1.return.json, TD-TC-045921.step2.void-return.json, TD-TC-045921.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** count 00001, amount 00001500, grand total 00001500<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/sinclair_proprietary/Sinclair_Proprietary_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045781** (BR82_TS9_TC10)<br>**Name:** *"BUYPASS ATL105 Sinclair Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-045781.step1.auth-only.json`, `TD-TC-045781.step2.completion.json`, `TD-TC-045781.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-045781.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `050`<br>• **Account Number** = **`5532796646645605`**<br>• **Card Discretionary Block Data** = **`28041014849982510410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`457811`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-045781.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5532796646645605`**<br>• **Card Discretionary Block Data** = **`2804`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`457811`**<br>• **Approval Number** = **`3I2RJ3`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-045781.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`XJM0KR66`**<br>• **Software Version** = **`CWC9X2S6`**<br>• **Firmware Version** = **`6550BYC0`**<br>• **Sequence Number** = **`457812`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`PR  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-045781.step3.totals.json line 5](<../../../../30_11_11_full_run/sinclair_proprietary/test_data/TD-TC-045781.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**269 TCs** (Main)<br>TC-045559 → TD-TC-045559.step1.purchase.json, TD-TC-045559.step2.reversal.json<br>TC-045560 → TD-TC-045560.json<br>TC-045561 → TD-TC-045561.json<br>TC-045562 → TD-TC-045562.json<br>TC-045563 → TD-TC-045563.json<br>TC-045564 → TD-TC-045564.json<br>TC-045566 → TD-TC-045566.json<br>TC-045567 → TD-TC-045567.json<br>TC-045568 → TD-TC-045568.json<br>TC-045569 → TD-TC-045569.json<br>TC-045574 → TD-TC-045574.json<br>TC-045576 → TD-TC-045576.json<br>TC-045577 → TD-TC-045577.json<br>TC-045578 → TD-TC-045578.step1.purchase.json, TD-TC-045578.step2.reversal.json<br>TC-045579 → TD-TC-045579.step1.purchase.json, TD-TC-045579.step2.timeout-reversal.json<br>TC-045582 → TD-TC-045582.step1.purchase.json, TD-TC-045582.step2.timeout-reversal.json<br>TC-045583 → TD-TC-045583.step1.purchase.json, TD-TC-045583.step2.timeout-reversal.json<br>TC-045584 → TD-TC-045584.step1.purchase.json, TD-TC-045584.step2.timeout-reversal.json, TD-TC-045584.step3.timeout-reversal.json, TD-TC-045584.step4.timeout-reversal.json<br>TC-045585 → TD-TC-045585.step1.purchase.json, TD-TC-045585.step2.reversal.json, TD-TC-045585.step3.totals.json<br>TC-045586 → TD-TC-045586.step1.purchase.json, TD-TC-045586.step2.totals.json<br>TC-045587 → TD-TC-045587.json<br>TC-045588 → TD-TC-045588.json<br>TC-045590 → TD-TC-045590.json<br>TC-045592 → TD-TC-045592.json<br>TC-045593 → TD-TC-045593.json<br>TC-045594 → TD-TC-045594.json<br>TC-045595 → TD-TC-045595.json<br>TC-045596 → TD-TC-045596.json<br>TC-045598 → TD-TC-045598.json<br>TC-045599 → TD-TC-045599.json<br>TC-045600 → TD-TC-045600.json<br>TC-045601 → TD-TC-045601.json<br>TC-045606 → TD-TC-045606.json<br>TC-045608 → TD-TC-045608.json<br>TC-045609 → TD-TC-045609.json<br>TC-045610 → TD-TC-045610.step1.purchase.json, TD-TC-045610.step2.reversal.json<br>TC-045611 → TD-TC-045611.step1.purchase.json, TD-TC-045611.step2.timeout-reversal.json<br>TC-045614 → TD-TC-045614.step1.purchase.json, TD-TC-045614.step2.timeout-reversal.json<br>TC-045615 → TD-TC-045615.step1.purchase.json, TD-TC-045615.step2.timeout-reversal.json<br>TC-045616 → TD-TC-045616.step1.purchase.json, TD-TC-045616.step2.timeout-reversal.json, TD-TC-045616.step3.timeout-reversal.json, TD-TC-045616.step4.timeout-reversal.json<br>TC-045617 → TD-TC-045617.step1.purchase.json, TD-TC-045617.step2.reversal.json, TD-TC-045617.step3.totals.json<br>TC-045618 → TD-TC-045618.step1.purchase.json, TD-TC-045618.step2.totals.json<br>TC-045619 → TD-TC-045619.json<br>TC-045620 → TD-TC-045620.json<br>TC-045622 → TD-TC-045622.json<br>TC-045623 → TD-TC-045623.json<br>TC-045624 → TD-TC-045624.json<br>TC-045625 → TD-TC-045625.json<br>TC-045626 → TD-TC-045626.json<br>TC-045628 → TD-TC-045628.json<br>TC-045629 → TD-TC-045629.json<br>TC-045630 → TD-TC-045630.json<br>TC-045631 → TD-TC-045631.json<br>TC-045636 → TD-TC-045636.json<br>TC-045638 → TD-TC-045638.json<br>TC-045639 → TD-TC-045639.json<br>TC-045640 → TD-TC-045640.step1.purchase.json, TD-TC-045640.step2.reversal.json<br>TC-045641 → TD-TC-045641.step1.purchase.json, TD-TC-045641.step2.timeout-reversal.json<br>TC-045644 → TD-TC-045644.step1.purchase.json, TD-TC-045644.step2.timeout-reversal.json<br>TC-045645 → TD-TC-045645.step1.purchase.json, TD-TC-045645.step2.timeout-reversal.json<br>TC-045646 → TD-TC-045646.step1.purchase.json, TD-TC-045646.step2.timeout-reversal.json, TD-TC-045646.step3.timeout-reversal.json, TD-TC-045646.step4.timeout-reversal.json<br>TC-045647 → TD-TC-045647.step1.purchase.json, TD-TC-045647.step2.reversal.json, TD-TC-045647.step3.totals.json<br>TC-045648 → TD-TC-045648.step1.purchase.json, TD-TC-045648.step2.totals.json<br>TC-045649 → TD-TC-045649.json<br>TC-045650 → TD-TC-045650.json<br>TC-045652 → TD-TC-045652.json<br>TC-045653 → TD-TC-045653.json<br>TC-045654 → TD-TC-045654.json<br>TC-045655 → TD-TC-045655.json<br>TC-045656 → TD-TC-045656.json<br>TC-045658 → TD-TC-045658.json<br>TC-045659 → TD-TC-045659.json<br>TC-045660 → TD-TC-045660.json<br>TC-045661 → TD-TC-045661.json<br>TC-045666 → TD-TC-045666.json<br>TC-045668 → TD-TC-045668.json<br>TC-045669 → TD-TC-045669.json<br>TC-045670 → TD-TC-045670.step1.purchase.json, TD-TC-045670.step2.reversal.json<br>TC-045671 → TD-TC-045671.step1.purchase.json, TD-TC-045671.step2.timeout-reversal.json<br>TC-045674 → TD-TC-045674.step1.purchase.json, TD-TC-045674.step2.timeout-reversal.json<br>TC-045675 → TD-TC-045675.step1.purchase.json, TD-TC-045675.step2.timeout-reversal.json<br>TC-045676 → TD-TC-045676.step1.purchase.json, TD-TC-045676.step2.timeout-reversal.json, TD-TC-045676.step3.timeout-reversal.json, TD-TC-045676.step4.timeout-reversal.json<br>TC-045677 → TD-TC-045677.step1.purchase.json, TD-TC-045677.step2.reversal.json, TD-TC-045677.step3.totals.json<br>TC-045678 → TD-TC-045678.step1.purchase.json, TD-TC-045678.step2.totals.json<br>TC-045679 → TD-TC-045679.json<br>TC-045680 → TD-TC-045680.json<br>TC-045682 → TD-TC-045682.json<br>TC-045683 → TD-TC-045683.json<br>TC-045684 → TD-TC-045684.json<br>TC-045685 → TD-TC-045685.json<br>TC-045686 → TD-TC-045686.json<br>TC-045688 → TD-TC-045688.json<br>TC-045689 → TD-TC-045689.json<br>TC-045690 → TD-TC-045690.json<br>TC-045691 → TD-TC-045691.json<br>TC-045696 → TD-TC-045696.json<br>TC-045697 → TD-TC-045697.json<br>TC-045698 → TD-TC-045698.step1.purchase.json, TD-TC-045698.step2.reversal.json<br>TC-045699 → TD-TC-045699.step1.purchase.json, TD-TC-045699.step2.timeout-reversal.json<br>TC-045702 → TD-TC-045702.step1.purchase.json, TD-TC-045702.step2.timeout-reversal.json<br>TC-045703 → TD-TC-045703.step1.purchase.json, TD-TC-045703.step2.timeout-reversal.json<br>TC-045704 → TD-TC-045704.step1.purchase.json, TD-TC-045704.step2.timeout-reversal.json, TD-TC-045704.step3.timeout-reversal.json, TD-TC-045704.step4.timeout-reversal.json<br>TC-045705 → TD-TC-045705.step1.purchase.json, TD-TC-045705.step2.reversal.json, TD-TC-045705.step3.totals.json<br>TC-045706 → TD-TC-045706.step1.purchase.json, TD-TC-045706.step2.totals.json<br>TC-045707 → TD-TC-045707.json<br>TC-045708 → TD-TC-045708.json<br>TC-045711 → TD-TC-045711.json<br>TC-045712 → TD-TC-045712.json<br>TC-045713 → TD-TC-045713.json<br>TC-045714 → TD-TC-045714.json<br>TC-045715 → TD-TC-045715.json<br>TC-045716 → TD-TC-045716.json<br>TC-045718 → TD-TC-045718.json<br>TC-045719 → TD-TC-045719.json<br>TC-045720 → TD-TC-045720.json<br>TC-045721 → TD-TC-045721.json<br>TC-045726 → TD-TC-045726.json<br>TC-045728 → TD-TC-045728.json<br>TC-045729 → TD-TC-045729.json<br>TC-045730 → TD-TC-045730.step1.purchase.json, TD-TC-045730.step2.reversal.json<br>TC-045731 → TD-TC-045731.step1.purchase.json, TD-TC-045731.step2.timeout-reversal.json<br>TC-045734 → TD-TC-045734.step1.purchase.json, TD-TC-045734.step2.timeout-reversal.json<br>TC-045735 → TD-TC-045735.step1.purchase.json, TD-TC-045735.step2.timeout-reversal.json<br>TC-045736 → TD-TC-045736.step1.purchase.json, TD-TC-045736.step2.timeout-reversal.json, TD-TC-045736.step3.timeout-reversal.json, TD-TC-045736.step4.timeout-reversal.json<br>TC-045737 → TD-TC-045737.step1.purchase.json, TD-TC-045737.step2.reversal.json, TD-TC-045737.step3.totals.json<br>TC-045738 → TD-TC-045738.step1.purchase.json, TD-TC-045738.step2.totals.json<br>TC-045739 → TD-TC-045739.json<br>TC-045740 → TD-TC-045740.json<br>TC-045742 → TD-TC-045742.step1.moto-purchase.json, TD-TC-045742.step2.moto-reversal.json<br>TC-045743 → TD-TC-045743.json<br>TC-045748 → TD-TC-045748.json<br>TC-045749 → TD-TC-045749.step1.moto-purchase.json, TD-TC-045749.step2.moto-reversal.json<br>TC-045750 → TD-TC-045750.step1.moto-purchase.json, TD-TC-045750.step2.timeout-reversal.json<br>TC-045753 → TD-TC-045753.step1.moto-purchase.json, TD-TC-045753.step2.timeout-reversal.json<br>TC-045754 → TD-TC-045754.step1.moto-purchase.json, TD-TC-045754.step2.moto-reversal.json, TD-TC-045754.step3.totals.json<br>TC-045755 → TD-TC-045755.step1.moto-purchase.json, TD-TC-045755.step2.totals.json<br>TC-045758 → TD-TC-045758.json<br>TC-045763 → TD-TC-045763.json<br>TC-045764 → TD-TC-045764.step1.moto-purchase.json, TD-TC-045764.step2.moto-reversal.json<br>TC-045765 → TD-TC-045765.step1.moto-purchase.json, TD-TC-045765.step2.timeout-reversal.json<br>TC-045768 → TD-TC-045768.step1.moto-purchase.json, TD-TC-045768.step2.timeout-reversal.json<br>TC-045769 → TD-TC-045769.step1.moto-purchase.json, TD-TC-045769.step2.moto-reversal.json, TD-TC-045769.step3.totals.json<br>TC-045770 → TD-TC-045770.step1.moto-purchase.json, TD-TC-045770.step2.totals.json<br>TC-045772 → TD-TC-045772.step1.auth-only.json, TD-TC-045772.step2.completion.json<br>TC-045773 → TD-TC-045773.json<br>TC-045776 → TD-TC-045776.step1.auth-only.json, TD-TC-045776.step2.completion.json<br>TC-045777 → TD-TC-045777.step1.auth-only.json, TD-TC-045777.step2.completion.json, TD-TC-045777.step3.reversal.json<br>TC-045778 → TD-TC-045778.step1.auth-only.json, TD-TC-045778.step2.completion.json, TD-TC-045778.step3.timeout-reversal.json<br>TC-045779 → TD-TC-045779.step1.auth-only.json, TD-TC-045779.step2.completion.json<br>TC-045780 → TD-TC-045780.step1.auth-only.json, TD-TC-045780.step2.completion.json<br>TC-045781 → TD-TC-045781.step1.auth-only.json, TD-TC-045781.step2.completion.json, TD-TC-045781.step3.totals.json<br>TC-045782 → TD-TC-045782.step1.auth-only.json, TD-TC-045782.step2.totals.json<br>TC-045786 → TD-TC-045786.json<br>TC-045789 → TD-TC-045789.step1.auth-only.json, TD-TC-045789.step2.completion.json<br>TC-045790 → TD-TC-045790.step1.auth-only.json, TD-TC-045790.step2.completion.json, TD-TC-045790.step3.reversal.json<br>TC-045791 → TD-TC-045791.step1.auth-only.json, TD-TC-045791.step2.completion.json, TD-TC-045791.step3.timeout-reversal.json<br>TC-045792 → TD-TC-045792.step1.auth-only.json, TD-TC-045792.step2.completion.json<br>TC-045793 → TD-TC-045793.step1.auth-only.json, TD-TC-045793.step2.completion.json<br>TC-045794 → TD-TC-045794.step1.auth-only.json, TD-TC-045794.step2.completion.json, TD-TC-045794.step3.totals.json<br>TC-045795 → TD-TC-045795.step1.auth-only.json, TD-TC-045795.step2.totals.json<br>TC-045799 → TD-TC-045799.json<br>TC-045802 → TD-TC-045802.step1.auth-only.json, TD-TC-045802.step2.completion.json<br>TC-045803 → TD-TC-045803.step1.auth-only.json, TD-TC-045803.step2.completion.json, TD-TC-045803.step3.reversal.json<br>TC-045804 → TD-TC-045804.step1.auth-only.json, TD-TC-045804.step2.completion.json, TD-TC-045804.step3.timeout-reversal.json<br>TC-045805 → TD-TC-045805.step1.auth-only.json, TD-TC-045805.step2.completion.json<br>TC-045806 → TD-TC-045806.step1.auth-only.json, TD-TC-045806.step2.completion.json<br>TC-045807 → TD-TC-045807.step1.auth-only.json, TD-TC-045807.step2.completion.json, TD-TC-045807.step3.totals.json<br>TC-045808 → TD-TC-045808.step1.auth-only.json, TD-TC-045808.step2.totals.json<br>TC-045812 → TD-TC-045812.json<br>TC-045815 → TD-TC-045815.step1.auth-only.json, TD-TC-045815.step2.completion.json<br>TC-045816 → TD-TC-045816.step1.auth-only.json, TD-TC-045816.step2.completion.json, TD-TC-045816.step3.reversal.json<br>TC-045817 → TD-TC-045817.step1.auth-only.json, TD-TC-045817.step2.completion.json, TD-TC-045817.step3.timeout-reversal.json<br>TC-045818 → TD-TC-045818.step1.auth-only.json, TD-TC-045818.step2.completion.json<br>TC-045819 → TD-TC-045819.step1.auth-only.json, TD-TC-045819.step2.completion.json<br>TC-045820 → TD-TC-045820.step1.auth-only.json, TD-TC-045820.step2.completion.json, TD-TC-045820.step3.totals.json<br>TC-045821 → TD-TC-045821.step1.auth-only.json, TD-TC-045821.step2.totals.json<br>TC-045825 → TD-TC-045825.json<br>TC-045828 → TD-TC-045828.step1.auth-only.json, TD-TC-045828.step2.completion.json<br>TC-045829 → TD-TC-045829.step1.auth-only.json, TD-TC-045829.step2.completion.json, TD-TC-045829.step3.reversal.json<br>TC-045830 → TD-TC-045830.step1.auth-only.json, TD-TC-045830.step2.completion.json, TD-TC-045830.step3.timeout-reversal.json<br>TC-045831 → TD-TC-045831.step1.auth-only.json, TD-TC-045831.step2.completion.json<br>TC-045832 → TD-TC-045832.step1.auth-only.json, TD-TC-045832.step2.completion.json<br>TC-045833 → TD-TC-045833.step1.auth-only.json, TD-TC-045833.step2.completion.json, TD-TC-045833.step3.totals.json<br>TC-045834 → TD-TC-045834.step1.auth-only.json, TD-TC-045834.step2.totals.json<br>TC-045837 → TD-TC-045837.json<br>TC-045840 → TD-TC-045840.step1.auth-only.json, TD-TC-045840.step2.completion.json<br>TC-045841 → TD-TC-045841.step1.auth-only.json, TD-TC-045841.step2.completion.json, TD-TC-045841.step3.reversal.json<br>TC-045842 → TD-TC-045842.step1.auth-only.json, TD-TC-045842.step2.completion.json, TD-TC-045842.step3.timeout-reversal.json<br>TC-045843 → TD-TC-045843.step1.auth-only.json, TD-TC-045843.step2.completion.json<br>TC-045844 → TD-TC-045844.step1.auth-only.json, TD-TC-045844.step2.completion.json<br>TC-045845 → TD-TC-045845.step1.auth-only.json, TD-TC-045845.step2.completion.json, TD-TC-045845.step3.totals.json<br>TC-045846 → TD-TC-045846.step1.auth-only.json, TD-TC-045846.step2.totals.json<br>TC-045850 → TD-TC-045850.json<br>TC-045853 → TD-TC-045853.step1.moto-auth-only.json, TD-TC-045853.step2.completion.json<br>TC-045854 → TD-TC-045854.step1.moto-auth-only.json, TD-TC-045854.step2.completion.json, TD-TC-045854.step3.totals.json<br>TC-045855 → TD-TC-045855.step1.moto-auth-only.json, TD-TC-045855.step2.totals.json<br>TC-045863 → TD-TC-045863.json<br>TC-045866 → TD-TC-045866.step1.moto-auth-only.json, TD-TC-045866.step2.completion.json<br>TC-045867 → TD-TC-045867.step1.moto-auth-only.json, TD-TC-045867.step2.completion.json, TD-TC-045867.step3.totals.json<br>TC-045868 → TD-TC-045868.step1.moto-auth-only.json, TD-TC-045868.step2.totals.json<br>TC-045871 → TD-TC-045871.step1.return.json, TD-TC-045871.step2.void-return.json<br>TC-045872 → TD-TC-045872.json<br>TC-045875 → TD-TC-045875.step1.return.json, TD-TC-045875.step2.void-return.json<br>TC-045877 → TD-TC-045877.step1.return.json, TD-TC-045877.step2.void-return.json, TD-TC-045877.step3.totals.json<br>TC-045878 → TD-TC-045878.step1.return.json, TD-TC-045878.step2.totals.json<br>TC-045881 → TD-TC-045881.json<br>TC-045884 → TD-TC-045884.step1.return.json, TD-TC-045884.step2.void-return.json<br>TC-045886 → TD-TC-045886.step1.return.json, TD-TC-045886.step2.void-return.json, TD-TC-045886.step3.totals.json<br>TC-045887 → TD-TC-045887.step1.return.json, TD-TC-045887.step2.totals.json<br>TC-045890 → TD-TC-045890.json<br>TC-045893 → TD-TC-045893.step1.return.json, TD-TC-045893.step2.void-return.json<br>TC-045895 → TD-TC-045895.step1.return.json, TD-TC-045895.step2.void-return.json, TD-TC-045895.step3.totals.json<br>TC-045896 → TD-TC-045896.step1.return.json, TD-TC-045896.step2.totals.json<br>TC-045899 → TD-TC-045899.json<br>TC-045902 → TD-TC-045902.step1.return.json, TD-TC-045902.step2.void-return.json<br>TC-045904 → TD-TC-045904.step1.return.json, TD-TC-045904.step2.void-return.json, TD-TC-045904.step3.totals.json<br>TC-045905 → TD-TC-045905.step1.return.json, TD-TC-045905.step2.totals.json<br>TC-045908 → TD-TC-045908.json<br>TC-045911 → TD-TC-045911.step1.return.json, TD-TC-045911.step2.void-return.json<br>TC-045913 → TD-TC-045913.step1.return.json, TD-TC-045913.step2.void-return.json, TD-TC-045913.step3.totals.json<br>TC-045914 → TD-TC-045914.step1.return.json, TD-TC-045914.step2.totals.json<br>TC-045916 → TD-TC-045916.json<br>TC-045919 → TD-TC-045919.step1.return.json, TD-TC-045919.step2.void-return.json<br>TC-045921 → TD-TC-045921.step1.return.json, TD-TC-045921.step2.void-return.json, TD-TC-045921.step3.totals.json<br>TC-045922 → TD-TC-045922.step1.return.json, TD-TC-045922.step2.totals.json<br>TC-045925 → TD-TC-045925.json<br>TC-045926 → TD-TC-045926.step1.account-verification.json, TD-TC-045926.step2.totals.json<br>TC-045929 → TD-TC-045929.json<br>TC-045930 → TD-TC-045930.step1.account-verification.json, TD-TC-045930.step2.totals.json<br>TC-045933 → TD-TC-045933.json<br>TC-045934 → TD-TC-045934.step1.account-verification.json, TD-TC-045934.step2.totals.json<br>TC-045937 → TD-TC-045937.json<br>TC-045938 → TD-TC-045938.step1.account-verification.json, TD-TC-045938.step2.totals.json<br>TC-045941 → TD-TC-045941.json<br>TC-045942 → TD-TC-045942.step1.account-verification.json, TD-TC-045942.step2.totals.json<br>TC-045944 → TD-TC-045944.json<br>TC-045945 → TD-TC-045945.step1.account-verification.json, TD-TC-045945.step2.totals.json<br>TC-045948 → TD-TC-045948.json<br>TC-045949 → TD-TC-045949.json<br>TC-045950 → TD-TC-045950.json<br>TC-045951 → TD-TC-045951.json<br>TC-045952 → TD-TC-045952.json<br>TC-045953 → TD-TC-045953.json<br>TC-045956 → TD-TC-045956.json<br>TC-045959 → TD-TC-045959.json<br>TC-045962 → TD-TC-045962.json<br>TC-045965 → TD-TC-045965.json<br>TC-045968 → TD-TC-045968.json<br>TC-045970 → TD-TC-045970.json<br>TC-045972 → TD-TC-045972.json<br>TC-045974 → TD-TC-045974.json<br>TC-045976 → TD-TC-045976.json<br>TC-045978 → TD-TC-045978.json<br>TC-045979 → TD-TC-045979.json<br>TC-045980 → TD-TC-045980.json<br>TC-045981 → TD-TC-045981.json<br>TC-045982 → TD-TC-045982.json<br>TC-045989 → TD-TC-045989.json<br>TC-045990 → TD-TC-045990.json<br>TC-045991 → TD-TC-045991.json<br>TC-045992 → TD-TC-045992.json<br>TC-045993 → TD-TC-045993.json<br>TC-045994 → TD-TC-045994.json<br>TC-045995 → TD-TC-045995.json<br>TC-045996 → TD-TC-045996.json<br>TC-045997 → TD-TC-045997.json<br>TC-045998 → TD-TC-045998.json<br>TC-045999 → TD-TC-045999.json<br>TC-046000 → TD-TC-046000.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>'0050' has Card Type '050', not 020 (Credit).<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** Card Type 084 (Sinclair) per Appendix E<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/sinclair_proprietary/Sinclair_Proprietary_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045559** (BR82_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Sinclair Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-045559.step1.purchase.json`, `TD-TC-045559.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-045559.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050` ❌<br>• **Account Number** = **`5560962170309613`**<br>• **Card Discretionary Block Data** = **`31091018807030312610`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`455591`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`033`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br><br>**Step 2 file: `TD-TC-045559.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5560962170309613`**<br>• **Card Discretionary Block Data** = **`3109`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`455591`**<br>• **Approval Number** = **`9KI5X4`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br><br>**What is wrong.** '0050' has Card Type '050', not 020 (Credit). ❌<br>• **Actual** = `0050` ❌<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Corrected version.** Card Type 084 (Sinclair) per Appendix E<br><br>**Check by hand:** step 1, [TD-TC-045559.step1.purchase.json line 10](<../../../../30_11_11_full_run/sinclair_proprietary/test_data/TD-TC-045559.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-045692 → TD-TC-045692.step1.purchase.json, TD-TC-045692.step2.reversal.json<br>TC-045693 → TD-TC-045693.step1.purchase.json, TD-TC-045693.step2.reversal.json<br>TC-045694 → TD-TC-045694.step1.purchase.json, TD-TC-045694.step2.timeout-reversal.json<br>TC-045695 → TD-TC-045695.step1.purchase.json, TD-TC-045695.step2.timeout-reversal.json<br>TC-045700 → TD-TC-045700.step1.purchase.json, TD-TC-045700.step2.timeout-reversal.json, TD-TC-045700.step3.timeout-reversal.json<br>TC-045701 → TD-TC-045701.step1.purchase.json, TD-TC-045701.step2.timeout-reversal.json<br>TC-045759 → TD-TC-045759.step1.moto-purchase.json, TD-TC-045759.step2.moto-reversal.json<br>TC-045760 → TD-TC-045760.step1.moto-purchase.json, TD-TC-045760.step2.moto-reversal.json<br>TC-045761 → TD-TC-045761.step1.moto-purchase.json, TD-TC-045761.step2.timeout-reversal.json<br>TC-045762 → TD-TC-045762.step1.moto-purchase.json, TD-TC-045762.step2.timeout-reversal.json<br>TC-045766 → TD-TC-045766.step1.moto-purchase.json, TD-TC-045766.step2.moto-reversal.json, TD-TC-045766.step3.moto-reversal.json<br>TC-045767 → TD-TC-045767.step1.moto-purchase.json, TD-TC-045767.step2.timeout-reversal.json, TD-TC-045767.step3.timeout-reversal.json<br>TC-045826 → TD-TC-045826.step1.auth-only.json, TD-TC-045826.step2.completion.json<br>TC-045827 → TD-TC-045827.step1.auth-only.json, TD-TC-045827.step2.completion.json<br>TC-045835 → TD-TC-045835.step1.auth-only.json, TD-TC-045835.step2.completion.json<br>TC-045864 → TD-TC-045864.step1.moto-auth-only.json, TD-TC-045864.step2.completion.json<br>TC-045865 → TD-TC-045865.step1.moto-auth-only.json, TD-TC-045865.step2.completion.json<br>TC-045869 → TD-TC-045869.step1.moto-auth-only.json, TD-TC-045869.step2.completion.json<br>TC-045909 → TD-TC-045909.step1.return.json, TD-TC-045909.step2.void-return.json<br>TC-045910 → TD-TC-045910.step1.return.json, TD-TC-045910.step2.void-return.json<br>TC-045912 → TD-TC-045912.step1.return.json, TD-TC-045912.step2.void-return.json, TD-TC-045912.step3.void-return.json<br>TC-045983 → TD-TC-045983.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/sinclair_proprietary/Sinclair_Proprietary_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045692** (BR82_TS5_TC10)<br>**Name:** *"BUYPASS ATL105 Sinclair Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-045692.step1.purchase.json`, `TD-TC-045692.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-045692.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5560969358938741`**<br>• **Card Discretionary Block Data** = **`0830`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`456921`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-045692.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5560969358938741`**<br>• **Card Discretionary Block Data** = **`0830`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`SU12AP`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-045692.step1.purchase.json line 27](<../../../../30_11_11_full_run/sinclair_proprietary/test_data/TD-TC-045692.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-045983 → TD-TC-045983.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/sinclair_proprietary/Sinclair_Proprietary_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045983** (BR82_TS21_TC1)<br>**Name:** *"BUYPASS ATL105 Sinclair Proprietary MERCHANT 01 POS Credential on File Merchandise Return Required field Sequence Number sent empty → declined"*<br>**Goal:** Required field Sequence Number sent empty<br>**File:** `TD-TC-045983.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `066`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `7` + `050`<br>• **Account Number** = **`5564552265009578`**<br>• **Card Discretionary Block Data** = **`0627`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-045983.json line 27](<../../../../30_11_11_full_run/sinclair_proprietary/test_data/TD-TC-045983.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-045985 → TD-TC-045985.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/sinclair_proprietary/Sinclair_Proprietary_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045985** (BR82_TS89_TC1)<br>**Name:** *"BUYPASS ATL105 Sinclair Proprietary SAMPLE Petroleum POS Magnetic Stripe Merchandise Return Required field Prompt Code omitted → declined"*<br>**Goal:** Required field Prompt Code omitted<br>**File:** `TD-TC-045985.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `084`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`KC47645707001`**<br>• **Account Number** = **`5564172748063678`**<br>• **Card Discretionary Block Data** = **`29051011708424250910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`459851`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-045985.json line 24](<../../../../30_11_11_full_run/sinclair_proprietary/test_data/TD-TC-045985.json#L24>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**46 TCs** (Main)<br>TC-045682 → TD-TC-045682.json<br>TC-045683 → TD-TC-045683.json<br>TC-045684 → TD-TC-045684.json<br>TC-045685 → TD-TC-045685.json<br>TC-045686 → TD-TC-045686.json<br>TC-045688 → TD-TC-045688.json<br>TC-045689 → TD-TC-045689.json<br>TC-045690 → TD-TC-045690.json<br>TC-045691 → TD-TC-045691.json<br>TC-045696 → TD-TC-045696.json<br>TC-045697 → TD-TC-045697.json<br>TC-045698 → TD-TC-045698.step1.purchase.json, TD-TC-045698.step2.reversal.json<br>TC-045699 → TD-TC-045699.step1.purchase.json, TD-TC-045699.step2.timeout-reversal.json<br>TC-045702 → TD-TC-045702.step1.purchase.json, TD-TC-045702.step2.timeout-reversal.json<br>TC-045703 → TD-TC-045703.step1.purchase.json, TD-TC-045703.step2.timeout-reversal.json<br>TC-045704 → TD-TC-045704.step1.purchase.json, TD-TC-045704.step2.timeout-reversal.json, TD-TC-045704.step3.timeout-reversal.json, TD-TC-045704.step4.timeout-reversal.json<br>TC-045705 → TD-TC-045705.step1.purchase.json, TD-TC-045705.step2.reversal.json, TD-TC-045705.step3.totals.json<br>TC-045706 → TD-TC-045706.step1.purchase.json, TD-TC-045706.step2.totals.json<br>TC-045707 → TD-TC-045707.json<br>TC-045708 → TD-TC-045708.json<br>TC-045711 → TD-TC-045711.json<br>TC-045758 → TD-TC-045758.json<br>TC-045763 → TD-TC-045763.json<br>TC-045764 → TD-TC-045764.step1.moto-purchase.json, TD-TC-045764.step2.moto-reversal.json<br>TC-045765 → TD-TC-045765.step1.moto-purchase.json, TD-TC-045765.step2.timeout-reversal.json<br>TC-045768 → TD-TC-045768.step1.moto-purchase.json, TD-TC-045768.step2.timeout-reversal.json<br>TC-045769 → TD-TC-045769.step1.moto-purchase.json, TD-TC-045769.step2.moto-reversal.json, TD-TC-045769.step3.totals.json<br>TC-045770 → TD-TC-045770.step1.moto-purchase.json, TD-TC-045770.step2.totals.json<br>TC-045825 → TD-TC-045825.json<br>TC-045828 → TD-TC-045828.step1.auth-only.json, TD-TC-045828.step2.completion.json<br>TC-045829 → TD-TC-045829.step1.auth-only.json, TD-TC-045829.step2.completion.json, TD-TC-045829.step3.reversal.json<br>TC-045830 → TD-TC-045830.step1.auth-only.json, TD-TC-045830.step2.completion.json, TD-TC-045830.step3.timeout-reversal.json<br>TC-045831 → TD-TC-045831.step1.auth-only.json, TD-TC-045831.step2.completion.json<br>TC-045832 → TD-TC-045832.step1.auth-only.json, TD-TC-045832.step2.completion.json<br>TC-045833 → TD-TC-045833.step1.auth-only.json, TD-TC-045833.step2.completion.json, TD-TC-045833.step3.totals.json<br>TC-045834 → TD-TC-045834.step1.auth-only.json, TD-TC-045834.step2.totals.json<br>TC-045863 → TD-TC-045863.json<br>TC-045866 → TD-TC-045866.step1.moto-auth-only.json, TD-TC-045866.step2.completion.json<br>TC-045867 → TD-TC-045867.step1.moto-auth-only.json, TD-TC-045867.step2.completion.json, TD-TC-045867.step3.totals.json<br>TC-045868 → TD-TC-045868.step1.moto-auth-only.json, TD-TC-045868.step2.totals.json<br>TC-045908 → TD-TC-045908.json<br>TC-045911 → TD-TC-045911.step1.return.json, TD-TC-045911.step2.void-return.json<br>TC-045913 → TD-TC-045913.step1.return.json, TD-TC-045913.step2.void-return.json, TD-TC-045913.step3.totals.json<br>TC-045914 → TD-TC-045914.step1.return.json, TD-TC-045914.step2.totals.json<br>TC-045941 → TD-TC-045941.json<br>TC-045942 → TD-TC-045942.step1.account-verification.json, TD-TC-045942.step2.totals.json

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
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/sinclair_proprietary/Sinclair_Proprietary_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045682** (BR82_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Sinclair Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-045682.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5560968410565906`**<br>• **Card Discretionary Block Data** = **`0628`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`456821`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-045682.json line 27](<../../../../30_11_11_full_run/sinclair_proprietary/test_data/TD-TC-045682.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**42 TCs** (Main)<br>TC-045586 → TD-TC-045586.step1.purchase.json, TD-TC-045586.step2.totals.json<br>TC-045618 → TD-TC-045618.step1.purchase.json, TD-TC-045618.step2.totals.json<br>TC-045648 → TD-TC-045648.step1.purchase.json, TD-TC-045648.step2.totals.json<br>TC-045678 → TD-TC-045678.step1.purchase.json, TD-TC-045678.step2.totals.json<br>TC-045706 → TD-TC-045706.step1.purchase.json, TD-TC-045706.step2.totals.json<br>TC-045738 → TD-TC-045738.step1.purchase.json, TD-TC-045738.step2.totals.json<br>TC-045755 → TD-TC-045755.step1.moto-purchase.json, TD-TC-045755.step2.totals.json<br>TC-045770 → TD-TC-045770.step1.moto-purchase.json, TD-TC-045770.step2.totals.json<br>TC-045781 → TD-TC-045781.step1.auth-only.json, TD-TC-045781.step2.completion.json, TD-TC-045781.step3.totals.json<br>TC-045782 → TD-TC-045782.step1.auth-only.json, TD-TC-045782.step2.totals.json<br>TC-045794 → TD-TC-045794.step1.auth-only.json, TD-TC-045794.step2.completion.json, TD-TC-045794.step3.totals.json<br>TC-045795 → TD-TC-045795.step1.auth-only.json, TD-TC-045795.step2.totals.json<br>TC-045807 → TD-TC-045807.step1.auth-only.json, TD-TC-045807.step2.completion.json, TD-TC-045807.step3.totals.json<br>TC-045808 → TD-TC-045808.step1.auth-only.json, TD-TC-045808.step2.totals.json<br>TC-045820 → TD-TC-045820.step1.auth-only.json, TD-TC-045820.step2.completion.json, TD-TC-045820.step3.totals.json<br>TC-045821 → TD-TC-045821.step1.auth-only.json, TD-TC-045821.step2.totals.json<br>TC-045833 → TD-TC-045833.step1.auth-only.json, TD-TC-045833.step2.completion.json, TD-TC-045833.step3.totals.json<br>TC-045834 → TD-TC-045834.step1.auth-only.json, TD-TC-045834.step2.totals.json<br>TC-045845 → TD-TC-045845.step1.auth-only.json, TD-TC-045845.step2.completion.json, TD-TC-045845.step3.totals.json<br>TC-045846 → TD-TC-045846.step1.auth-only.json, TD-TC-045846.step2.totals.json<br>TC-045854 → TD-TC-045854.step1.moto-auth-only.json, TD-TC-045854.step2.completion.json, TD-TC-045854.step3.totals.json<br>TC-045855 → TD-TC-045855.step1.moto-auth-only.json, TD-TC-045855.step2.totals.json<br>TC-045867 → TD-TC-045867.step1.moto-auth-only.json, TD-TC-045867.step2.completion.json, TD-TC-045867.step3.totals.json<br>TC-045868 → TD-TC-045868.step1.moto-auth-only.json, TD-TC-045868.step2.totals.json<br>TC-045877 → TD-TC-045877.step1.return.json, TD-TC-045877.step2.void-return.json, TD-TC-045877.step3.totals.json<br>TC-045878 → TD-TC-045878.step1.return.json, TD-TC-045878.step2.totals.json<br>TC-045886 → TD-TC-045886.step1.return.json, TD-TC-045886.step2.void-return.json, TD-TC-045886.step3.totals.json<br>TC-045887 → TD-TC-045887.step1.return.json, TD-TC-045887.step2.totals.json<br>TC-045895 → TD-TC-045895.step1.return.json, TD-TC-045895.step2.void-return.json, TD-TC-045895.step3.totals.json<br>TC-045896 → TD-TC-045896.step1.return.json, TD-TC-045896.step2.totals.json<br>TC-045904 → TD-TC-045904.step1.return.json, TD-TC-045904.step2.void-return.json, TD-TC-045904.step3.totals.json<br>TC-045905 → TD-TC-045905.step1.return.json, TD-TC-045905.step2.totals.json<br>TC-045913 → TD-TC-045913.step1.return.json, TD-TC-045913.step2.void-return.json, TD-TC-045913.step3.totals.json<br>TC-045914 → TD-TC-045914.step1.return.json, TD-TC-045914.step2.totals.json<br>TC-045921 → TD-TC-045921.step1.return.json, TD-TC-045921.step2.void-return.json, TD-TC-045921.step3.totals.json<br>TC-045922 → TD-TC-045922.step1.return.json, TD-TC-045922.step2.totals.json<br>TC-045926 → TD-TC-045926.step1.account-verification.json, TD-TC-045926.step2.totals.json<br>TC-045930 → TD-TC-045930.step1.account-verification.json, TD-TC-045930.step2.totals.json<br>TC-045934 → TD-TC-045934.step1.account-verification.json, TD-TC-045934.step2.totals.json<br>TC-045938 → TD-TC-045938.step1.account-verification.json, TD-TC-045938.step2.totals.json<br>TC-045942 → TD-TC-045942.step1.account-verification.json, TD-TC-045942.step2.totals.json<br>TC-045945 → TD-TC-045945.step1.account-verification.json, TD-TC-045945.step2.totals.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** 'PR  ' is not the CC bucket of a MasterCard Credit card.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.365** (printed 13-32), Element 13 Card Label (Chapter 13): "Fixed length of four alphanumeric characters; left-aligned and space-filled" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=60>)<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/sinclair_proprietary/Sinclair_Proprietary_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045586** (BR82_TS1_TC26)<br>**Name:** *"BUYPASS ATL105 Sinclair Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-045586.step1.purchase.json`, `TD-TC-045586.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-045586.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5567923908683144`**<br>• **Card Discretionary Block Data** = **`29121017305046129810`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`455861`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-045586.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`4BIGQI5U`**<br>• **Software Version** = **`D5G1QRC6`**<br>• **Firmware Version** = **`RLA7VQZV`**<br>• **Sequence Number** = **`455862`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`PR  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'PR  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `PR  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-045586.step2.totals.json line 20](<../../../../30_11_11_full_run/sinclair_proprietary/test_data/TD-TC-045586.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**3 TCs** (Main)<br>TC-045590 → TD-TC-045590.json<br>TC-045990 → TD-TC-045990.json<br>TC-045996 → TD-TC-045996.json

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
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/sinclair_proprietary/Sinclair_Proprietary_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045590** (BR82_TS1_TC29)<br>**Name:** *"BUYPASS ATL105 Sinclair Proprietary MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-045590.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `050`<br>• **Account Number** = **`5533774006796622`**<br>• **Card Discretionary Block Data** = **`3212`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`455901`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-045590.json line 23](<../../../../30_11_11_full_run/sinclair_proprietary/test_data/TD-TC-045590.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**135 TCs** (Main)<br>TC-045578 → TD-TC-045578.step1.purchase.json, TD-TC-045578.step2.reversal.json<br>TC-045579 → TD-TC-045579.step1.purchase.json, TD-TC-045579.step2.timeout-reversal.json<br>TC-045580 → TD-TC-045580.step1.purchase.json, TD-TC-045580.step2.timeout-reversal.json, TD-TC-045580.step3.timeout-reversal.json<br>TC-045582 → TD-TC-045582.step1.purchase.json, TD-TC-045582.step2.timeout-reversal.json<br>TC-045583 → TD-TC-045583.step1.purchase.json, TD-TC-045583.step2.timeout-reversal.json<br>TC-045584 → TD-TC-045584.step1.purchase.json, TD-TC-045584.step2.timeout-reversal.json, TD-TC-045584.step3.timeout-reversal.json, TD-TC-045584.step4.timeout-reversal.json<br>TC-045585 → TD-TC-045585.step1.purchase.json, TD-TC-045585.step2.reversal.json, TD-TC-045585.step3.totals.json<br>TC-045590 → TD-TC-045590.json<br>TC-045610 → TD-TC-045610.step1.purchase.json, TD-TC-045610.step2.reversal.json<br>TC-045611 → TD-TC-045611.step1.purchase.json, TD-TC-045611.step2.timeout-reversal.json<br>TC-045612 → TD-TC-045612.step1.purchase.json, TD-TC-045612.step2.timeout-reversal.json, TD-TC-045612.step3.timeout-reversal.json<br>TC-045614 → TD-TC-045614.step1.purchase.json, TD-TC-045614.step2.timeout-reversal.json<br>TC-045615 → TD-TC-045615.step1.purchase.json, TD-TC-045615.step2.timeout-reversal.json<br>TC-045616 → TD-TC-045616.step1.purchase.json, TD-TC-045616.step2.timeout-reversal.json, TD-TC-045616.step3.timeout-reversal.json, TD-TC-045616.step4.timeout-reversal.json<br>TC-045617 → TD-TC-045617.step1.purchase.json, TD-TC-045617.step2.reversal.json, TD-TC-045617.step3.totals.json<br>TC-045640 → TD-TC-045640.step1.purchase.json, TD-TC-045640.step2.reversal.json<br>TC-045641 → TD-TC-045641.step1.purchase.json, TD-TC-045641.step2.timeout-reversal.json<br>TC-045642 → TD-TC-045642.step1.purchase.json, TD-TC-045642.step2.timeout-reversal.json, TD-TC-045642.step3.timeout-reversal.json<br>TC-045644 → TD-TC-045644.step1.purchase.json, TD-TC-045644.step2.timeout-reversal.json<br>TC-045645 → TD-TC-045645.step1.purchase.json, TD-TC-045645.step2.timeout-reversal.json<br>TC-045646 → TD-TC-045646.step1.purchase.json, TD-TC-045646.step2.timeout-reversal.json, TD-TC-045646.step3.timeout-reversal.json, TD-TC-045646.step4.timeout-reversal.json<br>TC-045647 → TD-TC-045647.step1.purchase.json, TD-TC-045647.step2.reversal.json, TD-TC-045647.step3.totals.json<br>TC-045670 → TD-TC-045670.step1.purchase.json, TD-TC-045670.step2.reversal.json<br>TC-045671 → TD-TC-045671.step1.purchase.json, TD-TC-045671.step2.timeout-reversal.json<br>TC-045672 → TD-TC-045672.step1.purchase.json, TD-TC-045672.step2.timeout-reversal.json, TD-TC-045672.step3.timeout-reversal.json<br>TC-045674 → TD-TC-045674.step1.purchase.json, TD-TC-045674.step2.timeout-reversal.json<br>TC-045675 → TD-TC-045675.step1.purchase.json, TD-TC-045675.step2.timeout-reversal.json<br>TC-045676 → TD-TC-045676.step1.purchase.json, TD-TC-045676.step2.timeout-reversal.json, TD-TC-045676.step3.timeout-reversal.json, TD-TC-045676.step4.timeout-reversal.json<br>TC-045677 → TD-TC-045677.step1.purchase.json, TD-TC-045677.step2.reversal.json, TD-TC-045677.step3.totals.json<br>TC-045698 → TD-TC-045698.step1.purchase.json, TD-TC-045698.step2.reversal.json<br>TC-045699 → TD-TC-045699.step1.purchase.json, TD-TC-045699.step2.timeout-reversal.json<br>TC-045700 → TD-TC-045700.step1.purchase.json, TD-TC-045700.step2.timeout-reversal.json, TD-TC-045700.step3.timeout-reversal.json<br>TC-045702 → TD-TC-045702.step1.purchase.json, TD-TC-045702.step2.timeout-reversal.json<br>TC-045703 → TD-TC-045703.step1.purchase.json, TD-TC-045703.step2.timeout-reversal.json<br>TC-045704 → TD-TC-045704.step1.purchase.json, TD-TC-045704.step2.timeout-reversal.json, TD-TC-045704.step3.timeout-reversal.json, TD-TC-045704.step4.timeout-reversal.json<br>TC-045705 → TD-TC-045705.step1.purchase.json, TD-TC-045705.step2.reversal.json, TD-TC-045705.step3.totals.json<br>TC-045730 → TD-TC-045730.step1.purchase.json, TD-TC-045730.step2.reversal.json<br>TC-045731 → TD-TC-045731.step1.purchase.json, TD-TC-045731.step2.timeout-reversal.json<br>TC-045732 → TD-TC-045732.step1.purchase.json, TD-TC-045732.step2.timeout-reversal.json, TD-TC-045732.step3.timeout-reversal.json<br>TC-045734 → TD-TC-045734.step1.purchase.json, TD-TC-045734.step2.timeout-reversal.json<br>TC-045735 → TD-TC-045735.step1.purchase.json, TD-TC-045735.step2.timeout-reversal.json<br>TC-045736 → TD-TC-045736.step1.purchase.json, TD-TC-045736.step2.timeout-reversal.json, TD-TC-045736.step3.timeout-reversal.json, TD-TC-045736.step4.timeout-reversal.json<br>TC-045737 → TD-TC-045737.step1.purchase.json, TD-TC-045737.step2.reversal.json, TD-TC-045737.step3.totals.json<br>TC-045742 → TD-TC-045742.step1.moto-purchase.json, TD-TC-045742.step2.moto-reversal.json<br>TC-045749 → TD-TC-045749.step1.moto-purchase.json, TD-TC-045749.step2.moto-reversal.json<br>TC-045750 → TD-TC-045750.step1.moto-purchase.json, TD-TC-045750.step2.timeout-reversal.json<br>TC-045751 → TD-TC-045751.step1.moto-purchase.json, TD-TC-045751.step2.moto-reversal.json, TD-TC-045751.step3.moto-reversal.json<br>TC-045752 → TD-TC-045752.step1.moto-purchase.json, TD-TC-045752.step2.timeout-reversal.json, TD-TC-045752.step3.timeout-reversal.json<br>TC-045753 → TD-TC-045753.step1.moto-purchase.json, TD-TC-045753.step2.timeout-reversal.json<br>TC-045754 → TD-TC-045754.step1.moto-purchase.json, TD-TC-045754.step2.moto-reversal.json, TD-TC-045754.step3.totals.json<br>TC-045764 → TD-TC-045764.step1.moto-purchase.json, TD-TC-045764.step2.moto-reversal.json<br>TC-045765 → TD-TC-045765.step1.moto-purchase.json, TD-TC-045765.step2.timeout-reversal.json<br>TC-045766 → TD-TC-045766.step1.moto-purchase.json, TD-TC-045766.step2.moto-reversal.json, TD-TC-045766.step3.moto-reversal.json<br>TC-045767 → TD-TC-045767.step1.moto-purchase.json, TD-TC-045767.step2.timeout-reversal.json, TD-TC-045767.step3.timeout-reversal.json<br>TC-045768 → TD-TC-045768.step1.moto-purchase.json, TD-TC-045768.step2.timeout-reversal.json<br>TC-045769 → TD-TC-045769.step1.moto-purchase.json, TD-TC-045769.step2.moto-reversal.json, TD-TC-045769.step3.totals.json<br>TC-045777 → TD-TC-045777.step1.auth-only.json, TD-TC-045777.step2.completion.json, TD-TC-045777.step3.reversal.json<br>TC-045778 → TD-TC-045778.step1.auth-only.json, TD-TC-045778.step2.completion.json, TD-TC-045778.step3.timeout-reversal.json<br>TC-045790 → TD-TC-045790.step1.auth-only.json, TD-TC-045790.step2.completion.json, TD-TC-045790.step3.reversal.json<br>TC-045791 → TD-TC-045791.step1.auth-only.json, TD-TC-045791.step2.completion.json, TD-TC-045791.step3.timeout-reversal.json<br>TC-045803 → TD-TC-045803.step1.auth-only.json, TD-TC-045803.step2.completion.json, TD-TC-045803.step3.reversal.json<br>TC-045804 → TD-TC-045804.step1.auth-only.json, TD-TC-045804.step2.completion.json, TD-TC-045804.step3.timeout-reversal.json<br>TC-045816 → TD-TC-045816.step1.auth-only.json, TD-TC-045816.step2.completion.json, TD-TC-045816.step3.reversal.json<br>TC-045817 → TD-TC-045817.step1.auth-only.json, TD-TC-045817.step2.completion.json, TD-TC-045817.step3.timeout-reversal.json<br>TC-045829 → TD-TC-045829.step1.auth-only.json, TD-TC-045829.step2.completion.json, TD-TC-045829.step3.reversal.json<br>TC-045830 → TD-TC-045830.step1.auth-only.json, TD-TC-045830.step2.completion.json, TD-TC-045830.step3.timeout-reversal.json<br>TC-045841 → TD-TC-045841.step1.auth-only.json, TD-TC-045841.step2.completion.json, TD-TC-045841.step3.reversal.json<br>TC-045842 → TD-TC-045842.step1.auth-only.json, TD-TC-045842.step2.completion.json, TD-TC-045842.step3.timeout-reversal.json<br>TC-045871 → TD-TC-045871.step1.return.json, TD-TC-045871.step2.void-return.json<br>TC-045872 → TD-TC-045872.json<br>TC-045873 → TD-TC-045873.step1.return.json, TD-TC-045873.step2.void-return.json<br>TC-045874 → TD-TC-045874.step1.return.json, TD-TC-045874.step2.void-return.json<br>TC-045875 → TD-TC-045875.step1.return.json, TD-TC-045875.step2.void-return.json<br>TC-045876 → TD-TC-045876.step1.return.json, TD-TC-045876.step2.void-return.json, TD-TC-045876.step3.void-return.json<br>TC-045877 → TD-TC-045877.step1.return.json, TD-TC-045877.step2.void-return.json, TD-TC-045877.step3.totals.json<br>TC-045878 → TD-TC-045878.step1.return.json, TD-TC-045878.step2.totals.json<br>TC-045881 → TD-TC-045881.json<br>TC-045882 → TD-TC-045882.step1.return.json, TD-TC-045882.step2.void-return.json<br>TC-045883 → TD-TC-045883.step1.return.json, TD-TC-045883.step2.void-return.json<br>TC-045884 → TD-TC-045884.step1.return.json, TD-TC-045884.step2.void-return.json<br>TC-045885 → TD-TC-045885.step1.return.json, TD-TC-045885.step2.void-return.json, TD-TC-045885.step3.void-return.json<br>TC-045886 → TD-TC-045886.step1.return.json, TD-TC-045886.step2.void-return.json, TD-TC-045886.step3.totals.json<br>TC-045887 → TD-TC-045887.step1.return.json, TD-TC-045887.step2.totals.json<br>TC-045890 → TD-TC-045890.json<br>TC-045891 → TD-TC-045891.step1.return.json, TD-TC-045891.step2.void-return.json<br>TC-045892 → TD-TC-045892.step1.return.json, TD-TC-045892.step2.void-return.json<br>TC-045893 → TD-TC-045893.step1.return.json, TD-TC-045893.step2.void-return.json<br>TC-045894 → TD-TC-045894.step1.return.json, TD-TC-045894.step2.void-return.json, TD-TC-045894.step3.void-return.json<br>TC-045895 → TD-TC-045895.step1.return.json, TD-TC-045895.step2.void-return.json, TD-TC-045895.step3.totals.json<br>TC-045896 → TD-TC-045896.step1.return.json, TD-TC-045896.step2.totals.json<br>TC-045899 → TD-TC-045899.json<br>TC-045900 → TD-TC-045900.step1.return.json, TD-TC-045900.step2.void-return.json<br>TC-045901 → TD-TC-045901.step1.return.json, TD-TC-045901.step2.void-return.json<br>TC-045902 → TD-TC-045902.step1.return.json, TD-TC-045902.step2.void-return.json<br>TC-045903 → TD-TC-045903.step1.return.json, TD-TC-045903.step2.void-return.json, TD-TC-045903.step3.void-return.json<br>TC-045904 → TD-TC-045904.step1.return.json, TD-TC-045904.step2.void-return.json, TD-TC-045904.step3.totals.json<br>TC-045905 → TD-TC-045905.step1.return.json, TD-TC-045905.step2.totals.json<br>TC-045908 → TD-TC-045908.json<br>TC-045909 → TD-TC-045909.step1.return.json, TD-TC-045909.step2.void-return.json<br>TC-045910 → TD-TC-045910.step1.return.json, TD-TC-045910.step2.void-return.json<br>TC-045911 → TD-TC-045911.step1.return.json, TD-TC-045911.step2.void-return.json<br>TC-045912 → TD-TC-045912.step1.return.json, TD-TC-045912.step2.void-return.json, TD-TC-045912.step3.void-return.json<br>TC-045913 → TD-TC-045913.step1.return.json, TD-TC-045913.step2.void-return.json, TD-TC-045913.step3.totals.json<br>TC-045914 → TD-TC-045914.step1.return.json, TD-TC-045914.step2.totals.json<br>TC-045916 → TD-TC-045916.json<br>TC-045917 → TD-TC-045917.step1.return.json, TD-TC-045917.step2.void-return.json<br>TC-045918 → TD-TC-045918.step1.return.json, TD-TC-045918.step2.void-return.json<br>TC-045919 → TD-TC-045919.step1.return.json, TD-TC-045919.step2.void-return.json<br>TC-045920 → TD-TC-045920.step1.return.json, TD-TC-045920.step2.void-return.json, TD-TC-045920.step3.void-return.json<br>TC-045921 → TD-TC-045921.step1.return.json, TD-TC-045921.step2.void-return.json, TD-TC-045921.step3.totals.json<br>TC-045922 → TD-TC-045922.step1.return.json, TD-TC-045922.step2.totals.json<br>TC-045925 → TD-TC-045925.json<br>TC-045926 → TD-TC-045926.step1.account-verification.json, TD-TC-045926.step2.totals.json<br>TC-045929 → TD-TC-045929.json<br>TC-045930 → TD-TC-045930.step1.account-verification.json, TD-TC-045930.step2.totals.json<br>TC-045933 → TD-TC-045933.json<br>TC-045934 → TD-TC-045934.step1.account-verification.json, TD-TC-045934.step2.totals.json<br>TC-045937 → TD-TC-045937.json<br>TC-045938 → TD-TC-045938.step1.account-verification.json, TD-TC-045938.step2.totals.json<br>TC-045941 → TD-TC-045941.json<br>TC-045942 → TD-TC-045942.step1.account-verification.json, TD-TC-045942.step2.totals.json<br>TC-045944 → TD-TC-045944.json<br>TC-045945 → TD-TC-045945.step1.account-verification.json, TD-TC-045945.step2.totals.json<br>TC-045954 → TD-TC-045954.step1.purchase.json, TD-TC-045954.step2.reversal.json, TD-TC-045954.step3.reversal.json<br>TC-045957 → TD-TC-045957.step1.purchase.json, TD-TC-045957.step2.reversal.json, TD-TC-045957.step3.reversal.json<br>TC-045960 → TD-TC-045960.step1.purchase.json, TD-TC-045960.step2.reversal.json, TD-TC-045960.step3.reversal.json<br>TC-045963 → TD-TC-045963.step1.purchase.json, TD-TC-045963.step2.reversal.json, TD-TC-045963.step3.reversal.json<br>TC-045966 → TD-TC-045966.step1.purchase.json, TD-TC-045966.step2.reversal.json, TD-TC-045966.step3.reversal.json<br>TC-045978 → TD-TC-045978.json<br>TC-045979 → TD-TC-045979.json<br>TC-045980 → TD-TC-045980.json<br>TC-045981 → TD-TC-045981.json<br>TC-045982 → TD-TC-045982.json<br>TC-045990 → TD-TC-045990.json<br>TC-045996 → TD-TC-045996.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-045559.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/sinclair_proprietary/Sinclair_Proprietary_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045578** (BR82_TS1_TC18)<br>**Name:** *"BUYPASS ATL105 Sinclair Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-045578.step1.purchase.json`, `TD-TC-045578.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-045578.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5567125936249886`**<br>• **Card Discretionary Block Data** = **`32041019161319020510`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`455781`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-045578.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5567125936249886`**<br>• **Card Discretionary Block Data** = **`3204`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`455781`**<br>• **Approval Number** = **`CNVRLT`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 18](<../../../../30_11_11_full_run/sinclair_proprietary/test_cases/test_cases.jsonl#L18>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-045560 → TD-TC-045560.json<br>TC-045566 → TD-TC-045566.json<br>TC-045574 → TD-TC-045574.json<br>TC-045592 → TD-TC-045592.json<br>TC-045598 → TD-TC-045598.json<br>TC-045606 → TD-TC-045606.json<br>TC-045622 → TD-TC-045622.json<br>TC-045628 → TD-TC-045628.json<br>TC-045636 → TD-TC-045636.json<br>TC-045652 → TD-TC-045652.json<br>TC-045658 → TD-TC-045658.json<br>TC-045666 → TD-TC-045666.json<br>TC-045682 → TD-TC-045682.json<br>TC-045688 → TD-TC-045688.json<br>TC-045696 → TD-TC-045696.json<br>TC-045712 → TD-TC-045712.json<br>TC-045718 → TD-TC-045718.json<br>TC-045726 → TD-TC-045726.json<br>TC-045983 → TD-TC-045983.json<br>TC-045984 → TD-TC-045984.json<br>TC-045985 → TD-TC-045985.json<br>TC-045986 → TD-TC-045986.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)<br>`Q-03`

</td>
<td align="left" valign="top">

**ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/sinclair_proprietary/Sinclair_Proprietary_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045560** (BR82_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Sinclair Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-045560.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5568053757441102`**<br>• **Card Discretionary Block Data** = **`32121011972458389110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`455601`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/sinclair_proprietary/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-045682`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of response Table 034 (I-049/18).**<br><br>Worklist main A7 (30-11): opened TD-TC-045682/045683/045684.json; the rule is about data returned in the response, which a request cannot certify.<br><br>**Action:** Table 034 returned only for Visa Fleet EMV 2.0 / MC Enhanced Fleet with I-049/18 = 2/3<br><br>**Recorded review:** `0e49af9d`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/sinclair_proprietary/Sinclair_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045682** (BR82_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Sinclair Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-045682.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `response Table 034 (I-049/18)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C, no I-049/18` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): opened TD-TC-045682/045683/045684.json; the rule is about data returned in the response, which a request cannot certify. ⚠️<br><br>**Step 4: Action.** Table 034 returned only for Visa Fleet EMV 2.0 / MC Enhanced Fleet with I-049/18 = 2/3

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-045682`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of response Table 038 (I-049/22).**<br><br>Worklist main A8 (30-11): opened TD-TC-045682/045683/045684.json; response-side rule, cannot be certified from the request.<br><br>**Action:** Table 038 returned only for MasterCard/Maestro with I-049/22 = Y<br><br>**Recorded review:** `e6927ae0`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/sinclair_proprietary/Sinclair_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045682** (BR82_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Sinclair Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-045682.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `response Table 038 (I-049/22)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C, no I-049/22` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): opened TD-TC-045682/045683/045684.json; response-side rule, cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 038 returned only for MasterCard/Maestro with I-049/22 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-045682`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of response Table 039 (I-049/26).**<br><br>Worklist main A9 (30-11): opened TD-TC-045682/045683/045684.json; response-side rule, cannot be certified from the request.<br><br>**Action:** Table 039 returned only when request had I-049/26<br><br>**Recorded review:** `54bf9a57`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/sinclair_proprietary/Sinclair_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045682** (BR82_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Sinclair Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-045682.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `response Table 039 (I-049/26)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C, no I-049/26` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): opened TD-TC-045682/045683/045684.json; response-side rule, cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 039 returned only when request had I-049/26

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-045682`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of response Table 044 (I-049/25).**<br><br>Worklist main A10 (30-11): opened TD-TC-045682/045683/045684.json; response-side rule, cannot be certified from the request.<br><br>**Action:** Table 044 echoed only if I-049/25 = Y<br><br>**Recorded review:** `80119ad8`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/sinclair_proprietary/Sinclair_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045682** (BR82_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Sinclair Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-045682.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `response Table 044 (I-049/25)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C, no I-049/25` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): opened TD-TC-045682/045683/045684.json; response-side rule, cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 044 echoed only if I-049/25 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-045682`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of response Table 045 (I-049/27).**<br><br>Worklist main A11 (30-11): opened TD-TC-045682/045683/045684.json; response-side rule, cannot be certified from the request.<br><br>**Action:** Table 045 returned only if I-049/27 = Y<br><br>**Recorded review:** `58f7f0cc`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/sinclair_proprietary/Sinclair_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045682** (BR82_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Sinclair Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-045682.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `response Table 045 (I-049/27)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C, no I-049/27` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): opened TD-TC-045682/045683/045684.json; response-side rule, cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 045 returned only if I-049/27 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-045682`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of response Table 046 (I-049/28).**<br><br>Worklist main A12 (30-11): opened TD-TC-045682/045683/045684.json; response-side rule, cannot be certified from the request.<br><br>**Action:** Table 046 returned only if I-049/28 = Y<br><br>**Recorded review:** `e1ff4e7b`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/sinclair_proprietary/Sinclair_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045682** (BR82_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Sinclair Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-045682.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `response Table 046 (I-049/28)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C, no I-049/28` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): opened TD-TC-045682/045683/045684.json; response-side rule, cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 046 returned only if I-049/28 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-045682`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of response Table 047 (I-049/30).**<br><br>Worklist main A13 (30-11): opened TD-TC-045682/045683/045684.json; response-side rule, cannot be certified from the request.<br><br>**Action:** Table 047 returned only for Visa with I-049/30<br><br>**Recorded review:** `7ff2d8b5`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/sinclair_proprietary/Sinclair_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045682** (BR82_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Sinclair Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-045682.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `response Table 047 (I-049/30)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C, no I-049/30; card not Visa` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): opened TD-TC-045682/045683/045684.json; response-side rule, cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 047 returned only for Visa with I-049/30

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-045851`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C6 (30-11): opened TD-TC-045851 step1/step2; the test itself flags that the spec does not state this completion code (SME_QUESTION), so BUYPASS must confirm 6 vs 0.<br><br>**Action:** Transaction Type of a Mail/Phone completion to confirm<br><br>**Recorded review:** `ef280668`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/sinclair_proprietary/Sinclair_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045851** (BR82_TS15_TC2)<br>**Name:** *"BUYPASS ATL105 Sinclair Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Authorization Only → Mail/Phone Purchase with Sequence Number not matching the original → declined<br>**File:** `TD-TC-045851.step1.moto-auth-only.json`, `TD-TC-045851.step2.completion.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `6050 after Mail/Phone Authorization Only (B050)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TD-TC-045851 step1/step2; the test itself flags that the spec does not state this completion code (SME_QUESTION), so BUYPASS must confirm 6 vs 0. ⚠️<br><br>**Step 4: Action.** Transaction Type of a Mail/Phone completion to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-045559`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened TC-045559; the reversal step accepts several codes without a stated host setup - precedent C-04: NEEDS_SME.<br><br>**Action:** one expected Response Code<br><br>**Recorded review:** `00544e3d`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/sinclair_proprietary/Sinclair_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045559** (BR82_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Sinclair Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-045559.step1.purchase.json`, `TD-TC-045559.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code (step 2)`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC-045559; the reversal step accepts several codes without a stated host setup - precedent C-04: NEEDS_SME. ⚠️<br><br>**Step 4: Action.** one expected Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-045682`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TD-TC-045682.json; no compendium rule fixes the expiry format for entry mode 10 (ELEM-A-RULE-036 covers manually keyed cards), so it stays an SME point.<br><br>**Action:** expiry format for stored credentials to confirm<br><br>**Recorded review:** `fd4bdf7c`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/sinclair_proprietary/Sinclair_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045682** (BR82_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Sinclair Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-045682.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `0628 with T005 101` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TD-TC-045682.json; no compendium rule fixes the expiry format for entry mode 10 (ELEM-A-RULE-036 covers manually keyed cards), so it stays an SME point. ⚠️<br><br>**Step 4: Action.** expiry format for stored credentials to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-045781`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C9 (30-11): opened TD-TC-045781 steps 1-3; CODE-RULE-053 excludes AO from the grand total but does not say whether a completed AO remains in its bucket, so BUYPASS must confirm.<br><br>**Action:** whether an AO bucket is sent after the authorization is completed<br><br>**Recorded review:** `6a7f567c`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/sinclair_proprietary/Sinclair_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045781** (BR82_TS9_TC10)<br>**Name:** *"BUYPASS ATL105 Sinclair Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-045781.step1.auth-only.json`, `TD-TC-045781.step2.completion.json`, `TD-TC-045781.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 3 Segment 105 → AO bucket`<br><br>**Step 2: What the test data sends / setup.** `only PR bucket sent after Authorization Only + completion` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TD-TC-045781 steps 1-3; CODE-RULE-053 excludes AO from the grand total but does not say whether a completed AO remains in its bucket, so BUYPASS must confirm. ⚠️<br><br>**Step 4: Action.** whether an AO bucket is sent after the authorization is completed

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-045878`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C10 (30-11): opened TD-TC-045878 step1/step2 and sidecar; the return makes the net amount negative and ATL105 states no sign for totals amounts, so BUYPASS must confirm.<br><br>**Action:** representation of a negative net after a Merchandise Return<br><br>**Recorded review:** `d195635c`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/sinclair_proprietary/Sinclair_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045878** (BR82_TS17_TC8)<br>**Name:** *"BUYPASS ATL105 Sinclair Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-045878.step1.return.json`, `TD-TC-045878.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Segment 105 totals`<br><br>**Step 2: What the test data sends / setup.** `PR count 00001, amount 00000000, grand total 00000000 (declared stand-ins)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): opened TD-TC-045878 step1/step2 and sidecar; the return makes the net amount negative and ATL105 states no sign for totals amounts, so BUYPASS must confirm. ⚠️<br><br>**Step 4: Action.** representation of a negative net after a Merchandise Return

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**30 TCs** (Main)<br>TC-045573 → TD-TC-045573.step1.purchase.json, TD-TC-045573.step2.timeout-reversal.json<br>TC-045603 → TD-TC-045603.step1.purchase.json, TD-TC-045603.step2.reversal.json<br>TC-045605 → TD-TC-045605.step1.purchase.json, TD-TC-045605.step2.timeout-reversal.json<br>TC-045633 → TD-TC-045633.step1.purchase.json, TD-TC-045633.step2.reversal.json<br>TC-045635 → TD-TC-045635.step1.purchase.json, TD-TC-045635.step2.timeout-reversal.json<br>TC-045663 → TD-TC-045663.step1.purchase.json, TD-TC-045663.step2.reversal.json<br>TC-045665 → TD-TC-045665.step1.purchase.json, TD-TC-045665.step2.timeout-reversal.json<br>TC-045693 → TD-TC-045693.step1.purchase.json, TD-TC-045693.step2.reversal.json<br>TC-045695 → TD-TC-045695.step1.purchase.json, TD-TC-045695.step2.timeout-reversal.json<br>TC-045723 → TD-TC-045723.step1.purchase.json, TD-TC-045723.step2.reversal.json<br>TC-045725 → TD-TC-045725.step1.purchase.json, TD-TC-045725.step2.timeout-reversal.json<br>TC-045745 → TD-TC-045745.step1.moto-purchase.json, TD-TC-045745.step2.moto-reversal.json<br>TC-045747 → TD-TC-045747.step1.moto-purchase.json, TD-TC-045747.step2.timeout-reversal.json<br>TC-045760 → TD-TC-045760.step1.moto-purchase.json, TD-TC-045760.step2.moto-reversal.json<br>TC-045762 → TD-TC-045762.step1.moto-purchase.json, TD-TC-045762.step2.timeout-reversal.json<br>TC-045775 → TD-TC-045775.step1.auth-only.json, TD-TC-045775.step2.completion.json<br>TC-045788 → TD-TC-045788.step1.auth-only.json, TD-TC-045788.step2.completion.json<br>TC-045801 → TD-TC-045801.step1.auth-only.json, TD-TC-045801.step2.completion.json<br>TC-045814 → TD-TC-045814.step1.auth-only.json, TD-TC-045814.step2.completion.json<br>TC-045827 → TD-TC-045827.step1.auth-only.json, TD-TC-045827.step2.completion.json<br>TC-045839 → TD-TC-045839.step1.auth-only.json, TD-TC-045839.step2.completion.json<br>TC-045852 → TD-TC-045852.step1.moto-auth-only.json, TD-TC-045852.step2.completion.json<br>TC-045865 → TD-TC-045865.step1.moto-auth-only.json, TD-TC-045865.step2.completion.json<br>TC-045874 → TD-TC-045874.step1.return.json, TD-TC-045874.step2.void-return.json<br>TC-045883 → TD-TC-045883.step1.return.json, TD-TC-045883.step2.void-return.json<br>TC-045892 → TD-TC-045892.step1.return.json, TD-TC-045892.step2.void-return.json<br>TC-045901 → TD-TC-045901.step1.return.json, TD-TC-045901.step2.void-return.json<br>TC-045910 → TD-TC-045910.step1.return.json, TD-TC-045910.step2.void-return.json<br>TC-045918 → TD-TC-045918.step1.return.json, TD-TC-045918.step2.void-return.json<br>TC-045984 → TD-TC-045984.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/sinclair_proprietary/Sinclair_Proprietary_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045573** (BR82_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 Sinclair Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-045573.step1.purchase.json`, `TD-TC-045573.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-045573.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-045571`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C5 (30-11): opened TD-TC-045571 step1/step2; the different Terminal Identifier is the deliberate negative value and a generated environment value (part D ba_dev_filter C-07), not a test data defect.<br><br>**Conclusion:** a different terminal for the negative test<br><br>**Recorded review:** `d31e79a4`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/sinclair_proprietary/Sinclair_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045571** (BR82_TS1_TC12)<br>**Name:** *"BUYPASS ATL105 Sinclair Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-045571.step1.purchase.json`, `TD-TC-045571.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1 JX41894821001)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TD-TC-045571 step1/step2; the different Terminal Identifier is the deliberate negative value and a generated environment value (part D ba_dev_filter C-07), not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** a different terminal for the negative test

</td>
</tr>
</tbody>
</table>
