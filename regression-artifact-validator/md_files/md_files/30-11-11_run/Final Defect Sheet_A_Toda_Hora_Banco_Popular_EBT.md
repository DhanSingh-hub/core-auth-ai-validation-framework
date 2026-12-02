# Run Set 30-11-2026: Defect Sheet (A Toda Hora Banco Popular EBT, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/a_toda_hora_banco_popular_ebt/test_cases/test_cases.jsonl>) (365 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/a_toda_hora_banco_popular_ebt/test_data>) (589 files)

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

**Main:** `atl105-full-generated-5458f00384`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `a_toda_hora_banco_popular_ebt:main:20261130-221454-1c46c7` (status `finalized`)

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

**Main:** [A_Toda_Hora_Banco_Popular_EBT_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Demo_Sheet.md>) · easy-read: [A_Toda_Hora_Banco_Popular_EBT_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Sheet_Easy_Read.md>)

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

9-12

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

13-38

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

39-42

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (25 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

13-38

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (4 results)

</td>
<td align="left" valign="top">

39-42

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

18 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 4 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `a_toda_hora_banco_popular_ebt@20261130-221454-1c46c7`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**53 TCs** (Main)<br>TC-027877 → TD-TC-027877.step1.purchase.json, TD-TC-027877.step2.reversal.json<br>TC-027878 → TD-TC-027878.step1.purchase.json, TD-TC-027878.step2.reversal.json<br>TC-027879 → TD-TC-027879.step1.purchase.json, TD-TC-027879.step2.timeout-reversal.json<br>TC-027880 → TD-TC-027880.step1.purchase.json, TD-TC-027880.step2.timeout-reversal.json<br>TC-027885 → TD-TC-027885.step1.purchase.json, TD-TC-027885.step2.reversal.json<br>TC-027886 → TD-TC-027886.step1.purchase.json, TD-TC-027886.step2.timeout-reversal.json<br>TC-027887 → TD-TC-027887.step1.purchase.json, TD-TC-027887.step2.timeout-reversal.json, TD-TC-027887.step3.timeout-reversal.json<br>TC-027888 → TD-TC-027888.step1.purchase.json, TD-TC-027888.step2.timeout-reversal.json<br>TC-027889 → TD-TC-027889.step1.purchase.json, TD-TC-027889.step2.timeout-reversal.json<br>TC-027890 → TD-TC-027890.step1.purchase.json, TD-TC-027890.step2.timeout-reversal.json<br>TC-027891 → TD-TC-027891.step1.purchase.json, TD-TC-027891.step2.timeout-reversal.json, TD-TC-027891.step3.timeout-reversal.json, TD-TC-027891.step4.timeout-reversal.json<br>TC-027892 → TD-TC-027892.step1.purchase.json, TD-TC-027892.step2.reversal.json, TD-TC-027892.step3.totals.json<br>TC-027910 → TD-TC-027910.step1.purchase.json, TD-TC-027910.step2.reversal.json<br>TC-027911 → TD-TC-027911.step1.purchase.json, TD-TC-027911.step2.reversal.json<br>TC-027912 → TD-TC-027912.step1.purchase.json, TD-TC-027912.step2.timeout-reversal.json<br>TC-027913 → TD-TC-027913.step1.purchase.json, TD-TC-027913.step2.timeout-reversal.json<br>TC-027918 → TD-TC-027918.step1.purchase.json, TD-TC-027918.step2.reversal.json<br>TC-027919 → TD-TC-027919.step1.purchase.json, TD-TC-027919.step2.timeout-reversal.json<br>TC-027920 → TD-TC-027920.step1.purchase.json, TD-TC-027920.step2.timeout-reversal.json, TD-TC-027920.step3.timeout-reversal.json<br>TC-027921 → TD-TC-027921.step1.purchase.json, TD-TC-027921.step2.timeout-reversal.json<br>TC-027922 → TD-TC-027922.step1.purchase.json, TD-TC-027922.step2.timeout-reversal.json<br>TC-027923 → TD-TC-027923.step1.purchase.json, TD-TC-027923.step2.timeout-reversal.json<br>TC-027924 → TD-TC-027924.step1.purchase.json, TD-TC-027924.step2.timeout-reversal.json, TD-TC-027924.step3.timeout-reversal.json, TD-TC-027924.step4.timeout-reversal.json<br>TC-027925 → TD-TC-027925.step1.purchase.json, TD-TC-027925.step2.reversal.json, TD-TC-027925.step3.totals.json<br>TC-027943 → TD-TC-027943.step1.purchase.json, TD-TC-027943.step2.reversal.json<br>TC-027944 → TD-TC-027944.step1.purchase.json, TD-TC-027944.step2.reversal.json<br>TC-027945 → TD-TC-027945.step1.purchase.json, TD-TC-027945.step2.timeout-reversal.json<br>TC-027946 → TD-TC-027946.step1.purchase.json, TD-TC-027946.step2.timeout-reversal.json<br>TC-027950 → TD-TC-027950.step1.purchase.json, TD-TC-027950.step2.reversal.json<br>TC-027951 → TD-TC-027951.step1.purchase.json, TD-TC-027951.step2.timeout-reversal.json<br>TC-027952 → TD-TC-027952.step1.purchase.json, TD-TC-027952.step2.timeout-reversal.json, TD-TC-027952.step3.timeout-reversal.json<br>TC-027953 → TD-TC-027953.step1.purchase.json, TD-TC-027953.step2.timeout-reversal.json<br>TC-027954 → TD-TC-027954.step1.purchase.json, TD-TC-027954.step2.timeout-reversal.json<br>TC-027955 → TD-TC-027955.step1.purchase.json, TD-TC-027955.step2.timeout-reversal.json<br>TC-027956 → TD-TC-027956.step1.purchase.json, TD-TC-027956.step2.timeout-reversal.json, TD-TC-027956.step3.timeout-reversal.json, TD-TC-027956.step4.timeout-reversal.json<br>TC-027957 → TD-TC-027957.step1.purchase.json, TD-TC-027957.step2.reversal.json, TD-TC-027957.step3.totals.json<br>TC-028034 → TD-TC-028034.step1.return.json, TD-TC-028034.step2.void-return.json<br>TC-028035 → TD-TC-028035.step1.return.json, TD-TC-028035.step2.void-return.json<br>TC-028036 → TD-TC-028036.step1.return.json, TD-TC-028036.step2.void-return.json<br>TC-028037 → TD-TC-028037.step1.return.json, TD-TC-028037.step2.void-return.json, TD-TC-028037.step3.void-return.json<br>TC-028038 → TD-TC-028038.step1.return.json, TD-TC-028038.step2.void-return.json, TD-TC-028038.step3.totals.json<br>TC-028042 → TD-TC-028042.step1.return.json, TD-TC-028042.step2.void-return.json<br>TC-028043 → TD-TC-028043.step1.return.json, TD-TC-028043.step2.void-return.json<br>TC-028044 → TD-TC-028044.step1.return.json, TD-TC-028044.step2.void-return.json<br>TC-028045 → TD-TC-028045.step1.return.json, TD-TC-028045.step2.void-return.json, TD-TC-028045.step3.void-return.json<br>TC-028046 → TD-TC-028046.step1.return.json, TD-TC-028046.step2.void-return.json, TD-TC-028046.step3.totals.json<br>TC-028050 → TD-TC-028050.step1.return.json, TD-TC-028050.step2.void-return.json<br>TC-028051 → TD-TC-028051.step1.return.json, TD-TC-028051.step2.void-return.json<br>TC-028052 → TD-TC-028052.step1.return.json, TD-TC-028052.step2.void-return.json<br>TC-028053 → TD-TC-028053.step1.return.json, TD-TC-028053.step2.void-return.json, TD-TC-028053.step3.void-return.json<br>TC-028054 → TD-TC-028054.step1.return.json, TD-TC-028054.step2.void-return.json, TD-TC-028054.step3.totals.json<br>TC-028109 → TD-TC-028109.step1.purchase.json, TD-TC-028109.step2.reversal.json, TD-TC-028109.step3.reversal.json<br>TC-028111 → TD-TC-028111.step1.purchase.json, TD-TC-028111.step2.reversal.json, TD-TC-028111.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-027877.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0929' (September 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2909'; the file repeats '0929', which read as YYMM is month '29' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 2909<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027877** (BR38_TS5_TC10)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-027877.step1.purchase.json`, `TD-TC-027877.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-027877.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`108`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5564518115244285`**<br>• **Card Discretionary Block Data** = **`0929`**<br>• **Encrypted PIN Block Data** = **`B3F32F84E7D10BF33131AD8EC1E03C76B710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`278771`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-027877.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5564518115244285`**<br>• **Card Discretionary Block Data** = **`0929`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`IT0EGW`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-027877.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0929' (September 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2909'; the file repeats '0929', which read as YYMM is month '29' - not a valid month. ❌<br>• **Actual** = `0929` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `2909` - the expiry as YYMM (the original's MMYY `0929` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 2909<br><br>**Check by hand:** step 2, [TD-TC-027877.step2.reversal.json line 15](<../../../../30_11_11_full_run/a_toda_hora_banco_popular_ebt/test_data/TD-TC-027877.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**87 TCs** (Main)<br>TC-027733 → TD-TC-027733.step1.purchase.json, TD-TC-027733.step2.reversal.json<br>TC-027734 → TD-TC-027734.step1.purchase.json, TD-TC-027734.step2.timeout-reversal.json<br>TC-027735 → TD-TC-027735.step1.purchase.json, TD-TC-027735.step2.timeout-reversal.json<br>TC-027742 → TD-TC-027742.step1.purchase.json, TD-TC-027742.step2.timeout-reversal.json, TD-TC-027742.step3.timeout-reversal.json<br>TC-027743 → TD-TC-027743.step1.purchase.json, TD-TC-027743.step2.timeout-reversal.json<br>TC-027769 → TD-TC-027769.step1.purchase.json, TD-TC-027769.step2.reversal.json<br>TC-027770 → TD-TC-027770.step1.purchase.json, TD-TC-027770.step2.reversal.json<br>TC-027771 → TD-TC-027771.step1.purchase.json, TD-TC-027771.step2.timeout-reversal.json<br>TC-027772 → TD-TC-027772.step1.purchase.json, TD-TC-027772.step2.timeout-reversal.json<br>TC-027780 → TD-TC-027780.step1.purchase.json, TD-TC-027780.step2.timeout-reversal.json, TD-TC-027780.step3.timeout-reversal.json<br>TC-027781 → TD-TC-027781.step1.purchase.json, TD-TC-027781.step2.timeout-reversal.json<br>TC-027805 → TD-TC-027805.step1.purchase.json, TD-TC-027805.step2.reversal.json<br>TC-027806 → TD-TC-027806.step1.purchase.json, TD-TC-027806.step2.reversal.json<br>TC-027807 → TD-TC-027807.step1.purchase.json, TD-TC-027807.step2.timeout-reversal.json<br>TC-027808 → TD-TC-027808.step1.purchase.json, TD-TC-027808.step2.timeout-reversal.json<br>TC-027815 → TD-TC-027815.step1.purchase.json, TD-TC-027815.step2.timeout-reversal.json, TD-TC-027815.step3.timeout-reversal.json<br>TC-027816 → TD-TC-027816.step1.purchase.json, TD-TC-027816.step2.timeout-reversal.json<br>TC-027830 → TD-TC-027830.json<br>TC-027844 → TD-TC-027844.step1.purchase.json, TD-TC-027844.step2.reversal.json<br>TC-027845 → TD-TC-027845.step1.purchase.json, TD-TC-027845.step2.reversal.json<br>TC-027846 → TD-TC-027846.step1.purchase.json, TD-TC-027846.step2.timeout-reversal.json<br>TC-027847 → TD-TC-027847.step1.purchase.json, TD-TC-027847.step2.timeout-reversal.json<br>TC-027854 → TD-TC-027854.step1.purchase.json, TD-TC-027854.step2.timeout-reversal.json, TD-TC-027854.step3.timeout-reversal.json<br>TC-027855 → TD-TC-027855.step1.purchase.json, TD-TC-027855.step2.timeout-reversal.json<br>TC-027877 → TD-TC-027877.step1.purchase.json, TD-TC-027877.step2.reversal.json<br>TC-027878 → TD-TC-027878.step1.purchase.json, TD-TC-027878.step2.reversal.json<br>TC-027879 → TD-TC-027879.step1.purchase.json, TD-TC-027879.step2.timeout-reversal.json<br>TC-027880 → TD-TC-027880.step1.purchase.json, TD-TC-027880.step2.timeout-reversal.json<br>TC-027887 → TD-TC-027887.step1.purchase.json, TD-TC-027887.step2.timeout-reversal.json, TD-TC-027887.step3.timeout-reversal.json<br>TC-027888 → TD-TC-027888.step1.purchase.json, TD-TC-027888.step2.timeout-reversal.json<br>TC-027910 → TD-TC-027910.step1.purchase.json, TD-TC-027910.step2.reversal.json<br>TC-027911 → TD-TC-027911.step1.purchase.json, TD-TC-027911.step2.reversal.json<br>TC-027912 → TD-TC-027912.step1.purchase.json, TD-TC-027912.step2.timeout-reversal.json<br>TC-027913 → TD-TC-027913.step1.purchase.json, TD-TC-027913.step2.timeout-reversal.json<br>TC-027920 → TD-TC-027920.step1.purchase.json, TD-TC-027920.step2.timeout-reversal.json, TD-TC-027920.step3.timeout-reversal.json<br>TC-027921 → TD-TC-027921.step1.purchase.json, TD-TC-027921.step2.timeout-reversal.json<br>TC-027943 → TD-TC-027943.step1.purchase.json, TD-TC-027943.step2.reversal.json<br>TC-027944 → TD-TC-027944.step1.purchase.json, TD-TC-027944.step2.reversal.json<br>TC-027945 → TD-TC-027945.step1.purchase.json, TD-TC-027945.step2.timeout-reversal.json<br>TC-027946 → TD-TC-027946.step1.purchase.json, TD-TC-027946.step2.timeout-reversal.json<br>TC-027952 → TD-TC-027952.step1.purchase.json, TD-TC-027952.step2.timeout-reversal.json, TD-TC-027952.step3.timeout-reversal.json<br>TC-027953 → TD-TC-027953.step1.purchase.json, TD-TC-027953.step2.timeout-reversal.json<br>TC-027976 → TD-TC-027976.step1.purchase.json, TD-TC-027976.step2.reversal.json<br>TC-027977 → TD-TC-027977.step1.purchase.json, TD-TC-027977.step2.reversal.json<br>TC-027978 → TD-TC-027978.step1.purchase.json, TD-TC-027978.step2.timeout-reversal.json<br>TC-027979 → TD-TC-027979.step1.purchase.json, TD-TC-027979.step2.timeout-reversal.json<br>TC-027986 → TD-TC-027986.step1.purchase.json, TD-TC-027986.step2.timeout-reversal.json, TD-TC-027986.step3.timeout-reversal.json<br>TC-027987 → TD-TC-027987.step1.purchase.json, TD-TC-027987.step2.timeout-reversal.json<br>TC-027999 → TD-TC-027999.step1.return.json, TD-TC-027999.step2.void-return.json<br>TC-028000 → TD-TC-028000.step1.return.json, TD-TC-028000.step2.void-return.json<br>TC-028002 → TD-TC-028002.step1.return.json, TD-TC-028002.step2.void-return.json, TD-TC-028002.step3.void-return.json<br>TC-028008 → TD-TC-028008.step1.return.json, TD-TC-028008.step2.void-return.json<br>TC-028009 → TD-TC-028009.step1.return.json, TD-TC-028009.step2.void-return.json<br>TC-028011 → TD-TC-028011.step1.return.json, TD-TC-028011.step2.void-return.json, TD-TC-028011.step3.void-return.json<br>TC-028018 → TD-TC-028018.step1.return.json, TD-TC-028018.step2.void-return.json<br>TC-028019 → TD-TC-028019.step1.return.json, TD-TC-028019.step2.void-return.json<br>TC-028021 → TD-TC-028021.step1.return.json, TD-TC-028021.step2.void-return.json, TD-TC-028021.step3.void-return.json<br>TC-028026 → TD-TC-028026.step1.return.json, TD-TC-028026.step2.void-return.json<br>TC-028027 → TD-TC-028027.step1.return.json, TD-TC-028027.step2.void-return.json<br>TC-028029 → TD-TC-028029.step1.return.json, TD-TC-028029.step2.void-return.json, TD-TC-028029.step3.void-return.json<br>TC-028034 → TD-TC-028034.step1.return.json, TD-TC-028034.step2.void-return.json<br>TC-028035 → TD-TC-028035.step1.return.json, TD-TC-028035.step2.void-return.json<br>TC-028037 → TD-TC-028037.step1.return.json, TD-TC-028037.step2.void-return.json, TD-TC-028037.step3.void-return.json<br>TC-028042 → TD-TC-028042.step1.return.json, TD-TC-028042.step2.void-return.json<br>TC-028043 → TD-TC-028043.step1.return.json, TD-TC-028043.step2.void-return.json<br>TC-028045 → TD-TC-028045.step1.return.json, TD-TC-028045.step2.void-return.json, TD-TC-028045.step3.void-return.json<br>TC-028050 → TD-TC-028050.step1.return.json, TD-TC-028050.step2.void-return.json<br>TC-028051 → TD-TC-028051.step1.return.json, TD-TC-028051.step2.void-return.json<br>TC-028053 → TD-TC-028053.step1.return.json, TD-TC-028053.step2.void-return.json, TD-TC-028053.step3.void-return.json<br>TC-028058 → TD-TC-028058.step1.return.json, TD-TC-028058.step2.void-return.json<br>TC-028059 → TD-TC-028059.step1.return.json, TD-TC-028059.step2.void-return.json<br>TC-028061 → TD-TC-028061.step1.return.json, TD-TC-028061.step2.void-return.json, TD-TC-028061.step3.void-return.json<br>TC-028099 → TD-TC-028099.step1.purchase.json, TD-TC-028099.step2.reversal.json, TD-TC-028099.step3.reversal.json<br>TC-028102 → TD-TC-028102.step1.purchase.json, TD-TC-028102.step2.reversal.json, TD-TC-028102.step3.reversal.json<br>TC-028105 → TD-TC-028105.step1.purchase.json, TD-TC-028105.step2.reversal.json, TD-TC-028105.step3.reversal.json<br>TC-028107 → TD-TC-028107.step1.purchase.json, TD-TC-028107.step2.reversal.json, TD-TC-028107.step3.reversal.json<br>TC-028109 → TD-TC-028109.step1.purchase.json, TD-TC-028109.step2.reversal.json, TD-TC-028109.step3.reversal.json<br>TC-028111 → TD-TC-028111.step1.purchase.json, TD-TC-028111.step2.reversal.json, TD-TC-028111.step3.reversal.json<br>TC-028113 → TD-TC-028113.step1.purchase.json, TD-TC-028113.step2.reversal.json, TD-TC-028113.step3.reversal.json<br>TC-028128 → TD-TC-028128.json<br>TC-028129 → TD-TC-028129.json<br>TC-028130 → TD-TC-028130.json<br>TC-028131 → TD-TC-028131.json<br>TC-028132 → TD-TC-028132.json<br>TC-028133 → TD-TC-028133.json<br>TC-028134 → TD-TC-028134.json<br>TC-028139 → TD-TC-028139.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0073' has Card Type '073', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-027732.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027733** (BR38_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-027733.step1.purchase.json`, `TD-TC-027733.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-027733.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073` ⚠️<br>• **Account Number** = **`5561091204796709`**<br>• **Card Discretionary Block Data** = **`27062018539200671710`**<br>• **Encrypted PIN Block Data** = **`5E7B955C98D7A75E04DC4FB1D72DDA1E5615`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`277331`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-027733.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5561091204796709`**<br>• **Card Discretionary Block Data** = **`2706`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`277331`**<br>• **Approval Number** = **`67RO73`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0073' has Card Type '073', not 020 (Credit). ⚠️<br>• **Actual** = `0073` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-027733.step1.purchase.json line 10](<../../../../30_11_11_full_run/a_toda_hora_banco_popular_ebt/test_data/TD-TC-027733.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**9 TCs** (Main)<br>TC-027943 → TD-TC-027943.step1.purchase.json, TD-TC-027943.step2.reversal.json<br>TC-027944 → TD-TC-027944.step1.purchase.json, TD-TC-027944.step2.reversal.json<br>TC-027945 → TD-TC-027945.step1.purchase.json, TD-TC-027945.step2.timeout-reversal.json<br>TC-027946 → TD-TC-027946.step1.purchase.json, TD-TC-027946.step2.timeout-reversal.json<br>TC-027952 → TD-TC-027952.step1.purchase.json, TD-TC-027952.step2.timeout-reversal.json, TD-TC-027952.step3.timeout-reversal.json<br>TC-027953 → TD-TC-027953.step1.purchase.json, TD-TC-027953.step2.timeout-reversal.json<br>TC-028050 → TD-TC-028050.step1.return.json, TD-TC-028050.step2.void-return.json<br>TC-028051 → TD-TC-028051.step1.return.json, TD-TC-028051.step2.void-return.json<br>TC-028053 → TD-TC-028053.step1.return.json, TD-TC-028053.step2.void-return.json, TD-TC-028053.step3.void-return.json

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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027943** (BR38_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-027943.step1.purchase.json`, `TD-TC-027943.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-027943.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`108`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560931168141478`**<br>• **Card Discretionary Block Data** = **`0928`**<br>• **Encrypted PIN Block Data** = **`18C8533CBFA19186436F991D394F24EE7A33`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`279431`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-027943.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5560931168141478`**<br>• **Card Discretionary Block Data** = **`0928`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`7HST3V`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-027943.step1.purchase.json line 27](<../../../../30_11_11_full_run/a_toda_hora_banco_popular_ebt/test_data/TD-TC-027943.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**7 TCs** (Main)<br>TC-028012 → TD-TC-028012.step1.return.json, TD-TC-028012.step2.void-return.json, TD-TC-028012.step3.totals.json<br>TC-028022 → TD-TC-028022.step1.return.json, TD-TC-028022.step2.void-return.json, TD-TC-028022.step3.totals.json<br>TC-028030 → TD-TC-028030.step1.return.json, TD-TC-028030.step2.void-return.json, TD-TC-028030.step3.totals.json<br>TC-028038 → TD-TC-028038.step1.return.json, TD-TC-028038.step2.void-return.json, TD-TC-028038.step3.totals.json<br>TC-028046 → TD-TC-028046.step1.return.json, TD-TC-028046.step2.void-return.json, TD-TC-028046.step3.totals.json<br>TC-028054 → TD-TC-028054.step1.return.json, TD-TC-028054.step2.void-return.json, TD-TC-028054.step3.totals.json<br>TC-028062 → TD-TC-028062.step1.return.json, TD-TC-028062.step2.void-return.json, TD-TC-028062.step3.totals.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>**What the checker reports:** Section 9.2 counts each approved transaction into its card bucket: step 1 return $15.00: count +1, amount -$15.00; step 2 void return $15.00: count -1, amount +$15.00. The EF bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-028003.<br><br>**Fix:** Leave out the EF bucket and send Grand Total 00000000<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028012** (BR38_TS10_TC6)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return → Void of a Merchandise Return → Totals Request<br>**File:** `TD-TC-028012.step1.return.json`, `TD-TC-028012.step2.void-return.json`, `TD-TC-028012.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-028012.step1.return.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `7` + `073`<br>• **Account Number** = **`5562374242970729`**<br>• **Card Discretionary Block Data** = **`28112011260710541110`**<br>• **Encrypted PIN Block Data** = **`3C29C1DCF219FBFC05F4BFA209EBC433E8B8`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`280121`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-028012.step2.void-return.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `U` + `073`<br>• **Account Number** = **`5562374242970729`**<br>• **Card Discretionary Block Data** = **`2811`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`280121`**<br>• **Approval Number** = **`HYZJT7`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-028012.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`2B4CUXYW`**<br>• **Software Version** = **`C8F272NQ`**<br>• **Firmware Version** = **`DSI4M90G`**<br>• **Sequence Number** = **`280122`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`EF  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`**<br><br>**The question.** Section 9.2 counts each approved transaction into its card bucket: step 1 return $15.00: count +1, amount -$15.00; step 2 void return $15.00: count -1, amount +$15.00. The EF bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. ⚠️<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ⚠️<br>• **Expected** = Leave out the EF bucket and send Grand Total 00000000<br><br>**Corrected version.** Leave out the EF bucket and send Grand Total 00000000<br><br>**Check by hand:** step 3, [TD-TC-028012.step3.totals.json line 5](<../../../../30_11_11_full_run/a_toda_hora_banco_popular_ebt/test_data/TD-TC-028012.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**274 TCs** (Main)<br>TC-027721 → TD-TC-027721.json<br>TC-027722 → TD-TC-027722.json<br>TC-027723 → TD-TC-027723.json<br>TC-027724 → TD-TC-027724.json<br>TC-027725 → TD-TC-027725.json<br>TC-027726 → TD-TC-027726.json<br>TC-027727 → TD-TC-027727.json<br>TC-027728 → TD-TC-027728.json<br>TC-027729 → TD-TC-027729.json<br>TC-027730 → TD-TC-027730.json<br>TC-027731 → TD-TC-027731.json<br>TC-027736 → TD-TC-027736.json<br>TC-027737 → TD-TC-027737.json<br>TC-027738 → TD-TC-027738.json<br>TC-027739 → TD-TC-027739.json<br>TC-027740 → TD-TC-027740.step1.purchase.json, TD-TC-027740.step2.reversal.json<br>TC-027741 → TD-TC-027741.step1.purchase.json, TD-TC-027741.step2.timeout-reversal.json<br>TC-027744 → TD-TC-027744.step1.purchase.json, TD-TC-027744.step2.timeout-reversal.json<br>TC-027745 → TD-TC-027745.step1.purchase.json, TD-TC-027745.step2.timeout-reversal.json<br>TC-027746 → TD-TC-027746.step1.purchase.json, TD-TC-027746.step2.timeout-reversal.json, TD-TC-027746.step3.timeout-reversal.json, TD-TC-027746.step4.timeout-reversal.json<br>TC-027747 → TD-TC-027747.step1.purchase.json, TD-TC-027747.step2.reversal.json, TD-TC-027747.step3.totals.json<br>TC-027748 → TD-TC-027748.step1.purchase.json, TD-TC-027748.step2.totals.json<br>TC-027749 → TD-TC-027749.json<br>TC-027750 → TD-TC-027750.json<br>TC-027751 → TD-TC-027751.json<br>TC-027752 → TD-TC-027752.json<br>TC-027753 → TD-TC-027753.json<br>TC-027754 → TD-TC-027754.json<br>TC-027756 → TD-TC-027756.json<br>TC-027757 → TD-TC-027757.json<br>TC-027758 → TD-TC-027758.json<br>TC-027759 → TD-TC-027759.json<br>TC-027760 → TD-TC-027760.json<br>TC-027761 → TD-TC-027761.json<br>TC-027762 → TD-TC-027762.json<br>TC-027763 → TD-TC-027763.json<br>TC-027764 → TD-TC-027764.json<br>TC-027765 → TD-TC-027765.json<br>TC-027766 → TD-TC-027766.json<br>TC-027767 → TD-TC-027767.json<br>TC-027768 → TD-TC-027768.json<br>TC-027773 → TD-TC-027773.json<br>TC-027774 → TD-TC-027774.json<br>TC-027775 → TD-TC-027775.json<br>TC-027776 → TD-TC-027776.json<br>TC-027777 → TD-TC-027777.json<br>TC-027778 → TD-TC-027778.step1.purchase.json, TD-TC-027778.step2.reversal.json<br>TC-027779 → TD-TC-027779.step1.purchase.json, TD-TC-027779.step2.timeout-reversal.json<br>TC-027782 → TD-TC-027782.step1.purchase.json, TD-TC-027782.step2.timeout-reversal.json<br>TC-027783 → TD-TC-027783.step1.purchase.json, TD-TC-027783.step2.timeout-reversal.json<br>TC-027784 → TD-TC-027784.step1.purchase.json, TD-TC-027784.step2.timeout-reversal.json, TD-TC-027784.step3.timeout-reversal.json, TD-TC-027784.step4.timeout-reversal.json<br>TC-027785 → TD-TC-027785.step1.purchase.json, TD-TC-027785.step2.reversal.json, TD-TC-027785.step3.totals.json<br>TC-027786 → TD-TC-027786.step1.purchase.json, TD-TC-027786.step2.totals.json<br>TC-027787 → TD-TC-027787.json<br>TC-027788 → TD-TC-027788.json<br>TC-027789 → TD-TC-027789.json<br>TC-027790 → TD-TC-027790.json<br>TC-027792 → TD-TC-027792.json<br>TC-027793 → TD-TC-027793.step1.purchase.json, TD-TC-027793.step2.reversal.json<br>TC-027794 → TD-TC-027794.json<br>TC-027796 → TD-TC-027796.json<br>TC-027797 → TD-TC-027797.json<br>TC-027798 → TD-TC-027798.json<br>TC-027799 → TD-TC-027799.json<br>TC-027801 → TD-TC-027801.json<br>TC-027802 → TD-TC-027802.json<br>TC-027803 → TD-TC-027803.json<br>TC-027804 → TD-TC-027804.json<br>TC-027809 → TD-TC-027809.json<br>TC-027811 → TD-TC-027811.json<br>TC-027812 → TD-TC-027812.json<br>TC-027813 → TD-TC-027813.step1.purchase.json, TD-TC-027813.step2.reversal.json<br>TC-027814 → TD-TC-027814.step1.purchase.json, TD-TC-027814.step2.timeout-reversal.json<br>TC-027817 → TD-TC-027817.step1.purchase.json, TD-TC-027817.step2.timeout-reversal.json<br>TC-027818 → TD-TC-027818.step1.purchase.json, TD-TC-027818.step2.timeout-reversal.json<br>TC-027819 → TD-TC-027819.step1.purchase.json, TD-TC-027819.step2.timeout-reversal.json, TD-TC-027819.step3.timeout-reversal.json, TD-TC-027819.step4.timeout-reversal.json<br>TC-027820 → TD-TC-027820.step1.purchase.json, TD-TC-027820.step2.reversal.json, TD-TC-027820.step3.totals.json<br>TC-027821 → TD-TC-027821.step1.purchase.json, TD-TC-027821.step2.totals.json<br>TC-027823 → TD-TC-027823.json<br>TC-027824 → TD-TC-027824.json<br>TC-027827 → TD-TC-027827.json<br>TC-027828 → TD-TC-027828.json<br>TC-027829 → TD-TC-027829.json<br>TC-027831 → TD-TC-027831.json<br>TC-027832 → TD-TC-027832.json<br>TC-027833 → TD-TC-027833.json<br>TC-027835 → TD-TC-027835.json<br>TC-027836 → TD-TC-027836.json<br>TC-027837 → TD-TC-027837.json<br>TC-027838 → TD-TC-027838.json<br>TC-027840 → TD-TC-027840.json<br>TC-027841 → TD-TC-027841.json<br>TC-027842 → TD-TC-027842.json<br>TC-027843 → TD-TC-027843.json<br>TC-027848 → TD-TC-027848.json<br>TC-027850 → TD-TC-027850.json<br>TC-027851 → TD-TC-027851.json<br>TC-027852 → TD-TC-027852.step1.purchase.json, TD-TC-027852.step2.reversal.json<br>TC-027853 → TD-TC-027853.step1.purchase.json, TD-TC-027853.step2.timeout-reversal.json<br>TC-027856 → TD-TC-027856.step1.purchase.json, TD-TC-027856.step2.timeout-reversal.json<br>TC-027857 → TD-TC-027857.step1.purchase.json, TD-TC-027857.step2.timeout-reversal.json<br>TC-027858 → TD-TC-027858.step1.purchase.json, TD-TC-027858.step2.timeout-reversal.json, TD-TC-027858.step3.timeout-reversal.json, TD-TC-027858.step4.timeout-reversal.json<br>TC-027859 → TD-TC-027859.step1.purchase.json, TD-TC-027859.step2.reversal.json, TD-TC-027859.step3.totals.json<br>TC-027860 → TD-TC-027860.step1.purchase.json, TD-TC-027860.step2.totals.json<br>TC-027862 → TD-TC-027862.json<br>TC-027863 → TD-TC-027863.json<br>TC-027866 → TD-TC-027866.json<br>TC-027868 → TD-TC-027868.json<br>TC-027869 → TD-TC-027869.json<br>TC-027870 → TD-TC-027870.json<br>TC-027871 → TD-TC-027871.json<br>TC-027873 → TD-TC-027873.json<br>TC-027874 → TD-TC-027874.json<br>TC-027875 → TD-TC-027875.json<br>TC-027876 → TD-TC-027876.json<br>TC-027881 → TD-TC-027881.json<br>TC-027883 → TD-TC-027883.json<br>TC-027884 → TD-TC-027884.json<br>TC-027885 → TD-TC-027885.step1.purchase.json, TD-TC-027885.step2.reversal.json<br>TC-027886 → TD-TC-027886.step1.purchase.json, TD-TC-027886.step2.timeout-reversal.json<br>TC-027889 → TD-TC-027889.step1.purchase.json, TD-TC-027889.step2.timeout-reversal.json<br>TC-027890 → TD-TC-027890.step1.purchase.json, TD-TC-027890.step2.timeout-reversal.json<br>TC-027891 → TD-TC-027891.step1.purchase.json, TD-TC-027891.step2.timeout-reversal.json, TD-TC-027891.step3.timeout-reversal.json, TD-TC-027891.step4.timeout-reversal.json<br>TC-027892 → TD-TC-027892.step1.purchase.json, TD-TC-027892.step2.reversal.json, TD-TC-027892.step3.totals.json<br>TC-027893 → TD-TC-027893.step1.purchase.json, TD-TC-027893.step2.totals.json<br>TC-027895 → TD-TC-027895.json<br>TC-027896 → TD-TC-027896.json<br>TC-027899 → TD-TC-027899.json<br>TC-027901 → TD-TC-027901.json<br>TC-027902 → TD-TC-027902.json<br>TC-027903 → TD-TC-027903.json<br>TC-027904 → TD-TC-027904.json<br>TC-027906 → TD-TC-027906.json<br>TC-027907 → TD-TC-027907.json<br>TC-027908 → TD-TC-027908.json<br>TC-027909 → TD-TC-027909.json<br>TC-027914 → TD-TC-027914.json<br>TC-027916 → TD-TC-027916.json<br>TC-027917 → TD-TC-027917.json<br>TC-027918 → TD-TC-027918.step1.purchase.json, TD-TC-027918.step2.reversal.json<br>TC-027919 → TD-TC-027919.step1.purchase.json, TD-TC-027919.step2.timeout-reversal.json<br>TC-027922 → TD-TC-027922.step1.purchase.json, TD-TC-027922.step2.timeout-reversal.json<br>TC-027923 → TD-TC-027923.step1.purchase.json, TD-TC-027923.step2.timeout-reversal.json<br>TC-027924 → TD-TC-027924.step1.purchase.json, TD-TC-027924.step2.timeout-reversal.json, TD-TC-027924.step3.timeout-reversal.json, TD-TC-027924.step4.timeout-reversal.json<br>TC-027925 → TD-TC-027925.step1.purchase.json, TD-TC-027925.step2.reversal.json, TD-TC-027925.step3.totals.json<br>TC-027926 → TD-TC-027926.step1.purchase.json, TD-TC-027926.step2.totals.json<br>TC-027928 → TD-TC-027928.json<br>TC-027929 → TD-TC-027929.json<br>TC-027932 → TD-TC-027932.json<br>TC-027934 → TD-TC-027934.json<br>TC-027935 → TD-TC-027935.json<br>TC-027936 → TD-TC-027936.json<br>TC-027937 → TD-TC-027937.json<br>TC-027939 → TD-TC-027939.json<br>TC-027940 → TD-TC-027940.json<br>TC-027941 → TD-TC-027941.json<br>TC-027942 → TD-TC-027942.json<br>TC-027947 → TD-TC-027947.json<br>TC-027948 → TD-TC-027948.json<br>TC-027949 → TD-TC-027949.json<br>TC-027950 → TD-TC-027950.step1.purchase.json, TD-TC-027950.step2.reversal.json<br>TC-027951 → TD-TC-027951.step1.purchase.json, TD-TC-027951.step2.timeout-reversal.json<br>TC-027954 → TD-TC-027954.step1.purchase.json, TD-TC-027954.step2.timeout-reversal.json<br>TC-027955 → TD-TC-027955.step1.purchase.json, TD-TC-027955.step2.timeout-reversal.json<br>TC-027956 → TD-TC-027956.step1.purchase.json, TD-TC-027956.step2.timeout-reversal.json, TD-TC-027956.step3.timeout-reversal.json, TD-TC-027956.step4.timeout-reversal.json<br>TC-027957 → TD-TC-027957.step1.purchase.json, TD-TC-027957.step2.reversal.json, TD-TC-027957.step3.totals.json<br>TC-027958 → TD-TC-027958.step1.purchase.json, TD-TC-027958.step2.totals.json<br>TC-027959 → TD-TC-027959.json<br>TC-027960 → TD-TC-027960.json<br>TC-027964 → TD-TC-027964.json<br>TC-027965 → TD-TC-027965.json<br>TC-027967 → TD-TC-027967.json<br>TC-027968 → TD-TC-027968.json<br>TC-027969 → TD-TC-027969.json<br>TC-027970 → TD-TC-027970.json<br>TC-027972 → TD-TC-027972.json<br>TC-027973 → TD-TC-027973.json<br>TC-027974 → TD-TC-027974.json<br>TC-027975 → TD-TC-027975.json<br>TC-027980 → TD-TC-027980.json<br>TC-027982 → TD-TC-027982.json<br>TC-027983 → TD-TC-027983.json<br>TC-027984 → TD-TC-027984.step1.purchase.json, TD-TC-027984.step2.reversal.json<br>TC-027985 → TD-TC-027985.step1.purchase.json, TD-TC-027985.step2.timeout-reversal.json<br>TC-027988 → TD-TC-027988.step1.purchase.json, TD-TC-027988.step2.timeout-reversal.json<br>TC-027989 → TD-TC-027989.step1.purchase.json, TD-TC-027989.step2.timeout-reversal.json<br>TC-027990 → TD-TC-027990.step1.purchase.json, TD-TC-027990.step2.timeout-reversal.json, TD-TC-027990.step3.timeout-reversal.json, TD-TC-027990.step4.timeout-reversal.json<br>TC-027991 → TD-TC-027991.step1.purchase.json, TD-TC-027991.step2.reversal.json, TD-TC-027991.step3.totals.json<br>TC-027992 → TD-TC-027992.step1.purchase.json, TD-TC-027992.step2.totals.json<br>TC-027994 → TD-TC-027994.json<br>TC-027995 → TD-TC-027995.json<br>TC-027998 → TD-TC-027998.json<br>TC-028001 → TD-TC-028001.step1.return.json, TD-TC-028001.step2.void-return.json<br>TC-028003 → TD-TC-028003.step1.return.json, TD-TC-028003.step2.void-return.json, TD-TC-028003.step3.totals.json<br>TC-028004 → TD-TC-028004.step1.return.json, TD-TC-028004.step2.totals.json<br>TC-028005 → TD-TC-028005.json<br>TC-028007 → TD-TC-028007.json<br>TC-028010 → TD-TC-028010.step1.return.json, TD-TC-028010.step2.void-return.json<br>TC-028012 → TD-TC-028012.step1.return.json, TD-TC-028012.step2.void-return.json, TD-TC-028012.step3.totals.json<br>TC-028013 → TD-TC-028013.step1.return.json, TD-TC-028013.step2.totals.json<br>TC-028014 → TD-TC-028014.json<br>TC-028016 → TD-TC-028016.step1.return.json, TD-TC-028016.step2.void-return.json<br>TC-028017 → TD-TC-028017.json<br>TC-028020 → TD-TC-028020.step1.return.json, TD-TC-028020.step2.void-return.json<br>TC-028022 → TD-TC-028022.step1.return.json, TD-TC-028022.step2.void-return.json, TD-TC-028022.step3.totals.json<br>TC-028023 → TD-TC-028023.step1.return.json, TD-TC-028023.step2.totals.json<br>TC-028025 → TD-TC-028025.json<br>TC-028028 → TD-TC-028028.step1.return.json, TD-TC-028028.step2.void-return.json<br>TC-028030 → TD-TC-028030.step1.return.json, TD-TC-028030.step2.void-return.json, TD-TC-028030.step3.totals.json<br>TC-028031 → TD-TC-028031.step1.return.json, TD-TC-028031.step2.totals.json<br>TC-028033 → TD-TC-028033.json<br>TC-028036 → TD-TC-028036.step1.return.json, TD-TC-028036.step2.void-return.json<br>TC-028038 → TD-TC-028038.step1.return.json, TD-TC-028038.step2.void-return.json, TD-TC-028038.step3.totals.json<br>TC-028039 → TD-TC-028039.step1.return.json, TD-TC-028039.step2.totals.json<br>TC-028041 → TD-TC-028041.json<br>TC-028044 → TD-TC-028044.step1.return.json, TD-TC-028044.step2.void-return.json<br>TC-028046 → TD-TC-028046.step1.return.json, TD-TC-028046.step2.void-return.json, TD-TC-028046.step3.totals.json<br>TC-028047 → TD-TC-028047.step1.return.json, TD-TC-028047.step2.totals.json<br>TC-028049 → TD-TC-028049.json<br>TC-028052 → TD-TC-028052.step1.return.json, TD-TC-028052.step2.void-return.json<br>TC-028054 → TD-TC-028054.step1.return.json, TD-TC-028054.step2.void-return.json, TD-TC-028054.step3.totals.json<br>TC-028055 → TD-TC-028055.step1.return.json, TD-TC-028055.step2.totals.json<br>TC-028057 → TD-TC-028057.json<br>TC-028060 → TD-TC-028060.step1.return.json, TD-TC-028060.step2.void-return.json<br>TC-028062 → TD-TC-028062.step1.return.json, TD-TC-028062.step2.void-return.json, TD-TC-028062.step3.totals.json<br>TC-028063 → TD-TC-028063.step1.return.json, TD-TC-028063.step2.totals.json<br>TC-028065 → TD-TC-028065.json<br>TC-028066 → TD-TC-028066.step1.balance-inquiry.json, TD-TC-028066.step2.totals.json<br>TC-028067 → TD-TC-028067.json<br>TC-028069 → TD-TC-028069.json<br>TC-028070 → TD-TC-028070.step1.balance-inquiry.json, TD-TC-028070.step2.totals.json<br>TC-028071 → TD-TC-028071.json<br>TC-028073 → TD-TC-028073.json<br>TC-028074 → TD-TC-028074.step1.balance-inquiry.json, TD-TC-028074.step2.totals.json<br>TC-028076 → TD-TC-028076.json<br>TC-028077 → TD-TC-028077.step1.balance-inquiry.json, TD-TC-028077.step2.totals.json<br>TC-028079 → TD-TC-028079.json<br>TC-028080 → TD-TC-028080.step1.balance-inquiry.json, TD-TC-028080.step2.totals.json<br>TC-028082 → TD-TC-028082.json<br>TC-028083 → TD-TC-028083.step1.balance-inquiry.json, TD-TC-028083.step2.totals.json<br>TC-028085 → TD-TC-028085.json<br>TC-028086 → TD-TC-028086.step1.balance-inquiry.json, TD-TC-028086.step2.totals.json<br>TC-028088 → TD-TC-028088.json<br>TC-028089 → TD-TC-028089.step1.balance-inquiry.json, TD-TC-028089.step2.totals.json<br>TC-028091 → TD-TC-028091.json<br>TC-028092 → TD-TC-028092.json<br>TC-028093 → TD-TC-028093.json<br>TC-028094 → TD-TC-028094.json<br>TC-028095 → TD-TC-028095.json<br>TC-028096 → TD-TC-028096.json<br>TC-028097 → TD-TC-028097.json<br>TC-028098 → TD-TC-028098.json<br>TC-028100 → TD-TC-028100.json<br>TC-028101 → TD-TC-028101.json<br>TC-028103 → TD-TC-028103.json<br>TC-028104 → TD-TC-028104.json<br>TC-028106 → TD-TC-028106.json<br>TC-028108 → TD-TC-028108.json<br>TC-028110 → TD-TC-028110.json<br>TC-028112 → TD-TC-028112.json<br>TC-028114 → TD-TC-028114.json<br>TC-028115 → TD-TC-028115.json<br>TC-028116 → TD-TC-028116.json<br>TC-028117 → TD-TC-028117.json<br>TC-028118 → TD-TC-028118.json<br>TC-028119 → TD-TC-028119.json<br>TC-028120 → TD-TC-028120.json<br>TC-028121 → TD-TC-028121.json<br>TC-028122 → TD-TC-028122.json<br>TC-028123 → TD-TC-028123.json<br>TC-028124 → TD-TC-028124.json<br>TC-028125 → TD-TC-028125.json<br>TC-028126 → TD-TC-028126.json<br>TC-028127 → TD-TC-028127.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0073' has Card Type '073', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-027720.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027721** (BR38_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-027721.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073` ⚠️<br>• **Account Number** = **`5533327559956778`**<br>• **Card Discretionary Block Data** = **`28072012846716561310`**<br>• **Encrypted PIN Block Data** = **`E169853C88E64CE63B6B2222E80CB11A301B`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`277211`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0073' has Card Type '073', not 020 (Credit). ⚠️<br>• **Actual** = `0073` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-027721.json line 10](<../../../../30_11_11_full_run/a_toda_hora_banco_popular_ebt/test_data/TD-TC-027721.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**32 TCs** (Main)<br>TC-027748 → TD-TC-027748.step1.purchase.json, TD-TC-027748.step2.totals.json<br>TC-027786 → TD-TC-027786.step1.purchase.json, TD-TC-027786.step2.totals.json<br>TC-027821 → TD-TC-027821.step1.purchase.json, TD-TC-027821.step2.totals.json<br>TC-027860 → TD-TC-027860.step1.purchase.json, TD-TC-027860.step2.totals.json<br>TC-027893 → TD-TC-027893.step1.purchase.json, TD-TC-027893.step2.totals.json<br>TC-027926 → TD-TC-027926.step1.purchase.json, TD-TC-027926.step2.totals.json<br>TC-027958 → TD-TC-027958.step1.purchase.json, TD-TC-027958.step2.totals.json<br>TC-027992 → TD-TC-027992.step1.purchase.json, TD-TC-027992.step2.totals.json<br>TC-028003 → TD-TC-028003.step1.return.json, TD-TC-028003.step2.void-return.json, TD-TC-028003.step3.totals.json<br>TC-028004 → TD-TC-028004.step1.return.json, TD-TC-028004.step2.totals.json<br>TC-028012 → TD-TC-028012.step1.return.json, TD-TC-028012.step2.void-return.json, TD-TC-028012.step3.totals.json<br>TC-028013 → TD-TC-028013.step1.return.json, TD-TC-028013.step2.totals.json<br>TC-028022 → TD-TC-028022.step1.return.json, TD-TC-028022.step2.void-return.json, TD-TC-028022.step3.totals.json<br>TC-028023 → TD-TC-028023.step1.return.json, TD-TC-028023.step2.totals.json<br>TC-028030 → TD-TC-028030.step1.return.json, TD-TC-028030.step2.void-return.json, TD-TC-028030.step3.totals.json<br>TC-028031 → TD-TC-028031.step1.return.json, TD-TC-028031.step2.totals.json<br>TC-028038 → TD-TC-028038.step1.return.json, TD-TC-028038.step2.void-return.json, TD-TC-028038.step3.totals.json<br>TC-028039 → TD-TC-028039.step1.return.json, TD-TC-028039.step2.totals.json<br>TC-028046 → TD-TC-028046.step1.return.json, TD-TC-028046.step2.void-return.json, TD-TC-028046.step3.totals.json<br>TC-028047 → TD-TC-028047.step1.return.json, TD-TC-028047.step2.totals.json<br>TC-028054 → TD-TC-028054.step1.return.json, TD-TC-028054.step2.void-return.json, TD-TC-028054.step3.totals.json<br>TC-028055 → TD-TC-028055.step1.return.json, TD-TC-028055.step2.totals.json<br>TC-028062 → TD-TC-028062.step1.return.json, TD-TC-028062.step2.void-return.json, TD-TC-028062.step3.totals.json<br>TC-028063 → TD-TC-028063.step1.return.json, TD-TC-028063.step2.totals.json<br>TC-028066 → TD-TC-028066.step1.balance-inquiry.json, TD-TC-028066.step2.totals.json<br>TC-028070 → TD-TC-028070.step1.balance-inquiry.json, TD-TC-028070.step2.totals.json<br>TC-028074 → TD-TC-028074.step1.balance-inquiry.json, TD-TC-028074.step2.totals.json<br>TC-028077 → TD-TC-028077.step1.balance-inquiry.json, TD-TC-028077.step2.totals.json<br>TC-028080 → TD-TC-028080.step1.balance-inquiry.json, TD-TC-028080.step2.totals.json<br>TC-028083 → TD-TC-028083.step1.balance-inquiry.json, TD-TC-028083.step2.totals.json<br>TC-028086 → TD-TC-028086.step1.balance-inquiry.json, TD-TC-028086.step2.totals.json<br>TC-028089 → TD-TC-028089.step1.balance-inquiry.json, TD-TC-028089.step2.totals.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027748** (BR38_TS1_TC32)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-027748.step1.purchase.json`, `TD-TC-027748.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-027748.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560852706788317`**<br>• **Card Discretionary Block Data** = **`30112018116305050110`**<br>• **Encrypted PIN Block Data** = **`13308637B6A33C829B6AC00F482DD43C5993`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`277481`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-027748.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`D7WFC60D`**<br>• **Software Version** = **`BCEGLYKZ`**<br>• **Firmware Version** = **`M8V63BSZ`**<br>• **Sequence Number** = **`277482`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`EF  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'EF  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `EF  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-027748.step2.totals.json line 20](<../../../../30_11_11_full_run/a_toda_hora_banco_popular_ebt/test_data/TD-TC-027748.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**28 TCs** (Main)<br>TC-027932 → TD-TC-027932.json<br>TC-027934 → TD-TC-027934.json<br>TC-027935 → TD-TC-027935.json<br>TC-027936 → TD-TC-027936.json<br>TC-027937 → TD-TC-027937.json<br>TC-027939 → TD-TC-027939.json<br>TC-027940 → TD-TC-027940.json<br>TC-027941 → TD-TC-027941.json<br>TC-027942 → TD-TC-027942.json<br>TC-027947 → TD-TC-027947.json<br>TC-027948 → TD-TC-027948.json<br>TC-027949 → TD-TC-027949.json<br>TC-027950 → TD-TC-027950.step1.purchase.json, TD-TC-027950.step2.reversal.json<br>TC-027951 → TD-TC-027951.step1.purchase.json, TD-TC-027951.step2.timeout-reversal.json<br>TC-027954 → TD-TC-027954.step1.purchase.json, TD-TC-027954.step2.timeout-reversal.json<br>TC-027955 → TD-TC-027955.step1.purchase.json, TD-TC-027955.step2.timeout-reversal.json<br>TC-027956 → TD-TC-027956.step1.purchase.json, TD-TC-027956.step2.timeout-reversal.json, TD-TC-027956.step3.timeout-reversal.json, TD-TC-027956.step4.timeout-reversal.json<br>TC-027957 → TD-TC-027957.step1.purchase.json, TD-TC-027957.step2.reversal.json, TD-TC-027957.step3.totals.json<br>TC-027958 → TD-TC-027958.step1.purchase.json, TD-TC-027958.step2.totals.json<br>TC-027959 → TD-TC-027959.json<br>TC-027960 → TD-TC-027960.json<br>TC-027964 → TD-TC-027964.json<br>TC-028049 → TD-TC-028049.json<br>TC-028052 → TD-TC-028052.step1.return.json, TD-TC-028052.step2.void-return.json<br>TC-028054 → TD-TC-028054.step1.return.json, TD-TC-028054.step2.void-return.json, TD-TC-028054.step3.totals.json<br>TC-028055 → TD-TC-028055.step1.return.json, TD-TC-028055.step2.totals.json<br>TC-028085 → TD-TC-028085.json<br>TC-028086 → TD-TC-028086.step1.balance-inquiry.json, TD-TC-028086.step2.totals.json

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
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027932** (BR38_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-027932.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `108`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5533254029909064`**<br>• **Card Discretionary Block Data** = **`0528`**<br>• **Encrypted PIN Block Data** = **`19F3A0E1E53D62D54834A76AFC784EFA4BBD`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`279321`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-027932.json line 27](<../../../../30_11_11_full_run/a_toda_hora_banco_popular_ebt/test_data/TD-TC-027932.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-027831 → TD-TC-027831.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027831** (BR38_TS3_TC33)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-027831.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `073`<br>• **Account Number** = **`5560935841160698`**<br>• **Card Discretionary Block Data** = **`3010`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`278311`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-027831.json line 23](<../../../../30_11_11_full_run/a_toda_hora_banco_popular_ebt/test_data/TD-TC-027831.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-028129 → TD-TC-028129.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Negative tests whose premise is not in ATL105 - the expected decline is not justified)<br>`C-02`

</td>
<td align="left" valign="top">

**Negative tests whose premise is not in ATL105 - the expected decline is not justified.**<br><br>**What the checker reports:** PDF p.407 (printed 13-67) mentions the segment but does not make it required. The test case's own citation for p.407 (spec_basis, ATL105) reads "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" - it says nothing about EBT Data Segment. Section 11.1 lists Segment 103 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-027830.<br><br>**Fix:** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "All Financial Transaction Requests contain none, one, or more of the following data segments in Field Nos. 4–9." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028129** (BR38_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EBT Data Segment omitted where requires it → declined"*<br>**Goal:** EBT Data Segment (segment 103) omitted where p.407 requires it<br>**File:** `TD-TC-028129.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560905601981054`**<br>• **Card Discretionary Block Data** = **`29062011680714369510`**<br>• **Encrypted PIN Block Data** = **`EB9AF44581BA54038F2C0561FDEF7BCBCA7C`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`281291`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** PDF p.407 (printed 13-67) mentions the segment but does not make it required. The test case's own citation for p.407 (spec_basis, ATL105) reads "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" - it says nothing about EBT Data Segment. Section 11.1 lists Segment 103 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. ⚠️<br>• **Actual** = `test_objective` = `EBT Data Segment (segment 103) omitted where p.407 requires it`; expected Response Code `1`; `spec_basis[0]` = p.407: "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" ⚠️<br>• **Expected** = Remove the test or rewrite it around a rule ATL105 states.<br><br>**Corrected version.** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 357](<../../../../30_11_11_full_run/a_toda_hora_banco_popular_ebt/test_cases/test_cases.jsonl#L357>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**149 TCs** (Main)<br>TC-027740 → TD-TC-027740.step1.purchase.json, TD-TC-027740.step2.reversal.json<br>TC-027741 → TD-TC-027741.step1.purchase.json, TD-TC-027741.step2.timeout-reversal.json<br>TC-027742 → TD-TC-027742.step1.purchase.json, TD-TC-027742.step2.timeout-reversal.json, TD-TC-027742.step3.timeout-reversal.json<br>TC-027744 → TD-TC-027744.step1.purchase.json, TD-TC-027744.step2.timeout-reversal.json<br>TC-027745 → TD-TC-027745.step1.purchase.json, TD-TC-027745.step2.timeout-reversal.json<br>TC-027746 → TD-TC-027746.step1.purchase.json, TD-TC-027746.step2.timeout-reversal.json, TD-TC-027746.step3.timeout-reversal.json, TD-TC-027746.step4.timeout-reversal.json<br>TC-027747 → TD-TC-027747.step1.purchase.json, TD-TC-027747.step2.reversal.json, TD-TC-027747.step3.totals.json<br>TC-027778 → TD-TC-027778.step1.purchase.json, TD-TC-027778.step2.reversal.json<br>TC-027779 → TD-TC-027779.step1.purchase.json, TD-TC-027779.step2.timeout-reversal.json<br>TC-027780 → TD-TC-027780.step1.purchase.json, TD-TC-027780.step2.timeout-reversal.json, TD-TC-027780.step3.timeout-reversal.json<br>TC-027782 → TD-TC-027782.step1.purchase.json, TD-TC-027782.step2.timeout-reversal.json<br>TC-027783 → TD-TC-027783.step1.purchase.json, TD-TC-027783.step2.timeout-reversal.json<br>TC-027784 → TD-TC-027784.step1.purchase.json, TD-TC-027784.step2.timeout-reversal.json, TD-TC-027784.step3.timeout-reversal.json, TD-TC-027784.step4.timeout-reversal.json<br>TC-027785 → TD-TC-027785.step1.purchase.json, TD-TC-027785.step2.reversal.json, TD-TC-027785.step3.totals.json<br>TC-027793 → TD-TC-027793.step1.purchase.json, TD-TC-027793.step2.reversal.json<br>TC-027813 → TD-TC-027813.step1.purchase.json, TD-TC-027813.step2.reversal.json<br>TC-027814 → TD-TC-027814.step1.purchase.json, TD-TC-027814.step2.timeout-reversal.json<br>TC-027815 → TD-TC-027815.step1.purchase.json, TD-TC-027815.step2.timeout-reversal.json, TD-TC-027815.step3.timeout-reversal.json<br>TC-027817 → TD-TC-027817.step1.purchase.json, TD-TC-027817.step2.timeout-reversal.json<br>TC-027818 → TD-TC-027818.step1.purchase.json, TD-TC-027818.step2.timeout-reversal.json<br>TC-027819 → TD-TC-027819.step1.purchase.json, TD-TC-027819.step2.timeout-reversal.json, TD-TC-027819.step3.timeout-reversal.json, TD-TC-027819.step4.timeout-reversal.json<br>TC-027820 → TD-TC-027820.step1.purchase.json, TD-TC-027820.step2.reversal.json, TD-TC-027820.step3.totals.json<br>TC-027832 → TD-TC-027832.json<br>TC-027852 → TD-TC-027852.step1.purchase.json, TD-TC-027852.step2.reversal.json<br>TC-027853 → TD-TC-027853.step1.purchase.json, TD-TC-027853.step2.timeout-reversal.json<br>TC-027854 → TD-TC-027854.step1.purchase.json, TD-TC-027854.step2.timeout-reversal.json, TD-TC-027854.step3.timeout-reversal.json<br>TC-027856 → TD-TC-027856.step1.purchase.json, TD-TC-027856.step2.timeout-reversal.json<br>TC-027857 → TD-TC-027857.step1.purchase.json, TD-TC-027857.step2.timeout-reversal.json<br>TC-027858 → TD-TC-027858.step1.purchase.json, TD-TC-027858.step2.timeout-reversal.json, TD-TC-027858.step3.timeout-reversal.json, TD-TC-027858.step4.timeout-reversal.json<br>TC-027859 → TD-TC-027859.step1.purchase.json, TD-TC-027859.step2.reversal.json, TD-TC-027859.step3.totals.json<br>TC-027885 → TD-TC-027885.step1.purchase.json, TD-TC-027885.step2.reversal.json<br>TC-027886 → TD-TC-027886.step1.purchase.json, TD-TC-027886.step2.timeout-reversal.json<br>TC-027887 → TD-TC-027887.step1.purchase.json, TD-TC-027887.step2.timeout-reversal.json, TD-TC-027887.step3.timeout-reversal.json<br>TC-027889 → TD-TC-027889.step1.purchase.json, TD-TC-027889.step2.timeout-reversal.json<br>TC-027890 → TD-TC-027890.step1.purchase.json, TD-TC-027890.step2.timeout-reversal.json<br>TC-027891 → TD-TC-027891.step1.purchase.json, TD-TC-027891.step2.timeout-reversal.json, TD-TC-027891.step3.timeout-reversal.json, TD-TC-027891.step4.timeout-reversal.json<br>TC-027892 → TD-TC-027892.step1.purchase.json, TD-TC-027892.step2.reversal.json, TD-TC-027892.step3.totals.json<br>TC-027918 → TD-TC-027918.step1.purchase.json, TD-TC-027918.step2.reversal.json<br>TC-027919 → TD-TC-027919.step1.purchase.json, TD-TC-027919.step2.timeout-reversal.json<br>TC-027920 → TD-TC-027920.step1.purchase.json, TD-TC-027920.step2.timeout-reversal.json, TD-TC-027920.step3.timeout-reversal.json<br>TC-027922 → TD-TC-027922.step1.purchase.json, TD-TC-027922.step2.timeout-reversal.json<br>TC-027923 → TD-TC-027923.step1.purchase.json, TD-TC-027923.step2.timeout-reversal.json<br>TC-027924 → TD-TC-027924.step1.purchase.json, TD-TC-027924.step2.timeout-reversal.json, TD-TC-027924.step3.timeout-reversal.json, TD-TC-027924.step4.timeout-reversal.json<br>TC-027925 → TD-TC-027925.step1.purchase.json, TD-TC-027925.step2.reversal.json, TD-TC-027925.step3.totals.json<br>TC-027950 → TD-TC-027950.step1.purchase.json, TD-TC-027950.step2.reversal.json<br>TC-027951 → TD-TC-027951.step1.purchase.json, TD-TC-027951.step2.timeout-reversal.json<br>TC-027952 → TD-TC-027952.step1.purchase.json, TD-TC-027952.step2.timeout-reversal.json, TD-TC-027952.step3.timeout-reversal.json<br>TC-027954 → TD-TC-027954.step1.purchase.json, TD-TC-027954.step2.timeout-reversal.json<br>TC-027955 → TD-TC-027955.step1.purchase.json, TD-TC-027955.step2.timeout-reversal.json<br>TC-027956 → TD-TC-027956.step1.purchase.json, TD-TC-027956.step2.timeout-reversal.json, TD-TC-027956.step3.timeout-reversal.json, TD-TC-027956.step4.timeout-reversal.json<br>TC-027957 → TD-TC-027957.step1.purchase.json, TD-TC-027957.step2.reversal.json, TD-TC-027957.step3.totals.json<br>TC-027984 → TD-TC-027984.step1.purchase.json, TD-TC-027984.step2.reversal.json<br>TC-027985 → TD-TC-027985.step1.purchase.json, TD-TC-027985.step2.timeout-reversal.json<br>TC-027986 → TD-TC-027986.step1.purchase.json, TD-TC-027986.step2.timeout-reversal.json, TD-TC-027986.step3.timeout-reversal.json<br>TC-027988 → TD-TC-027988.step1.purchase.json, TD-TC-027988.step2.timeout-reversal.json<br>TC-027989 → TD-TC-027989.step1.purchase.json, TD-TC-027989.step2.timeout-reversal.json<br>TC-027990 → TD-TC-027990.step1.purchase.json, TD-TC-027990.step2.timeout-reversal.json, TD-TC-027990.step3.timeout-reversal.json, TD-TC-027990.step4.timeout-reversal.json<br>TC-027991 → TD-TC-027991.step1.purchase.json, TD-TC-027991.step2.reversal.json, TD-TC-027991.step3.totals.json<br>TC-027998 → TD-TC-027998.json<br>TC-027999 → TD-TC-027999.step1.return.json, TD-TC-027999.step2.void-return.json<br>TC-028000 → TD-TC-028000.step1.return.json, TD-TC-028000.step2.void-return.json<br>TC-028001 → TD-TC-028001.step1.return.json, TD-TC-028001.step2.void-return.json<br>TC-028002 → TD-TC-028002.step1.return.json, TD-TC-028002.step2.void-return.json, TD-TC-028002.step3.void-return.json<br>TC-028003 → TD-TC-028003.step1.return.json, TD-TC-028003.step2.void-return.json, TD-TC-028003.step3.totals.json<br>TC-028004 → TD-TC-028004.step1.return.json, TD-TC-028004.step2.totals.json<br>TC-028005 → TD-TC-028005.json<br>TC-028007 → TD-TC-028007.json<br>TC-028008 → TD-TC-028008.step1.return.json, TD-TC-028008.step2.void-return.json<br>TC-028009 → TD-TC-028009.step1.return.json, TD-TC-028009.step2.void-return.json<br>TC-028010 → TD-TC-028010.step1.return.json, TD-TC-028010.step2.void-return.json<br>TC-028011 → TD-TC-028011.step1.return.json, TD-TC-028011.step2.void-return.json, TD-TC-028011.step3.void-return.json<br>TC-028012 → TD-TC-028012.step1.return.json, TD-TC-028012.step2.void-return.json, TD-TC-028012.step3.totals.json<br>TC-028013 → TD-TC-028013.step1.return.json, TD-TC-028013.step2.totals.json<br>TC-028014 → TD-TC-028014.json<br>TC-028016 → TD-TC-028016.step1.return.json, TD-TC-028016.step2.void-return.json<br>TC-028017 → TD-TC-028017.json<br>TC-028018 → TD-TC-028018.step1.return.json, TD-TC-028018.step2.void-return.json<br>TC-028019 → TD-TC-028019.step1.return.json, TD-TC-028019.step2.void-return.json<br>TC-028020 → TD-TC-028020.step1.return.json, TD-TC-028020.step2.void-return.json<br>TC-028021 → TD-TC-028021.step1.return.json, TD-TC-028021.step2.void-return.json, TD-TC-028021.step3.void-return.json<br>TC-028022 → TD-TC-028022.step1.return.json, TD-TC-028022.step2.void-return.json, TD-TC-028022.step3.totals.json<br>TC-028023 → TD-TC-028023.step1.return.json, TD-TC-028023.step2.totals.json<br>TC-028025 → TD-TC-028025.json<br>TC-028026 → TD-TC-028026.step1.return.json, TD-TC-028026.step2.void-return.json<br>TC-028027 → TD-TC-028027.step1.return.json, TD-TC-028027.step2.void-return.json<br>TC-028028 → TD-TC-028028.step1.return.json, TD-TC-028028.step2.void-return.json<br>TC-028029 → TD-TC-028029.step1.return.json, TD-TC-028029.step2.void-return.json, TD-TC-028029.step3.void-return.json<br>TC-028030 → TD-TC-028030.step1.return.json, TD-TC-028030.step2.void-return.json, TD-TC-028030.step3.totals.json<br>TC-028031 → TD-TC-028031.step1.return.json, TD-TC-028031.step2.totals.json<br>TC-028033 → TD-TC-028033.json<br>TC-028034 → TD-TC-028034.step1.return.json, TD-TC-028034.step2.void-return.json<br>TC-028035 → TD-TC-028035.step1.return.json, TD-TC-028035.step2.void-return.json<br>TC-028036 → TD-TC-028036.step1.return.json, TD-TC-028036.step2.void-return.json<br>TC-028037 → TD-TC-028037.step1.return.json, TD-TC-028037.step2.void-return.json, TD-TC-028037.step3.void-return.json<br>TC-028038 → TD-TC-028038.step1.return.json, TD-TC-028038.step2.void-return.json, TD-TC-028038.step3.totals.json<br>TC-028039 → TD-TC-028039.step1.return.json, TD-TC-028039.step2.totals.json<br>TC-028041 → TD-TC-028041.json<br>TC-028042 → TD-TC-028042.step1.return.json, TD-TC-028042.step2.void-return.json<br>TC-028043 → TD-TC-028043.step1.return.json, TD-TC-028043.step2.void-return.json<br>TC-028044 → TD-TC-028044.step1.return.json, TD-TC-028044.step2.void-return.json<br>TC-028045 → TD-TC-028045.step1.return.json, TD-TC-028045.step2.void-return.json, TD-TC-028045.step3.void-return.json<br>TC-028046 → TD-TC-028046.step1.return.json, TD-TC-028046.step2.void-return.json, TD-TC-028046.step3.totals.json<br>TC-028047 → TD-TC-028047.step1.return.json, TD-TC-028047.step2.totals.json<br>TC-028049 → TD-TC-028049.json<br>TC-028050 → TD-TC-028050.step1.return.json, TD-TC-028050.step2.void-return.json<br>TC-028051 → TD-TC-028051.step1.return.json, TD-TC-028051.step2.void-return.json<br>TC-028052 → TD-TC-028052.step1.return.json, TD-TC-028052.step2.void-return.json<br>TC-028053 → TD-TC-028053.step1.return.json, TD-TC-028053.step2.void-return.json, TD-TC-028053.step3.void-return.json<br>TC-028054 → TD-TC-028054.step1.return.json, TD-TC-028054.step2.void-return.json, TD-TC-028054.step3.totals.json<br>TC-028055 → TD-TC-028055.step1.return.json, TD-TC-028055.step2.totals.json<br>TC-028057 → TD-TC-028057.json<br>TC-028058 → TD-TC-028058.step1.return.json, TD-TC-028058.step2.void-return.json<br>TC-028059 → TD-TC-028059.step1.return.json, TD-TC-028059.step2.void-return.json<br>TC-028060 → TD-TC-028060.step1.return.json, TD-TC-028060.step2.void-return.json<br>TC-028061 → TD-TC-028061.step1.return.json, TD-TC-028061.step2.void-return.json, TD-TC-028061.step3.void-return.json<br>TC-028062 → TD-TC-028062.step1.return.json, TD-TC-028062.step2.void-return.json, TD-TC-028062.step3.totals.json<br>TC-028063 → TD-TC-028063.step1.return.json, TD-TC-028063.step2.totals.json<br>TC-028065 → TD-TC-028065.json<br>TC-028066 → TD-TC-028066.step1.balance-inquiry.json, TD-TC-028066.step2.totals.json<br>TC-028067 → TD-TC-028067.json<br>TC-028069 → TD-TC-028069.json<br>TC-028070 → TD-TC-028070.step1.balance-inquiry.json, TD-TC-028070.step2.totals.json<br>TC-028071 → TD-TC-028071.json<br>TC-028073 → TD-TC-028073.json<br>TC-028074 → TD-TC-028074.step1.balance-inquiry.json, TD-TC-028074.step2.totals.json<br>TC-028076 → TD-TC-028076.json<br>TC-028077 → TD-TC-028077.step1.balance-inquiry.json, TD-TC-028077.step2.totals.json<br>TC-028079 → TD-TC-028079.json<br>TC-028080 → TD-TC-028080.step1.balance-inquiry.json, TD-TC-028080.step2.totals.json<br>TC-028082 → TD-TC-028082.json<br>TC-028083 → TD-TC-028083.step1.balance-inquiry.json, TD-TC-028083.step2.totals.json<br>TC-028085 → TD-TC-028085.json<br>TC-028086 → TD-TC-028086.step1.balance-inquiry.json, TD-TC-028086.step2.totals.json<br>TC-028088 → TD-TC-028088.json<br>TC-028089 → TD-TC-028089.step1.balance-inquiry.json, TD-TC-028089.step2.totals.json<br>TC-028099 → TD-TC-028099.step1.purchase.json, TD-TC-028099.step2.reversal.json, TD-TC-028099.step3.reversal.json<br>TC-028102 → TD-TC-028102.step1.purchase.json, TD-TC-028102.step2.reversal.json, TD-TC-028102.step3.reversal.json<br>TC-028105 → TD-TC-028105.step1.purchase.json, TD-TC-028105.step2.reversal.json, TD-TC-028105.step3.reversal.json<br>TC-028107 → TD-TC-028107.step1.purchase.json, TD-TC-028107.step2.reversal.json, TD-TC-028107.step3.reversal.json<br>TC-028109 → TD-TC-028109.step1.purchase.json, TD-TC-028109.step2.reversal.json, TD-TC-028109.step3.reversal.json<br>TC-028111 → TD-TC-028111.step1.purchase.json, TD-TC-028111.step2.reversal.json, TD-TC-028111.step3.reversal.json<br>TC-028113 → TD-TC-028113.step1.purchase.json, TD-TC-028113.step2.reversal.json, TD-TC-028113.step3.reversal.json<br>TC-028114 → TD-TC-028114.json<br>TC-028115 → TD-TC-028115.json<br>TC-028116 → TD-TC-028116.json<br>TC-028117 → TD-TC-028117.json<br>TC-028118 → TD-TC-028118.json<br>TC-028119 → TD-TC-028119.json<br>TC-028120 → TD-TC-028120.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-027831.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027740** (BR38_TS1_TC24)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-027740.step1.purchase.json`, `TD-TC-027740.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-027740.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5563685570214011`**<br>• **Card Discretionary Block Data** = **`27032017452999905610`**<br>• **Encrypted PIN Block Data** = **`2664FC1646628B02E5F59B8D1B969BC597B4`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`277401`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-027740.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5563685570214011`**<br>• **Card Discretionary Block Data** = **`2703`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`277401`**<br>• **Approval Number** = **`7I3P2L`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 21](<../../../../30_11_11_full_run/a_toda_hora_banco_popular_ebt/test_cases/test_cases.jsonl#L21>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**33 TCs** (Main)<br>TC-027721 → TD-TC-027721.json<br>TC-027727 → TD-TC-027727.json<br>TC-027728 → TD-TC-027728.json<br>TC-027736 → TD-TC-027736.json<br>TC-027758 → TD-TC-027758.json<br>TC-027764 → TD-TC-027764.json<br>TC-027765 → TD-TC-027765.json<br>TC-027773 → TD-TC-027773.json<br>TC-027794 → TD-TC-027794.json<br>TC-027801 → TD-TC-027801.json<br>TC-027809 → TD-TC-027809.json<br>TC-027833 → TD-TC-027833.json<br>TC-027840 → TD-TC-027840.json<br>TC-027848 → TD-TC-027848.json<br>TC-027866 → TD-TC-027866.json<br>TC-027873 → TD-TC-027873.json<br>TC-027881 → TD-TC-027881.json<br>TC-027899 → TD-TC-027899.json<br>TC-027906 → TD-TC-027906.json<br>TC-027914 → TD-TC-027914.json<br>TC-027932 → TD-TC-027932.json<br>TC-027939 → TD-TC-027939.json<br>TC-027947 → TD-TC-027947.json<br>TC-027965 → TD-TC-027965.json<br>TC-027972 → TD-TC-027972.json<br>TC-027980 → TD-TC-027980.json<br>TC-028128 → TD-TC-028128.json<br>TC-028130 → TD-TC-028130.json<br>TC-028131 → TD-TC-028131.json<br>TC-028132 → TD-TC-028132.json<br>TC-028133 → TD-TC-028133.json<br>TC-028134 → TD-TC-028134.json<br>TC-028137 → TD-TC-028137.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027721** (BR38_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-027721.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5533327559956778`**<br>• **Card Discretionary Block Data** = **`28072012846716561310`**<br>• **Encrypted PIN Block Data** = **`E169853C88E64CE63B6B2222E80CB11A301B`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`277211`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/a_toda_hora_banco_popular_ebt/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-028139 → TD-TC-028139.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028139** (BR38_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-028139.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5532739512474452`**<br>• **Card Discretionary Block Data** = **`27072010176342260810`**<br>• **Encrypted PIN Block Data** = **`B4EC895F50EA4B8972431CA00A7ED695651B`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`281391`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 365](<../../../../30_11_11_full_run/a_toda_hora_banco_popular_ebt/test_cases/test_cases.jsonl#L365>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-027932`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Worklist main A7 (30-11): opened the COF purchase test data; ADDINFO-RULE-046 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `fc1692fb`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027932** (BR38_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-027932.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): opened the COF purchase test data; ADDINFO-RULE-046 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-027934`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-027932: Worklist main A7 (30-11): opened the COF purchase test data; ADDINFO-RULE-046 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `70ec7f86`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027934** (BR38_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-027934.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-027932: Worklist main A7 (30-11): opened the COF purchase test data; ADDINFO-RULE-046 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-027935`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-027932: Worklist main A7 (30-11): opened the COF purchase test data; ADDINFO-RULE-046 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `69ac1681`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027935** (BR38_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-027935.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-027932: Worklist main A7 (30-11): opened the COF purchase test data; ADDINFO-RULE-046 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-027932`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Worklist main A8 (30-11): opened the COF purchase test data; ADDINFO-RULE-051 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `129339e9`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027932** (BR38_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-027932.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): opened the COF purchase test data; ADDINFO-RULE-051 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-027934`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-027932: Worklist main A8 (30-11): opened the COF purchase test data; ADDINFO-RULE-051 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `4c3ba3cc`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027934** (BR38_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-027934.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-027932: Worklist main A8 (30-11): opened the COF purchase test data; ADDINFO-RULE-051 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-027935`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-027932: Worklist main A8 (30-11): opened the COF purchase test data; ADDINFO-RULE-051 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `f5335f49`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027935** (BR38_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-027935.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-027932: Worklist main A8 (30-11): opened the COF purchase test data; ADDINFO-RULE-051 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-027932`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Worklist main A9 (30-11): opened the COF purchase test data; ADDINFO-RULE-058 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `83a9da23`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027932** (BR38_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-027932.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): opened the COF purchase test data; ADDINFO-RULE-058 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-027934`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-027932: Worklist main A9 (30-11): opened the COF purchase test data; ADDINFO-RULE-058 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `6923bc97`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027934** (BR38_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-027934.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-027932: Worklist main A9 (30-11): opened the COF purchase test data; ADDINFO-RULE-058 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-027935`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-027932: Worklist main A9 (30-11): opened the COF purchase test data; ADDINFO-RULE-058 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `9964caaf`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027935** (BR38_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-027935.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-027932: Worklist main A9 (30-11): opened the COF purchase test data; ADDINFO-RULE-058 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-027932`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Worklist main A10 (30-11): opened the COF purchase test data; ADDINFO-RULE-060 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `cbcb2b44`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027932** (BR38_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-027932.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): opened the COF purchase test data; ADDINFO-RULE-060 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-027934`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-027932: Worklist main A10 (30-11): opened the COF purchase test data; ADDINFO-RULE-060 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `91ccb1f9`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027934** (BR38_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-027934.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-027932: Worklist main A10 (30-11): opened the COF purchase test data; ADDINFO-RULE-060 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-027935`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-027932: Worklist main A10 (30-11): opened the COF purchase test data; ADDINFO-RULE-060 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `8816bcbb`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027935** (BR38_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-027935.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-027932: Worklist main A10 (30-11): opened the COF purchase test data; ADDINFO-RULE-060 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-027932`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Worklist main A11 (30-11): opened the COF purchase test data; ADDINFO-RULE-061 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `5eef865e`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027932** (BR38_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-027932.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): opened the COF purchase test data; ADDINFO-RULE-061 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-027934`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-027932: Worklist main A11 (30-11): opened the COF purchase test data; ADDINFO-RULE-061 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `ee72e7fa`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027934** (BR38_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-027934.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-027932: Worklist main A11 (30-11): opened the COF purchase test data; ADDINFO-RULE-061 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-027935`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-027932: Worklist main A11 (30-11): opened the COF purchase test data; ADDINFO-RULE-061 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `16fe682a`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027935** (BR38_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-027935.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-027932: Worklist main A11 (30-11): opened the COF purchase test data; ADDINFO-RULE-061 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-027932`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Worklist main A12 (30-11): opened the COF purchase test data; ADDINFO-RULE-062 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `8bcdc9fb`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027932** (BR38_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-027932.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): opened the COF purchase test data; ADDINFO-RULE-062 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

**Main**<br>`TC-027934`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-027932: Worklist main A12 (30-11): opened the COF purchase test data; ADDINFO-RULE-062 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `a1580b57`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027934** (BR38_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-027934.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-027932: Worklist main A12 (30-11): opened the COF purchase test data; ADDINFO-RULE-062 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

30

</td>
<td align="left" valign="top">

**Main**<br>`TC-027935`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-027932: Worklist main A12 (30-11): opened the COF purchase test data; ADDINFO-RULE-062 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `758e81bc`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027935** (BR38_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-027935.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-027932: Worklist main A12 (30-11): opened the COF purchase test data; ADDINFO-RULE-062 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

31

</td>
<td align="left" valign="top">

**Main**<br>`TC-027932`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Worklist main A13 (30-11): opened the COF purchase test data; ADDINFO-RULE-063 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `b1bbd666`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027932** (BR38_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-027932.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): opened the COF purchase test data; ADDINFO-RULE-063 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

32

</td>
<td align="left" valign="top">

**Main**<br>`TC-027934`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-027932: Worklist main A13 (30-11): opened the COF purchase test data; ADDINFO-RULE-063 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `bc370bcc`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027934** (BR38_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-027934.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-027932: Worklist main A13 (30-11): opened the COF purchase test data; ADDINFO-RULE-063 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

33

</td>
<td align="left" valign="top">

**Main**<br>`TC-027935`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-027932: Worklist main A13 (30-11): opened the COF purchase test data; ADDINFO-RULE-063 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `b5b402f7`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027935** (BR38_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-027935.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-027932: Worklist main A13 (30-11): opened the COF purchase test data; ADDINFO-RULE-063 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

34

</td>
<td align="left" valign="top">

**Main**<br>`TC-028003`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals Request: card bucket count/amount does not match the transactions of the flow.**<br><br>Worklist main C3 (30-11): opened TC-028003 (Merchandise Return 1500, Void of a Merchandise Return, totals); the totals rule gives Purchase/Reversal/Return/Account Verify effects but not the bucket effect of a Void of a Merchandise Return (the sidecar says 'no stated bucket effect') - NEEDS_SME.<br><br>**Action:** validator: EF bucket nets to zero and is left out<br><br>**Recorded review:** `6ddb559a`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028003** (BR38_TS9_TC6)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return → Void of a Merchandise Return → Totals Request<br>**File:** `TD-TC-028003.step1.return.json`, `TD-TC-028003.step2.void-return.json`, `TD-TC-028003.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 → EF bucket`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): opened TC-028003 (Merchandise Return 1500, Void of a Merchandise Return, totals); the totals rule gives Purchase/Reversal/Return/Account Verify effects but not the bucket effect of a Void of a Merchandise Return (the sidecar says 'no stated bucket effect') - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** validator: EF bucket nets to zero and is left out

</td>
</tr>
<tr>
<td align="left" valign="top">

35

</td>
<td align="left" valign="top">

**Main**<br>`TC-027831`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened TC-027831; the test accepts several response codes without a stated host setup - per precedent (G-14) this is a point for BUYPASS/SME.<br><br>**Action:** one stated Response Code<br><br>**Recorded review:** `50a60908`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027831** (BR38_TS3_TC33)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-027831.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC-027831; the test accepts several response codes without a stated host setup - per precedent (G-14) this is a point for BUYPASS/SME. ⚠️<br><br>**Step 4: Action.** one stated Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

36

</td>
<td align="left" valign="top">

**Main**<br>`TC-027932`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TC-027932 (Table 005 = 101, COF); the Element 12 rules give MMYY for keyed cards only and no rule states the expiry format for entry mode 10 on this card - NEEDS_SME.<br><br>**Action:** expiry format for stored credentials (entry mode 10) - not stated<br><br>**Recorded review:** `cd9e8f16`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027932** (BR38_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-027932.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Card Discretionary Block Data`<br><br>**Step 2: What the test data sends / setup.** `0528` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TC-027932 (Table 005 = 101, COF); the Element 12 rules give MMYY for keyed cards only and no rule states the expiry format for entry mode 10 on this card - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** expiry format for stored credentials (entry mode 10) - not stated

</td>
</tr>
<tr>
<td align="left" valign="top">

37

</td>
<td align="left" valign="top">

**Main**<br>`TC-028004`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C9 (30-11): opened TC-028004 (Merchandise Return then totals); the return makes the bucket amount negative and ATL105 states no sign representation (the sidecar says so too) - NEEDS_SME.<br><br>**Action:** negative net amount representation - not stated<br><br>**Recorded review:** `cf8310c6`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028004** (BR38_TS9_TC7)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-028004.step1.return.json`, `TD-TC-028004.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 → Card Type Total Amount`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TC-028004 (Merchandise Return then totals); the return makes the bucket amount negative and ATL105 states no sign representation (the sidecar says so too) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** negative net amount representation - not stated

</td>
</tr>
<tr>
<td align="left" valign="top">

38

</td>
<td align="left" valign="top">

**25 TCs** (Main)<br>TC-027735 → TD-TC-027735.step1.purchase.json, TD-TC-027735.step2.timeout-reversal.json<br>TC-027770 → TD-TC-027770.step1.purchase.json, TD-TC-027770.step2.reversal.json<br>TC-027772 → TD-TC-027772.step1.purchase.json, TD-TC-027772.step2.timeout-reversal.json<br>TC-027806 → TD-TC-027806.step1.purchase.json, TD-TC-027806.step2.reversal.json<br>TC-027808 → TD-TC-027808.step1.purchase.json, TD-TC-027808.step2.timeout-reversal.json<br>TC-027845 → TD-TC-027845.step1.purchase.json, TD-TC-027845.step2.reversal.json<br>TC-027847 → TD-TC-027847.step1.purchase.json, TD-TC-027847.step2.timeout-reversal.json<br>TC-027878 → TD-TC-027878.step1.purchase.json, TD-TC-027878.step2.reversal.json<br>TC-027880 → TD-TC-027880.step1.purchase.json, TD-TC-027880.step2.timeout-reversal.json<br>TC-027911 → TD-TC-027911.step1.purchase.json, TD-TC-027911.step2.reversal.json<br>TC-027913 → TD-TC-027913.step1.purchase.json, TD-TC-027913.step2.timeout-reversal.json<br>TC-027944 → TD-TC-027944.step1.purchase.json, TD-TC-027944.step2.reversal.json<br>TC-027946 → TD-TC-027946.step1.purchase.json, TD-TC-027946.step2.timeout-reversal.json<br>TC-027977 → TD-TC-027977.step1.purchase.json, TD-TC-027977.step2.reversal.json<br>TC-027979 → TD-TC-027979.step1.purchase.json, TD-TC-027979.step2.timeout-reversal.json<br>TC-028000 → TD-TC-028000.step1.return.json, TD-TC-028000.step2.void-return.json<br>TC-028009 → TD-TC-028009.step1.return.json, TD-TC-028009.step2.void-return.json<br>TC-028019 → TD-TC-028019.step1.return.json, TD-TC-028019.step2.void-return.json<br>TC-028027 → TD-TC-028027.step1.return.json, TD-TC-028027.step2.void-return.json<br>TC-028035 → TD-TC-028035.step1.return.json, TD-TC-028035.step2.void-return.json<br>TC-028043 → TD-TC-028043.step1.return.json, TD-TC-028043.step2.void-return.json<br>TC-028051 → TD-TC-028051.step1.return.json, TD-TC-028051.step2.void-return.json<br>TC-028059 → TD-TC-028059.step1.return.json, TD-TC-028059.step2.void-return.json<br>TC-028131 → TD-TC-028131.json<br>TC-028138 → TD-TC-028138.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027735** (BR38_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-027735.step1.purchase.json`, `TD-TC-027735.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-027735.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

39

</td>
<td align="left" valign="top">

**Main**<br>`TC-027732`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened TC-027732; card type 073 is 'EBT food stamps' in Appendix E 2b (code E-2b 073) and fits this A Toda Hora EBT BR; no rule requires 020 Credit, so the Prompt Code finding is a false positive.<br><br>**Conclusion:** validator expects card type 020 (Credit)<br><br>**Recorded review:** `7b85f9e1`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027732** (BR38_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-027732.step1.purchase.json`, `TD-TC-027732.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Prompt Code (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0073` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TC-027732; card type 073 is 'EBT food stamps' in Appendix E 2b (code E-2b 073) and fits this A Toda Hora EBT BR; no rule requires 020 Credit, so the Prompt Code finding is a false positive.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator expects card type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

40

</td>
<td align="left" valign="top">

**Main**<br>`TC-027830`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TC-027830 and ATL105 2026-3 PDF p.112; Section 10.5.3 lists the transactions supported for EBT processing and Mail/Phone Reversal is not among them - the validator cited the credit list (10.1.2), so the negative premise is grounded and the finding is wrong.<br><br>**Conclusion:** premise stated in ATL105<br><br>**Recorded review:** `38990e8c`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027830** (BR38_TS3_TC32)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 A Toda Hora Banco Popular EBT card (transaction not supported) → declined<br>**File:** `TD-TC-027830.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal declared not supported` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TC-027830 and ATL105 2026-3 PDF p.112; Section 10.5.3 lists the transactions supported for EBT processing and Mail/Phone Reversal is not among them - the validator cited the credit list (10.1.2), so the negative premise is grounded and the finding is wrong.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** premise stated in ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

41

</td>
<td align="left" valign="top">

**Main**<br>`TC-027720`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): opened TC-027720; card type 073 is 'EBT food stamps' in Appendix E 2b (code E-2b 073) and fits this A Toda Hora EBT BR; no rule requires 020 Credit, so the Prompt Code finding is a false positive.<br><br>**Conclusion:** validator expects card type 020 (Credit)<br><br>**Recorded review:** `349494c1`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027720** (BR38_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-027720.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Prompt Code (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0073` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TC-027720; card type 073 is 'EBT food stamps' in Appendix E 2b (code E-2b 073) and fits this A Toda Hora EBT BR; no rule requires 020 Credit, so the Prompt Code finding is a false positive.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator expects card type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

42

</td>
<td align="left" valign="top">

**Main**<br>`TC-027733`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): opened TC-027733; step 2 sends generated Terminal Identifier JX41894821002 for the 'different terminal' test - per the recorded part D decision (ba_dev_filter C-07) this is an environment value assigned by BUYPASS for execution, not a test data defect.<br><br>**Conclusion:** a terminal set up at BUYPASS<br><br>**Recorded review:** `1c7c4e19`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_ebt/A_Toda_Hora_Banco_Popular_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027733** (BR38_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-027733.step1.purchase.json`, `TD-TC-027733.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Terminal Identifier (step 2)`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TC-027733; step 2 sends generated Terminal Identifier JX41894821002 for the 'different terminal' test - per the recorded part D decision (ba_dev_filter C-07) this is an environment value assigned by BUYPASS for execution, not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** a terminal set up at BUYPASS

</td>
</tr>
</tbody>
</table>
