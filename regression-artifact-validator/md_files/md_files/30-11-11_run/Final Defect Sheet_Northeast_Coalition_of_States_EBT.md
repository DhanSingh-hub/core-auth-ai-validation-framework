# Run Set 30-11-2026: Defect Sheet (Northeast Coalition of States EBT, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/northeast_coalition_of_states_ebt/test_cases/test_cases.jsonl>) (365 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/northeast_coalition_of_states_ebt/test_data>) (589 files)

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

**Main:** `atl105-full-generated-caaa7e8e4c`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `northeast_coalition_of_states_ebt:main:20261130-222503-91bddb` (status `finalized`)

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

**Main:** [Northeast_Coalition_of_States_EBT_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/northeast_coalition_of_states_ebt/Northeast_Coalition_of_States_EBT_Defect_Demo_Sheet.md>) · easy-read: [Northeast_Coalition_of_States_EBT_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/northeast_coalition_of_states_ebt/Northeast_Coalition_of_States_EBT_Defect_Sheet_Easy_Read.md>)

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

26-29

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

Recorded rejected findings (4 results)

</td>
<td align="left" valign="top">

26-29

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

5 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 4 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `northeast_coalition_of_states_ebt@20261130-222503-91bddb`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**53 TCs** (Main)<br>TC-040946 → TD-TC-040946.step1.purchase.json, TD-TC-040946.step2.reversal.json<br>TC-040947 → TD-TC-040947.step1.purchase.json, TD-TC-040947.step2.reversal.json<br>TC-040948 → TD-TC-040948.step1.purchase.json, TD-TC-040948.step2.timeout-reversal.json<br>TC-040949 → TD-TC-040949.step1.purchase.json, TD-TC-040949.step2.timeout-reversal.json<br>TC-040954 → TD-TC-040954.step1.purchase.json, TD-TC-040954.step2.reversal.json<br>TC-040955 → TD-TC-040955.step1.purchase.json, TD-TC-040955.step2.timeout-reversal.json<br>TC-040956 → TD-TC-040956.step1.purchase.json, TD-TC-040956.step2.timeout-reversal.json, TD-TC-040956.step3.timeout-reversal.json<br>TC-040957 → TD-TC-040957.step1.purchase.json, TD-TC-040957.step2.timeout-reversal.json<br>TC-040958 → TD-TC-040958.step1.purchase.json, TD-TC-040958.step2.timeout-reversal.json<br>TC-040959 → TD-TC-040959.step1.purchase.json, TD-TC-040959.step2.timeout-reversal.json<br>TC-040960 → TD-TC-040960.step1.purchase.json, TD-TC-040960.step2.timeout-reversal.json, TD-TC-040960.step3.timeout-reversal.json, TD-TC-040960.step4.timeout-reversal.json<br>TC-040961 → TD-TC-040961.step1.purchase.json, TD-TC-040961.step2.reversal.json, TD-TC-040961.step3.totals.json<br>TC-040979 → TD-TC-040979.step1.purchase.json, TD-TC-040979.step2.reversal.json<br>TC-040980 → TD-TC-040980.step1.purchase.json, TD-TC-040980.step2.reversal.json<br>TC-040981 → TD-TC-040981.step1.purchase.json, TD-TC-040981.step2.timeout-reversal.json<br>TC-040982 → TD-TC-040982.step1.purchase.json, TD-TC-040982.step2.timeout-reversal.json<br>TC-040987 → TD-TC-040987.step1.purchase.json, TD-TC-040987.step2.reversal.json<br>TC-040988 → TD-TC-040988.step1.purchase.json, TD-TC-040988.step2.timeout-reversal.json<br>TC-040989 → TD-TC-040989.step1.purchase.json, TD-TC-040989.step2.timeout-reversal.json, TD-TC-040989.step3.timeout-reversal.json<br>TC-040990 → TD-TC-040990.step1.purchase.json, TD-TC-040990.step2.timeout-reversal.json<br>TC-040991 → TD-TC-040991.step1.purchase.json, TD-TC-040991.step2.timeout-reversal.json<br>TC-040992 → TD-TC-040992.step1.purchase.json, TD-TC-040992.step2.timeout-reversal.json<br>TC-040993 → TD-TC-040993.step1.purchase.json, TD-TC-040993.step2.timeout-reversal.json, TD-TC-040993.step3.timeout-reversal.json, TD-TC-040993.step4.timeout-reversal.json<br>TC-040994 → TD-TC-040994.step1.purchase.json, TD-TC-040994.step2.reversal.json, TD-TC-040994.step3.totals.json<br>TC-041012 → TD-TC-041012.step1.purchase.json, TD-TC-041012.step2.reversal.json<br>TC-041013 → TD-TC-041013.step1.purchase.json, TD-TC-041013.step2.reversal.json<br>TC-041014 → TD-TC-041014.step1.purchase.json, TD-TC-041014.step2.timeout-reversal.json<br>TC-041015 → TD-TC-041015.step1.purchase.json, TD-TC-041015.step2.timeout-reversal.json<br>TC-041019 → TD-TC-041019.step1.purchase.json, TD-TC-041019.step2.reversal.json<br>TC-041020 → TD-TC-041020.step1.purchase.json, TD-TC-041020.step2.timeout-reversal.json<br>TC-041021 → TD-TC-041021.step1.purchase.json, TD-TC-041021.step2.timeout-reversal.json, TD-TC-041021.step3.timeout-reversal.json<br>TC-041022 → TD-TC-041022.step1.purchase.json, TD-TC-041022.step2.timeout-reversal.json<br>TC-041023 → TD-TC-041023.step1.purchase.json, TD-TC-041023.step2.timeout-reversal.json<br>TC-041024 → TD-TC-041024.step1.purchase.json, TD-TC-041024.step2.timeout-reversal.json<br>TC-041025 → TD-TC-041025.step1.purchase.json, TD-TC-041025.step2.timeout-reversal.json, TD-TC-041025.step3.timeout-reversal.json, TD-TC-041025.step4.timeout-reversal.json<br>TC-041026 → TD-TC-041026.step1.purchase.json, TD-TC-041026.step2.reversal.json, TD-TC-041026.step3.totals.json<br>TC-041103 → TD-TC-041103.step1.return.json, TD-TC-041103.step2.void-return.json<br>TC-041104 → TD-TC-041104.step1.return.json, TD-TC-041104.step2.void-return.json<br>TC-041105 → TD-TC-041105.step1.return.json, TD-TC-041105.step2.void-return.json<br>TC-041106 → TD-TC-041106.step1.return.json, TD-TC-041106.step2.void-return.json, TD-TC-041106.step3.void-return.json<br>TC-041107 → TD-TC-041107.step1.return.json, TD-TC-041107.step2.void-return.json, TD-TC-041107.step3.totals.json<br>TC-041111 → TD-TC-041111.step1.return.json, TD-TC-041111.step2.void-return.json<br>TC-041112 → TD-TC-041112.step1.return.json, TD-TC-041112.step2.void-return.json<br>TC-041113 → TD-TC-041113.step1.return.json, TD-TC-041113.step2.void-return.json<br>TC-041114 → TD-TC-041114.step1.return.json, TD-TC-041114.step2.void-return.json, TD-TC-041114.step3.void-return.json<br>TC-041115 → TD-TC-041115.step1.return.json, TD-TC-041115.step2.void-return.json, TD-TC-041115.step3.totals.json<br>TC-041119 → TD-TC-041119.step1.return.json, TD-TC-041119.step2.void-return.json<br>TC-041120 → TD-TC-041120.step1.return.json, TD-TC-041120.step2.void-return.json<br>TC-041121 → TD-TC-041121.step1.return.json, TD-TC-041121.step2.void-return.json<br>TC-041122 → TD-TC-041122.step1.return.json, TD-TC-041122.step2.void-return.json, TD-TC-041122.step3.void-return.json<br>TC-041123 → TD-TC-041123.step1.return.json, TD-TC-041123.step2.void-return.json, TD-TC-041123.step3.totals.json<br>TC-041178 → TD-TC-041178.step1.purchase.json, TD-TC-041178.step2.reversal.json, TD-TC-041178.step3.reversal.json<br>TC-041180 → TD-TC-041180.step1.purchase.json, TD-TC-041180.step2.reversal.json, TD-TC-041180.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-040946.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0631' (June 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3106'; the file repeats '0631', which read as YYMM is month '31' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 3106 (YYMM)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/northeast_coalition_of_states_ebt/Northeast_Coalition_of_States_EBT_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040946** (BR71_TS5_TC10)<br>**Name:** *"BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-040946.step1.purchase.json`, `TD-TC-040946.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-040946.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`108`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5532697627325664`**<br>• **Card Discretionary Block Data** = **`0631`**<br>• **Encrypted PIN Block Data** = **`5763BA867EA48EE48E16D80928527E25D2D0`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`409461`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-040946.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5532697627325664`**<br>• **Card Discretionary Block Data** = **`0631`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`E6NTQR`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-040946.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0631' (June 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3106'; the file repeats '0631', which read as YYMM is month '31' - not a valid month. ❌<br>• **Actual** = `0631` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `3106` - the expiry as YYMM (the original's MMYY `0631` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 3106 (YYMM)<br><br>**Check by hand:** step 2, [TD-TC-040946.step2.reversal.json line 15](<../../../../30_11_11_full_run/northeast_coalition_of_states_ebt/test_data/TD-TC-040946.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**87 TCs** (Main)<br>TC-040802 → TD-TC-040802.step1.purchase.json, TD-TC-040802.step2.reversal.json<br>TC-040803 → TD-TC-040803.step1.purchase.json, TD-TC-040803.step2.timeout-reversal.json<br>TC-040804 → TD-TC-040804.step1.purchase.json, TD-TC-040804.step2.timeout-reversal.json<br>TC-040811 → TD-TC-040811.step1.purchase.json, TD-TC-040811.step2.timeout-reversal.json, TD-TC-040811.step3.timeout-reversal.json<br>TC-040812 → TD-TC-040812.step1.purchase.json, TD-TC-040812.step2.timeout-reversal.json<br>TC-040838 → TD-TC-040838.step1.purchase.json, TD-TC-040838.step2.reversal.json<br>TC-040839 → TD-TC-040839.step1.purchase.json, TD-TC-040839.step2.reversal.json<br>TC-040840 → TD-TC-040840.step1.purchase.json, TD-TC-040840.step2.timeout-reversal.json<br>TC-040841 → TD-TC-040841.step1.purchase.json, TD-TC-040841.step2.timeout-reversal.json<br>TC-040849 → TD-TC-040849.step1.purchase.json, TD-TC-040849.step2.timeout-reversal.json, TD-TC-040849.step3.timeout-reversal.json<br>TC-040850 → TD-TC-040850.step1.purchase.json, TD-TC-040850.step2.timeout-reversal.json<br>TC-040874 → TD-TC-040874.step1.purchase.json, TD-TC-040874.step2.reversal.json<br>TC-040875 → TD-TC-040875.step1.purchase.json, TD-TC-040875.step2.reversal.json<br>TC-040876 → TD-TC-040876.step1.purchase.json, TD-TC-040876.step2.timeout-reversal.json<br>TC-040877 → TD-TC-040877.step1.purchase.json, TD-TC-040877.step2.timeout-reversal.json<br>TC-040884 → TD-TC-040884.step1.purchase.json, TD-TC-040884.step2.timeout-reversal.json, TD-TC-040884.step3.timeout-reversal.json<br>TC-040885 → TD-TC-040885.step1.purchase.json, TD-TC-040885.step2.timeout-reversal.json<br>TC-040899 → TD-TC-040899.json<br>TC-040913 → TD-TC-040913.step1.purchase.json, TD-TC-040913.step2.reversal.json<br>TC-040914 → TD-TC-040914.step1.purchase.json, TD-TC-040914.step2.reversal.json<br>TC-040915 → TD-TC-040915.step1.purchase.json, TD-TC-040915.step2.timeout-reversal.json<br>TC-040916 → TD-TC-040916.step1.purchase.json, TD-TC-040916.step2.timeout-reversal.json<br>TC-040923 → TD-TC-040923.step1.purchase.json, TD-TC-040923.step2.timeout-reversal.json, TD-TC-040923.step3.timeout-reversal.json<br>TC-040924 → TD-TC-040924.step1.purchase.json, TD-TC-040924.step2.timeout-reversal.json<br>TC-040946 → TD-TC-040946.step1.purchase.json, TD-TC-040946.step2.reversal.json<br>TC-040947 → TD-TC-040947.step1.purchase.json, TD-TC-040947.step2.reversal.json<br>TC-040948 → TD-TC-040948.step1.purchase.json, TD-TC-040948.step2.timeout-reversal.json<br>TC-040949 → TD-TC-040949.step1.purchase.json, TD-TC-040949.step2.timeout-reversal.json<br>TC-040956 → TD-TC-040956.step1.purchase.json, TD-TC-040956.step2.timeout-reversal.json, TD-TC-040956.step3.timeout-reversal.json<br>TC-040957 → TD-TC-040957.step1.purchase.json, TD-TC-040957.step2.timeout-reversal.json<br>TC-040979 → TD-TC-040979.step1.purchase.json, TD-TC-040979.step2.reversal.json<br>TC-040980 → TD-TC-040980.step1.purchase.json, TD-TC-040980.step2.reversal.json<br>TC-040981 → TD-TC-040981.step1.purchase.json, TD-TC-040981.step2.timeout-reversal.json<br>TC-040982 → TD-TC-040982.step1.purchase.json, TD-TC-040982.step2.timeout-reversal.json<br>TC-040989 → TD-TC-040989.step1.purchase.json, TD-TC-040989.step2.timeout-reversal.json, TD-TC-040989.step3.timeout-reversal.json<br>TC-040990 → TD-TC-040990.step1.purchase.json, TD-TC-040990.step2.timeout-reversal.json<br>TC-041012 → TD-TC-041012.step1.purchase.json, TD-TC-041012.step2.reversal.json<br>TC-041013 → TD-TC-041013.step1.purchase.json, TD-TC-041013.step2.reversal.json<br>TC-041014 → TD-TC-041014.step1.purchase.json, TD-TC-041014.step2.timeout-reversal.json<br>TC-041015 → TD-TC-041015.step1.purchase.json, TD-TC-041015.step2.timeout-reversal.json<br>TC-041021 → TD-TC-041021.step1.purchase.json, TD-TC-041021.step2.timeout-reversal.json, TD-TC-041021.step3.timeout-reversal.json<br>TC-041022 → TD-TC-041022.step1.purchase.json, TD-TC-041022.step2.timeout-reversal.json<br>TC-041045 → TD-TC-041045.step1.purchase.json, TD-TC-041045.step2.reversal.json<br>TC-041046 → TD-TC-041046.step1.purchase.json, TD-TC-041046.step2.reversal.json<br>TC-041047 → TD-TC-041047.step1.purchase.json, TD-TC-041047.step2.timeout-reversal.json<br>TC-041048 → TD-TC-041048.step1.purchase.json, TD-TC-041048.step2.timeout-reversal.json<br>TC-041055 → TD-TC-041055.step1.purchase.json, TD-TC-041055.step2.timeout-reversal.json, TD-TC-041055.step3.timeout-reversal.json<br>TC-041056 → TD-TC-041056.step1.purchase.json, TD-TC-041056.step2.timeout-reversal.json<br>TC-041068 → TD-TC-041068.step1.return.json, TD-TC-041068.step2.void-return.json<br>TC-041069 → TD-TC-041069.step1.return.json, TD-TC-041069.step2.void-return.json<br>TC-041071 → TD-TC-041071.step1.return.json, TD-TC-041071.step2.void-return.json, TD-TC-041071.step3.void-return.json<br>TC-041077 → TD-TC-041077.step1.return.json, TD-TC-041077.step2.void-return.json<br>TC-041078 → TD-TC-041078.step1.return.json, TD-TC-041078.step2.void-return.json<br>TC-041080 → TD-TC-041080.step1.return.json, TD-TC-041080.step2.void-return.json, TD-TC-041080.step3.void-return.json<br>TC-041087 → TD-TC-041087.step1.return.json, TD-TC-041087.step2.void-return.json<br>TC-041088 → TD-TC-041088.step1.return.json, TD-TC-041088.step2.void-return.json<br>TC-041090 → TD-TC-041090.step1.return.json, TD-TC-041090.step2.void-return.json, TD-TC-041090.step3.void-return.json<br>TC-041095 → TD-TC-041095.step1.return.json, TD-TC-041095.step2.void-return.json<br>TC-041096 → TD-TC-041096.step1.return.json, TD-TC-041096.step2.void-return.json<br>TC-041098 → TD-TC-041098.step1.return.json, TD-TC-041098.step2.void-return.json, TD-TC-041098.step3.void-return.json<br>TC-041103 → TD-TC-041103.step1.return.json, TD-TC-041103.step2.void-return.json<br>TC-041104 → TD-TC-041104.step1.return.json, TD-TC-041104.step2.void-return.json<br>TC-041106 → TD-TC-041106.step1.return.json, TD-TC-041106.step2.void-return.json, TD-TC-041106.step3.void-return.json<br>TC-041111 → TD-TC-041111.step1.return.json, TD-TC-041111.step2.void-return.json<br>TC-041112 → TD-TC-041112.step1.return.json, TD-TC-041112.step2.void-return.json<br>TC-041114 → TD-TC-041114.step1.return.json, TD-TC-041114.step2.void-return.json, TD-TC-041114.step3.void-return.json<br>TC-041119 → TD-TC-041119.step1.return.json, TD-TC-041119.step2.void-return.json<br>TC-041120 → TD-TC-041120.step1.return.json, TD-TC-041120.step2.void-return.json<br>TC-041122 → TD-TC-041122.step1.return.json, TD-TC-041122.step2.void-return.json, TD-TC-041122.step3.void-return.json<br>TC-041127 → TD-TC-041127.step1.return.json, TD-TC-041127.step2.void-return.json<br>TC-041128 → TD-TC-041128.step1.return.json, TD-TC-041128.step2.void-return.json<br>TC-041130 → TD-TC-041130.step1.return.json, TD-TC-041130.step2.void-return.json, TD-TC-041130.step3.void-return.json<br>TC-041168 → TD-TC-041168.step1.purchase.json, TD-TC-041168.step2.reversal.json, TD-TC-041168.step3.reversal.json<br>TC-041171 → TD-TC-041171.step1.purchase.json, TD-TC-041171.step2.reversal.json, TD-TC-041171.step3.reversal.json<br>TC-041174 → TD-TC-041174.step1.purchase.json, TD-TC-041174.step2.reversal.json, TD-TC-041174.step3.reversal.json<br>TC-041176 → TD-TC-041176.step1.purchase.json, TD-TC-041176.step2.reversal.json, TD-TC-041176.step3.reversal.json<br>TC-041178 → TD-TC-041178.step1.purchase.json, TD-TC-041178.step2.reversal.json, TD-TC-041178.step3.reversal.json<br>TC-041180 → TD-TC-041180.step1.purchase.json, TD-TC-041180.step2.reversal.json, TD-TC-041180.step3.reversal.json<br>TC-041182 → TD-TC-041182.step1.purchase.json, TD-TC-041182.step2.reversal.json, TD-TC-041182.step3.reversal.json<br>TC-041197 → TD-TC-041197.json<br>TC-041198 → TD-TC-041198.json<br>TC-041199 → TD-TC-041199.json<br>TC-041200 → TD-TC-041200.json<br>TC-041201 → TD-TC-041201.json<br>TC-041202 → TD-TC-041202.json<br>TC-041203 → TD-TC-041203.json<br>TC-041208 → TD-TC-041208.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0073' has Card Type '073', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-040801.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/northeast_coalition_of_states_ebt/Northeast_Coalition_of_States_EBT_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040802** (BR71_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-040802.step1.purchase.json`, `TD-TC-040802.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-040802.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073` ⚠️<br>• **Account Number** = **`5561744444688520`**<br>• **Card Discretionary Block Data** = **`32092010824109278810`**<br>• **Encrypted PIN Block Data** = **`08FFA9DD3A121A266449D0DA1EC13906B43D`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`408021`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-040802.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5561744444688520`**<br>• **Card Discretionary Block Data** = **`3209`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`408021`**<br>• **Approval Number** = **`C4WXKC`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0073' has Card Type '073', not 020 (Credit). ⚠️<br>• **Actual** = `0073` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-040802.step1.purchase.json line 10](<../../../../30_11_11_full_run/northeast_coalition_of_states_ebt/test_data/TD-TC-040802.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**9 TCs** (Main)<br>TC-041012 → TD-TC-041012.step1.purchase.json, TD-TC-041012.step2.reversal.json<br>TC-041013 → TD-TC-041013.step1.purchase.json, TD-TC-041013.step2.reversal.json<br>TC-041014 → TD-TC-041014.step1.purchase.json, TD-TC-041014.step2.timeout-reversal.json<br>TC-041015 → TD-TC-041015.step1.purchase.json, TD-TC-041015.step2.timeout-reversal.json<br>TC-041021 → TD-TC-041021.step1.purchase.json, TD-TC-041021.step2.timeout-reversal.json, TD-TC-041021.step3.timeout-reversal.json<br>TC-041022 → TD-TC-041022.step1.purchase.json, TD-TC-041022.step2.timeout-reversal.json<br>TC-041119 → TD-TC-041119.step1.return.json, TD-TC-041119.step2.void-return.json<br>TC-041120 → TD-TC-041120.step1.return.json, TD-TC-041120.step2.void-return.json<br>TC-041122 → TD-TC-041122.step1.return.json, TD-TC-041122.step2.void-return.json, TD-TC-041122.step3.void-return.json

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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/northeast_coalition_of_states_ebt/Northeast_Coalition_of_States_EBT_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041012** (BR71_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-041012.step1.purchase.json`, `TD-TC-041012.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-041012.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`108`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5564146061916290`**<br>• **Card Discretionary Block Data** = **`0829`**<br>• **Encrypted PIN Block Data** = **`51B91A6C5B6263BCCDE8269C75D929C91694`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`410121`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-041012.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5564146061916290`**<br>• **Card Discretionary Block Data** = **`0829`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`HXJSRM`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-041012.step1.purchase.json line 27](<../../../../30_11_11_full_run/northeast_coalition_of_states_ebt/test_data/TD-TC-041012.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**7 TCs** (Main)<br>TC-041081 → TD-TC-041081.step1.return.json, TD-TC-041081.step2.void-return.json, TD-TC-041081.step3.totals.json<br>TC-041091 → TD-TC-041091.step1.return.json, TD-TC-041091.step2.void-return.json, TD-TC-041091.step3.totals.json<br>TC-041099 → TD-TC-041099.step1.return.json, TD-TC-041099.step2.void-return.json, TD-TC-041099.step3.totals.json<br>TC-041107 → TD-TC-041107.step1.return.json, TD-TC-041107.step2.void-return.json, TD-TC-041107.step3.totals.json<br>TC-041115 → TD-TC-041115.step1.return.json, TD-TC-041115.step2.void-return.json, TD-TC-041115.step3.totals.json<br>TC-041123 → TD-TC-041123.step1.return.json, TD-TC-041123.step2.void-return.json, TD-TC-041123.step3.totals.json<br>TC-041131 → TD-TC-041131.step1.return.json, TD-TC-041131.step2.void-return.json, TD-TC-041131.step3.totals.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>**What the checker reports:** Section 9.2 counts each approved transaction into its card bucket: step 1 return $15.00: count +1, amount -$15.00; step 2 void return $15.00: count -1, amount +$15.00. The EF bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-041072.<br><br>**Fix:** Leave out the EF bucket and send Grand Total 00000000<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/northeast_coalition_of_states_ebt/Northeast_Coalition_of_States_EBT_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041081** (BR71_TS10_TC6)<br>**Name:** *"BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return → Void of a Merchandise Return → Totals Request<br>**File:** `TD-TC-041081.step1.return.json`, `TD-TC-041081.step2.void-return.json`, `TD-TC-041081.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-041081.step1.return.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `7` + `073`<br>• **Account Number** = **`5533068960154864`**<br>• **Card Discretionary Block Data** = **`32022010024703086710`**<br>• **Encrypted PIN Block Data** = **`D7C4E18B782403CFE7313D546DC52E7AE474`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`410811`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-041081.step2.void-return.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `U` + `073`<br>• **Account Number** = **`5533068960154864`**<br>• **Card Discretionary Block Data** = **`3202`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`410811`**<br>• **Approval Number** = **`1GI05D`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-041081.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`ZWIHXOPP`**<br>• **Software Version** = **`X13IB415`**<br>• **Firmware Version** = **`3K8B7LVJ`**<br>• **Sequence Number** = **`410812`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`EF  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`**<br><br>**The question.** Section 9.2 counts each approved transaction into its card bucket: step 1 return $15.00: count +1, amount -$15.00; step 2 void return $15.00: count -1, amount +$15.00. The EF bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. ⚠️<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ⚠️<br>• **Expected** = Leave out the EF bucket and send Grand Total 00000000<br><br>**Corrected version.** Leave out the EF bucket and send Grand Total 00000000<br><br>**Check by hand:** step 3, [TD-TC-041081.step3.totals.json line 5](<../../../../30_11_11_full_run/northeast_coalition_of_states_ebt/test_data/TD-TC-041081.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**274 TCs** (Main)<br>TC-040790 → TD-TC-040790.json<br>TC-040791 → TD-TC-040791.json<br>TC-040792 → TD-TC-040792.json<br>TC-040793 → TD-TC-040793.json<br>TC-040794 → TD-TC-040794.json<br>TC-040795 → TD-TC-040795.json<br>TC-040796 → TD-TC-040796.json<br>TC-040797 → TD-TC-040797.json<br>TC-040798 → TD-TC-040798.json<br>TC-040799 → TD-TC-040799.json<br>TC-040800 → TD-TC-040800.json<br>TC-040805 → TD-TC-040805.json<br>TC-040806 → TD-TC-040806.json<br>TC-040807 → TD-TC-040807.json<br>TC-040808 → TD-TC-040808.json<br>TC-040809 → TD-TC-040809.step1.purchase.json, TD-TC-040809.step2.reversal.json<br>TC-040810 → TD-TC-040810.step1.purchase.json, TD-TC-040810.step2.timeout-reversal.json<br>TC-040813 → TD-TC-040813.step1.purchase.json, TD-TC-040813.step2.timeout-reversal.json<br>TC-040814 → TD-TC-040814.step1.purchase.json, TD-TC-040814.step2.timeout-reversal.json<br>TC-040815 → TD-TC-040815.step1.purchase.json, TD-TC-040815.step2.timeout-reversal.json, TD-TC-040815.step3.timeout-reversal.json, TD-TC-040815.step4.timeout-reversal.json<br>TC-040816 → TD-TC-040816.step1.purchase.json, TD-TC-040816.step2.reversal.json, TD-TC-040816.step3.totals.json<br>TC-040817 → TD-TC-040817.step1.purchase.json, TD-TC-040817.step2.totals.json<br>TC-040818 → TD-TC-040818.json<br>TC-040819 → TD-TC-040819.json<br>TC-040820 → TD-TC-040820.json<br>TC-040821 → TD-TC-040821.json<br>TC-040822 → TD-TC-040822.json<br>TC-040823 → TD-TC-040823.json<br>TC-040825 → TD-TC-040825.json<br>TC-040826 → TD-TC-040826.json<br>TC-040827 → TD-TC-040827.json<br>TC-040828 → TD-TC-040828.json<br>TC-040829 → TD-TC-040829.json<br>TC-040830 → TD-TC-040830.json<br>TC-040831 → TD-TC-040831.json<br>TC-040832 → TD-TC-040832.json<br>TC-040833 → TD-TC-040833.json<br>TC-040834 → TD-TC-040834.json<br>TC-040835 → TD-TC-040835.json<br>TC-040836 → TD-TC-040836.json<br>TC-040837 → TD-TC-040837.json<br>TC-040842 → TD-TC-040842.json<br>TC-040843 → TD-TC-040843.json<br>TC-040844 → TD-TC-040844.json<br>TC-040845 → TD-TC-040845.json<br>TC-040846 → TD-TC-040846.json<br>TC-040847 → TD-TC-040847.step1.purchase.json, TD-TC-040847.step2.reversal.json<br>TC-040848 → TD-TC-040848.step1.purchase.json, TD-TC-040848.step2.timeout-reversal.json<br>TC-040851 → TD-TC-040851.step1.purchase.json, TD-TC-040851.step2.timeout-reversal.json<br>TC-040852 → TD-TC-040852.step1.purchase.json, TD-TC-040852.step2.timeout-reversal.json<br>TC-040853 → TD-TC-040853.step1.purchase.json, TD-TC-040853.step2.timeout-reversal.json, TD-TC-040853.step3.timeout-reversal.json, TD-TC-040853.step4.timeout-reversal.json<br>TC-040854 → TD-TC-040854.step1.purchase.json, TD-TC-040854.step2.reversal.json, TD-TC-040854.step3.totals.json<br>TC-040855 → TD-TC-040855.step1.purchase.json, TD-TC-040855.step2.totals.json<br>TC-040856 → TD-TC-040856.json<br>TC-040857 → TD-TC-040857.json<br>TC-040858 → TD-TC-040858.json<br>TC-040859 → TD-TC-040859.json<br>TC-040861 → TD-TC-040861.json<br>TC-040862 → TD-TC-040862.step1.purchase.json, TD-TC-040862.step2.reversal.json<br>TC-040863 → TD-TC-040863.json<br>TC-040865 → TD-TC-040865.json<br>TC-040866 → TD-TC-040866.json<br>TC-040867 → TD-TC-040867.json<br>TC-040868 → TD-TC-040868.json<br>TC-040870 → TD-TC-040870.json<br>TC-040871 → TD-TC-040871.json<br>TC-040872 → TD-TC-040872.json<br>TC-040873 → TD-TC-040873.json<br>TC-040878 → TD-TC-040878.json<br>TC-040880 → TD-TC-040880.json<br>TC-040881 → TD-TC-040881.json<br>TC-040882 → TD-TC-040882.step1.purchase.json, TD-TC-040882.step2.reversal.json<br>TC-040883 → TD-TC-040883.step1.purchase.json, TD-TC-040883.step2.timeout-reversal.json<br>TC-040886 → TD-TC-040886.step1.purchase.json, TD-TC-040886.step2.timeout-reversal.json<br>TC-040887 → TD-TC-040887.step1.purchase.json, TD-TC-040887.step2.timeout-reversal.json<br>TC-040888 → TD-TC-040888.step1.purchase.json, TD-TC-040888.step2.timeout-reversal.json, TD-TC-040888.step3.timeout-reversal.json, TD-TC-040888.step4.timeout-reversal.json<br>TC-040889 → TD-TC-040889.step1.purchase.json, TD-TC-040889.step2.reversal.json, TD-TC-040889.step3.totals.json<br>TC-040890 → TD-TC-040890.step1.purchase.json, TD-TC-040890.step2.totals.json<br>TC-040892 → TD-TC-040892.json<br>TC-040893 → TD-TC-040893.json<br>TC-040896 → TD-TC-040896.json<br>TC-040897 → TD-TC-040897.json<br>TC-040898 → TD-TC-040898.json<br>TC-040900 → TD-TC-040900.json<br>TC-040901 → TD-TC-040901.json<br>TC-040902 → TD-TC-040902.json<br>TC-040904 → TD-TC-040904.json<br>TC-040905 → TD-TC-040905.json<br>TC-040906 → TD-TC-040906.json<br>TC-040907 → TD-TC-040907.json<br>TC-040909 → TD-TC-040909.json<br>TC-040910 → TD-TC-040910.json<br>TC-040911 → TD-TC-040911.json<br>TC-040912 → TD-TC-040912.json<br>TC-040917 → TD-TC-040917.json<br>TC-040919 → TD-TC-040919.json<br>TC-040920 → TD-TC-040920.json<br>TC-040921 → TD-TC-040921.step1.purchase.json, TD-TC-040921.step2.reversal.json<br>TC-040922 → TD-TC-040922.step1.purchase.json, TD-TC-040922.step2.timeout-reversal.json<br>TC-040925 → TD-TC-040925.step1.purchase.json, TD-TC-040925.step2.timeout-reversal.json<br>TC-040926 → TD-TC-040926.step1.purchase.json, TD-TC-040926.step2.timeout-reversal.json<br>TC-040927 → TD-TC-040927.step1.purchase.json, TD-TC-040927.step2.timeout-reversal.json, TD-TC-040927.step3.timeout-reversal.json, TD-TC-040927.step4.timeout-reversal.json<br>TC-040928 → TD-TC-040928.step1.purchase.json, TD-TC-040928.step2.reversal.json, TD-TC-040928.step3.totals.json<br>TC-040929 → TD-TC-040929.step1.purchase.json, TD-TC-040929.step2.totals.json<br>TC-040931 → TD-TC-040931.json<br>TC-040932 → TD-TC-040932.json<br>TC-040935 → TD-TC-040935.json<br>TC-040937 → TD-TC-040937.json<br>TC-040938 → TD-TC-040938.json<br>TC-040939 → TD-TC-040939.json<br>TC-040940 → TD-TC-040940.json<br>TC-040942 → TD-TC-040942.json<br>TC-040943 → TD-TC-040943.json<br>TC-040944 → TD-TC-040944.json<br>TC-040945 → TD-TC-040945.json<br>TC-040950 → TD-TC-040950.json<br>TC-040952 → TD-TC-040952.json<br>TC-040953 → TD-TC-040953.json<br>TC-040954 → TD-TC-040954.step1.purchase.json, TD-TC-040954.step2.reversal.json<br>TC-040955 → TD-TC-040955.step1.purchase.json, TD-TC-040955.step2.timeout-reversal.json<br>TC-040958 → TD-TC-040958.step1.purchase.json, TD-TC-040958.step2.timeout-reversal.json<br>TC-040959 → TD-TC-040959.step1.purchase.json, TD-TC-040959.step2.timeout-reversal.json<br>TC-040960 → TD-TC-040960.step1.purchase.json, TD-TC-040960.step2.timeout-reversal.json, TD-TC-040960.step3.timeout-reversal.json, TD-TC-040960.step4.timeout-reversal.json<br>TC-040961 → TD-TC-040961.step1.purchase.json, TD-TC-040961.step2.reversal.json, TD-TC-040961.step3.totals.json<br>TC-040962 → TD-TC-040962.step1.purchase.json, TD-TC-040962.step2.totals.json<br>TC-040964 → TD-TC-040964.json<br>TC-040965 → TD-TC-040965.json<br>TC-040968 → TD-TC-040968.json<br>TC-040970 → TD-TC-040970.json<br>TC-040971 → TD-TC-040971.json<br>TC-040972 → TD-TC-040972.json<br>TC-040973 → TD-TC-040973.json<br>TC-040975 → TD-TC-040975.json<br>TC-040976 → TD-TC-040976.json<br>TC-040977 → TD-TC-040977.json<br>TC-040978 → TD-TC-040978.json<br>TC-040983 → TD-TC-040983.json<br>TC-040985 → TD-TC-040985.json<br>TC-040986 → TD-TC-040986.json<br>TC-040987 → TD-TC-040987.step1.purchase.json, TD-TC-040987.step2.reversal.json<br>TC-040988 → TD-TC-040988.step1.purchase.json, TD-TC-040988.step2.timeout-reversal.json<br>TC-040991 → TD-TC-040991.step1.purchase.json, TD-TC-040991.step2.timeout-reversal.json<br>TC-040992 → TD-TC-040992.step1.purchase.json, TD-TC-040992.step2.timeout-reversal.json<br>TC-040993 → TD-TC-040993.step1.purchase.json, TD-TC-040993.step2.timeout-reversal.json, TD-TC-040993.step3.timeout-reversal.json, TD-TC-040993.step4.timeout-reversal.json<br>TC-040994 → TD-TC-040994.step1.purchase.json, TD-TC-040994.step2.reversal.json, TD-TC-040994.step3.totals.json<br>TC-040995 → TD-TC-040995.step1.purchase.json, TD-TC-040995.step2.totals.json<br>TC-040997 → TD-TC-040997.json<br>TC-040998 → TD-TC-040998.json<br>TC-041001 → TD-TC-041001.json<br>TC-041003 → TD-TC-041003.json<br>TC-041004 → TD-TC-041004.json<br>TC-041005 → TD-TC-041005.json<br>TC-041006 → TD-TC-041006.json<br>TC-041008 → TD-TC-041008.json<br>TC-041009 → TD-TC-041009.json<br>TC-041010 → TD-TC-041010.json<br>TC-041011 → TD-TC-041011.json<br>TC-041016 → TD-TC-041016.json<br>TC-041017 → TD-TC-041017.json<br>TC-041018 → TD-TC-041018.json<br>TC-041019 → TD-TC-041019.step1.purchase.json, TD-TC-041019.step2.reversal.json<br>TC-041020 → TD-TC-041020.step1.purchase.json, TD-TC-041020.step2.timeout-reversal.json<br>TC-041023 → TD-TC-041023.step1.purchase.json, TD-TC-041023.step2.timeout-reversal.json<br>TC-041024 → TD-TC-041024.step1.purchase.json, TD-TC-041024.step2.timeout-reversal.json<br>TC-041025 → TD-TC-041025.step1.purchase.json, TD-TC-041025.step2.timeout-reversal.json, TD-TC-041025.step3.timeout-reversal.json, TD-TC-041025.step4.timeout-reversal.json<br>TC-041026 → TD-TC-041026.step1.purchase.json, TD-TC-041026.step2.reversal.json, TD-TC-041026.step3.totals.json<br>TC-041027 → TD-TC-041027.step1.purchase.json, TD-TC-041027.step2.totals.json<br>TC-041028 → TD-TC-041028.json<br>TC-041029 → TD-TC-041029.json<br>TC-041033 → TD-TC-041033.json<br>TC-041034 → TD-TC-041034.json<br>TC-041036 → TD-TC-041036.json<br>TC-041037 → TD-TC-041037.json<br>TC-041038 → TD-TC-041038.json<br>TC-041039 → TD-TC-041039.json<br>TC-041041 → TD-TC-041041.json<br>TC-041042 → TD-TC-041042.json<br>TC-041043 → TD-TC-041043.json<br>TC-041044 → TD-TC-041044.json<br>TC-041049 → TD-TC-041049.json<br>TC-041051 → TD-TC-041051.json<br>TC-041052 → TD-TC-041052.json<br>TC-041053 → TD-TC-041053.step1.purchase.json, TD-TC-041053.step2.reversal.json<br>TC-041054 → TD-TC-041054.step1.purchase.json, TD-TC-041054.step2.timeout-reversal.json<br>TC-041057 → TD-TC-041057.step1.purchase.json, TD-TC-041057.step2.timeout-reversal.json<br>TC-041058 → TD-TC-041058.step1.purchase.json, TD-TC-041058.step2.timeout-reversal.json<br>TC-041059 → TD-TC-041059.step1.purchase.json, TD-TC-041059.step2.timeout-reversal.json, TD-TC-041059.step3.timeout-reversal.json, TD-TC-041059.step4.timeout-reversal.json<br>TC-041060 → TD-TC-041060.step1.purchase.json, TD-TC-041060.step2.reversal.json, TD-TC-041060.step3.totals.json<br>TC-041061 → TD-TC-041061.step1.purchase.json, TD-TC-041061.step2.totals.json<br>TC-041063 → TD-TC-041063.json<br>TC-041064 → TD-TC-041064.json<br>TC-041067 → TD-TC-041067.json<br>TC-041070 → TD-TC-041070.step1.return.json, TD-TC-041070.step2.void-return.json<br>TC-041072 → TD-TC-041072.step1.return.json, TD-TC-041072.step2.void-return.json, TD-TC-041072.step3.totals.json<br>TC-041073 → TD-TC-041073.step1.return.json, TD-TC-041073.step2.totals.json<br>TC-041074 → TD-TC-041074.json<br>TC-041076 → TD-TC-041076.json<br>TC-041079 → TD-TC-041079.step1.return.json, TD-TC-041079.step2.void-return.json<br>TC-041081 → TD-TC-041081.step1.return.json, TD-TC-041081.step2.void-return.json, TD-TC-041081.step3.totals.json<br>TC-041082 → TD-TC-041082.step1.return.json, TD-TC-041082.step2.totals.json<br>TC-041083 → TD-TC-041083.json<br>TC-041085 → TD-TC-041085.step1.return.json, TD-TC-041085.step2.void-return.json<br>TC-041086 → TD-TC-041086.json<br>TC-041089 → TD-TC-041089.step1.return.json, TD-TC-041089.step2.void-return.json<br>TC-041091 → TD-TC-041091.step1.return.json, TD-TC-041091.step2.void-return.json, TD-TC-041091.step3.totals.json<br>TC-041092 → TD-TC-041092.step1.return.json, TD-TC-041092.step2.totals.json<br>TC-041094 → TD-TC-041094.json<br>TC-041097 → TD-TC-041097.step1.return.json, TD-TC-041097.step2.void-return.json<br>TC-041099 → TD-TC-041099.step1.return.json, TD-TC-041099.step2.void-return.json, TD-TC-041099.step3.totals.json<br>TC-041100 → TD-TC-041100.step1.return.json, TD-TC-041100.step2.totals.json<br>TC-041102 → TD-TC-041102.json<br>TC-041105 → TD-TC-041105.step1.return.json, TD-TC-041105.step2.void-return.json<br>TC-041107 → TD-TC-041107.step1.return.json, TD-TC-041107.step2.void-return.json, TD-TC-041107.step3.totals.json<br>TC-041108 → TD-TC-041108.step1.return.json, TD-TC-041108.step2.totals.json<br>TC-041110 → TD-TC-041110.json<br>TC-041113 → TD-TC-041113.step1.return.json, TD-TC-041113.step2.void-return.json<br>TC-041115 → TD-TC-041115.step1.return.json, TD-TC-041115.step2.void-return.json, TD-TC-041115.step3.totals.json<br>TC-041116 → TD-TC-041116.step1.return.json, TD-TC-041116.step2.totals.json<br>TC-041118 → TD-TC-041118.json<br>TC-041121 → TD-TC-041121.step1.return.json, TD-TC-041121.step2.void-return.json<br>TC-041123 → TD-TC-041123.step1.return.json, TD-TC-041123.step2.void-return.json, TD-TC-041123.step3.totals.json<br>TC-041124 → TD-TC-041124.step1.return.json, TD-TC-041124.step2.totals.json<br>TC-041126 → TD-TC-041126.json<br>TC-041129 → TD-TC-041129.step1.return.json, TD-TC-041129.step2.void-return.json<br>TC-041131 → TD-TC-041131.step1.return.json, TD-TC-041131.step2.void-return.json, TD-TC-041131.step3.totals.json<br>TC-041132 → TD-TC-041132.step1.return.json, TD-TC-041132.step2.totals.json<br>TC-041134 → TD-TC-041134.json<br>TC-041135 → TD-TC-041135.step1.balance-inquiry.json, TD-TC-041135.step2.totals.json<br>TC-041136 → TD-TC-041136.json<br>TC-041138 → TD-TC-041138.json<br>TC-041139 → TD-TC-041139.step1.balance-inquiry.json, TD-TC-041139.step2.totals.json<br>TC-041140 → TD-TC-041140.json<br>TC-041142 → TD-TC-041142.json<br>TC-041143 → TD-TC-041143.step1.balance-inquiry.json, TD-TC-041143.step2.totals.json<br>TC-041145 → TD-TC-041145.json<br>TC-041146 → TD-TC-041146.step1.balance-inquiry.json, TD-TC-041146.step2.totals.json<br>TC-041148 → TD-TC-041148.json<br>TC-041149 → TD-TC-041149.step1.balance-inquiry.json, TD-TC-041149.step2.totals.json<br>TC-041151 → TD-TC-041151.json<br>TC-041152 → TD-TC-041152.step1.balance-inquiry.json, TD-TC-041152.step2.totals.json<br>TC-041154 → TD-TC-041154.json<br>TC-041155 → TD-TC-041155.step1.balance-inquiry.json, TD-TC-041155.step2.totals.json<br>TC-041157 → TD-TC-041157.json<br>TC-041158 → TD-TC-041158.step1.balance-inquiry.json, TD-TC-041158.step2.totals.json<br>TC-041160 → TD-TC-041160.json<br>TC-041161 → TD-TC-041161.json<br>TC-041162 → TD-TC-041162.json<br>TC-041163 → TD-TC-041163.json<br>TC-041164 → TD-TC-041164.json<br>TC-041165 → TD-TC-041165.json<br>TC-041166 → TD-TC-041166.json<br>TC-041167 → TD-TC-041167.json<br>TC-041169 → TD-TC-041169.json<br>TC-041170 → TD-TC-041170.json<br>TC-041172 → TD-TC-041172.json<br>TC-041173 → TD-TC-041173.json<br>TC-041175 → TD-TC-041175.json<br>TC-041177 → TD-TC-041177.json<br>TC-041179 → TD-TC-041179.json<br>TC-041181 → TD-TC-041181.json<br>TC-041183 → TD-TC-041183.json<br>TC-041184 → TD-TC-041184.json<br>TC-041185 → TD-TC-041185.json<br>TC-041186 → TD-TC-041186.json<br>TC-041187 → TD-TC-041187.json<br>TC-041188 → TD-TC-041188.json<br>TC-041189 → TD-TC-041189.json<br>TC-041190 → TD-TC-041190.json<br>TC-041191 → TD-TC-041191.json<br>TC-041192 → TD-TC-041192.json<br>TC-041193 → TD-TC-041193.json<br>TC-041194 → TD-TC-041194.json<br>TC-041195 → TD-TC-041195.json<br>TC-041196 → TD-TC-041196.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0073' has Card Type '073', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-040789.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/northeast_coalition_of_states_ebt/Northeast_Coalition_of_States_EBT_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040790** (BR71_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-040790.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073` ⚠️<br>• **Account Number** = **`5561516791789287`**<br>• **Card Discretionary Block Data** = **`31102010647628451110`**<br>• **Encrypted PIN Block Data** = **`30B61233CCC471CDDE29B2ABD53630E1BA51`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`407901`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0073' has Card Type '073', not 020 (Credit). ⚠️<br>• **Actual** = `0073` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-040790.json line 10](<../../../../30_11_11_full_run/northeast_coalition_of_states_ebt/test_data/TD-TC-040790.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**32 TCs** (Main)<br>TC-040817 → TD-TC-040817.step1.purchase.json, TD-TC-040817.step2.totals.json<br>TC-040855 → TD-TC-040855.step1.purchase.json, TD-TC-040855.step2.totals.json<br>TC-040890 → TD-TC-040890.step1.purchase.json, TD-TC-040890.step2.totals.json<br>TC-040929 → TD-TC-040929.step1.purchase.json, TD-TC-040929.step2.totals.json<br>TC-040962 → TD-TC-040962.step1.purchase.json, TD-TC-040962.step2.totals.json<br>TC-040995 → TD-TC-040995.step1.purchase.json, TD-TC-040995.step2.totals.json<br>TC-041027 → TD-TC-041027.step1.purchase.json, TD-TC-041027.step2.totals.json<br>TC-041061 → TD-TC-041061.step1.purchase.json, TD-TC-041061.step2.totals.json<br>TC-041072 → TD-TC-041072.step1.return.json, TD-TC-041072.step2.void-return.json, TD-TC-041072.step3.totals.json<br>TC-041073 → TD-TC-041073.step1.return.json, TD-TC-041073.step2.totals.json<br>TC-041081 → TD-TC-041081.step1.return.json, TD-TC-041081.step2.void-return.json, TD-TC-041081.step3.totals.json<br>TC-041082 → TD-TC-041082.step1.return.json, TD-TC-041082.step2.totals.json<br>TC-041091 → TD-TC-041091.step1.return.json, TD-TC-041091.step2.void-return.json, TD-TC-041091.step3.totals.json<br>TC-041092 → TD-TC-041092.step1.return.json, TD-TC-041092.step2.totals.json<br>TC-041099 → TD-TC-041099.step1.return.json, TD-TC-041099.step2.void-return.json, TD-TC-041099.step3.totals.json<br>TC-041100 → TD-TC-041100.step1.return.json, TD-TC-041100.step2.totals.json<br>TC-041107 → TD-TC-041107.step1.return.json, TD-TC-041107.step2.void-return.json, TD-TC-041107.step3.totals.json<br>TC-041108 → TD-TC-041108.step1.return.json, TD-TC-041108.step2.totals.json<br>TC-041115 → TD-TC-041115.step1.return.json, TD-TC-041115.step2.void-return.json, TD-TC-041115.step3.totals.json<br>TC-041116 → TD-TC-041116.step1.return.json, TD-TC-041116.step2.totals.json<br>TC-041123 → TD-TC-041123.step1.return.json, TD-TC-041123.step2.void-return.json, TD-TC-041123.step3.totals.json<br>TC-041124 → TD-TC-041124.step1.return.json, TD-TC-041124.step2.totals.json<br>TC-041131 → TD-TC-041131.step1.return.json, TD-TC-041131.step2.void-return.json, TD-TC-041131.step3.totals.json<br>TC-041132 → TD-TC-041132.step1.return.json, TD-TC-041132.step2.totals.json<br>TC-041135 → TD-TC-041135.step1.balance-inquiry.json, TD-TC-041135.step2.totals.json<br>TC-041139 → TD-TC-041139.step1.balance-inquiry.json, TD-TC-041139.step2.totals.json<br>TC-041143 → TD-TC-041143.step1.balance-inquiry.json, TD-TC-041143.step2.totals.json<br>TC-041146 → TD-TC-041146.step1.balance-inquiry.json, TD-TC-041146.step2.totals.json<br>TC-041149 → TD-TC-041149.step1.balance-inquiry.json, TD-TC-041149.step2.totals.json<br>TC-041152 → TD-TC-041152.step1.balance-inquiry.json, TD-TC-041152.step2.totals.json<br>TC-041155 → TD-TC-041155.step1.balance-inquiry.json, TD-TC-041155.step2.totals.json<br>TC-041158 → TD-TC-041158.step1.balance-inquiry.json, TD-TC-041158.step2.totals.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/northeast_coalition_of_states_ebt/Northeast_Coalition_of_States_EBT_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040817** (BR71_TS1_TC32)<br>**Name:** *"BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-040817.step1.purchase.json`, `TD-TC-040817.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-040817.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5567748882442856`**<br>• **Card Discretionary Block Data** = **`32042010477547532210`**<br>• **Encrypted PIN Block Data** = **`C8EDC635187F2FD6B07B40ED798C795D13F7`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`408171`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-040817.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`LVBD0XEO`**<br>• **Software Version** = **`64DXKMSY`**<br>• **Firmware Version** = **`SYBDN8U9`**<br>• **Sequence Number** = **`408172`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`EF  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'EF  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `EF  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-040817.step2.totals.json line 20](<../../../../30_11_11_full_run/northeast_coalition_of_states_ebt/test_data/TD-TC-040817.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**28 TCs** (Main)<br>TC-041001 → TD-TC-041001.json<br>TC-041003 → TD-TC-041003.json<br>TC-041004 → TD-TC-041004.json<br>TC-041005 → TD-TC-041005.json<br>TC-041006 → TD-TC-041006.json<br>TC-041008 → TD-TC-041008.json<br>TC-041009 → TD-TC-041009.json<br>TC-041010 → TD-TC-041010.json<br>TC-041011 → TD-TC-041011.json<br>TC-041016 → TD-TC-041016.json<br>TC-041017 → TD-TC-041017.json<br>TC-041018 → TD-TC-041018.json<br>TC-041019 → TD-TC-041019.step1.purchase.json, TD-TC-041019.step2.reversal.json<br>TC-041020 → TD-TC-041020.step1.purchase.json, TD-TC-041020.step2.timeout-reversal.json<br>TC-041023 → TD-TC-041023.step1.purchase.json, TD-TC-041023.step2.timeout-reversal.json<br>TC-041024 → TD-TC-041024.step1.purchase.json, TD-TC-041024.step2.timeout-reversal.json<br>TC-041025 → TD-TC-041025.step1.purchase.json, TD-TC-041025.step2.timeout-reversal.json, TD-TC-041025.step3.timeout-reversal.json, TD-TC-041025.step4.timeout-reversal.json<br>TC-041026 → TD-TC-041026.step1.purchase.json, TD-TC-041026.step2.reversal.json, TD-TC-041026.step3.totals.json<br>TC-041027 → TD-TC-041027.step1.purchase.json, TD-TC-041027.step2.totals.json<br>TC-041028 → TD-TC-041028.json<br>TC-041029 → TD-TC-041029.json<br>TC-041033 → TD-TC-041033.json<br>TC-041118 → TD-TC-041118.json<br>TC-041121 → TD-TC-041121.step1.return.json, TD-TC-041121.step2.void-return.json<br>TC-041123 → TD-TC-041123.step1.return.json, TD-TC-041123.step2.void-return.json, TD-TC-041123.step3.totals.json<br>TC-041124 → TD-TC-041124.step1.return.json, TD-TC-041124.step2.totals.json<br>TC-041154 → TD-TC-041154.json<br>TC-041155 → TD-TC-041155.step1.balance-inquiry.json, TD-TC-041155.step2.totals.json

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
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/northeast_coalition_of_states_ebt/Northeast_Coalition_of_States_EBT_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041001** (BR71_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-041001.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `108`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5565264379092057`**<br>• **Card Discretionary Block Data** = **`0830`**<br>• **Encrypted PIN Block Data** = **`04F9098C232F1473B53070DCF67040869939`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`410011`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-041001.json line 27](<../../../../30_11_11_full_run/northeast_coalition_of_states_ebt/test_data/TD-TC-041001.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-040900 → TD-TC-040900.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/northeast_coalition_of_states_ebt/Northeast_Coalition_of_States_EBT_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040900** (BR71_TS3_TC33)<br>**Name:** *"BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-040900.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `073`<br>• **Account Number** = **`5533269163856012`**<br>• **Card Discretionary Block Data** = **`3007`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`409001`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-040900.json line 23](<../../../../30_11_11_full_run/northeast_coalition_of_states_ebt/test_data/TD-TC-040900.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-041198 → TD-TC-041198.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Negative tests whose premise is not in ATL105 - the expected decline is not justified)<br>`C-02`

</td>
<td align="left" valign="top">

**Negative tests whose premise is not in ATL105 - the expected decline is not justified.**<br><br>**What the checker reports:** PDF p.407 (printed 13-67) mentions the segment but does not make it required. The test case's own citation for p.407 (spec_basis, ATL105) reads "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" - it says nothing about EBT Data Segment. Section 11.1 lists Segment 103 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-040899.<br><br>**Fix:** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "All Financial Transaction Requests contain none, one, or more of the following data segments in Field Nos. 4–9." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/northeast_coalition_of_states_ebt/Northeast_Coalition_of_States_EBT_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041198** (BR71_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EBT Data Segment omitted where requires it → declined"*<br>**Goal:** EBT Data Segment (segment 103) omitted where p.407 requires it<br>**File:** `TD-TC-041198.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5564047289809657`**<br>• **Card Discretionary Block Data** = **`27122010689995673510`**<br>• **Encrypted PIN Block Data** = **`364D46ACEFDB73E52743E469F0F38A8F6221`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`411981`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** PDF p.407 (printed 13-67) mentions the segment but does not make it required. The test case's own citation for p.407 (spec_basis, ATL105) reads "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" - it says nothing about EBT Data Segment. Section 11.1 lists Segment 103 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. ⚠️<br>• **Actual** = `test_objective` = `EBT Data Segment (segment 103) omitted where p.407 requires it`; expected Response Code `1`; `spec_basis[0]` = p.407: "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" ⚠️<br>• **Expected** = Remove the test or rewrite it around a rule ATL105 states.<br><br>**Corrected version.** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 357](<../../../../30_11_11_full_run/northeast_coalition_of_states_ebt/test_cases/test_cases.jsonl#L357>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**149 TCs** (Main)<br>TC-040809 → TD-TC-040809.step1.purchase.json, TD-TC-040809.step2.reversal.json<br>TC-040810 → TD-TC-040810.step1.purchase.json, TD-TC-040810.step2.timeout-reversal.json<br>TC-040811 → TD-TC-040811.step1.purchase.json, TD-TC-040811.step2.timeout-reversal.json, TD-TC-040811.step3.timeout-reversal.json<br>TC-040813 → TD-TC-040813.step1.purchase.json, TD-TC-040813.step2.timeout-reversal.json<br>TC-040814 → TD-TC-040814.step1.purchase.json, TD-TC-040814.step2.timeout-reversal.json<br>TC-040815 → TD-TC-040815.step1.purchase.json, TD-TC-040815.step2.timeout-reversal.json, TD-TC-040815.step3.timeout-reversal.json, TD-TC-040815.step4.timeout-reversal.json<br>TC-040816 → TD-TC-040816.step1.purchase.json, TD-TC-040816.step2.reversal.json, TD-TC-040816.step3.totals.json<br>TC-040847 → TD-TC-040847.step1.purchase.json, TD-TC-040847.step2.reversal.json<br>TC-040848 → TD-TC-040848.step1.purchase.json, TD-TC-040848.step2.timeout-reversal.json<br>TC-040849 → TD-TC-040849.step1.purchase.json, TD-TC-040849.step2.timeout-reversal.json, TD-TC-040849.step3.timeout-reversal.json<br>TC-040851 → TD-TC-040851.step1.purchase.json, TD-TC-040851.step2.timeout-reversal.json<br>TC-040852 → TD-TC-040852.step1.purchase.json, TD-TC-040852.step2.timeout-reversal.json<br>TC-040853 → TD-TC-040853.step1.purchase.json, TD-TC-040853.step2.timeout-reversal.json, TD-TC-040853.step3.timeout-reversal.json, TD-TC-040853.step4.timeout-reversal.json<br>TC-040854 → TD-TC-040854.step1.purchase.json, TD-TC-040854.step2.reversal.json, TD-TC-040854.step3.totals.json<br>TC-040862 → TD-TC-040862.step1.purchase.json, TD-TC-040862.step2.reversal.json<br>TC-040882 → TD-TC-040882.step1.purchase.json, TD-TC-040882.step2.reversal.json<br>TC-040883 → TD-TC-040883.step1.purchase.json, TD-TC-040883.step2.timeout-reversal.json<br>TC-040884 → TD-TC-040884.step1.purchase.json, TD-TC-040884.step2.timeout-reversal.json, TD-TC-040884.step3.timeout-reversal.json<br>TC-040886 → TD-TC-040886.step1.purchase.json, TD-TC-040886.step2.timeout-reversal.json<br>TC-040887 → TD-TC-040887.step1.purchase.json, TD-TC-040887.step2.timeout-reversal.json<br>TC-040888 → TD-TC-040888.step1.purchase.json, TD-TC-040888.step2.timeout-reversal.json, TD-TC-040888.step3.timeout-reversal.json, TD-TC-040888.step4.timeout-reversal.json<br>TC-040889 → TD-TC-040889.step1.purchase.json, TD-TC-040889.step2.reversal.json, TD-TC-040889.step3.totals.json<br>TC-040901 → TD-TC-040901.json<br>TC-040921 → TD-TC-040921.step1.purchase.json, TD-TC-040921.step2.reversal.json<br>TC-040922 → TD-TC-040922.step1.purchase.json, TD-TC-040922.step2.timeout-reversal.json<br>TC-040923 → TD-TC-040923.step1.purchase.json, TD-TC-040923.step2.timeout-reversal.json, TD-TC-040923.step3.timeout-reversal.json<br>TC-040925 → TD-TC-040925.step1.purchase.json, TD-TC-040925.step2.timeout-reversal.json<br>TC-040926 → TD-TC-040926.step1.purchase.json, TD-TC-040926.step2.timeout-reversal.json<br>TC-040927 → TD-TC-040927.step1.purchase.json, TD-TC-040927.step2.timeout-reversal.json, TD-TC-040927.step3.timeout-reversal.json, TD-TC-040927.step4.timeout-reversal.json<br>TC-040928 → TD-TC-040928.step1.purchase.json, TD-TC-040928.step2.reversal.json, TD-TC-040928.step3.totals.json<br>TC-040954 → TD-TC-040954.step1.purchase.json, TD-TC-040954.step2.reversal.json<br>TC-040955 → TD-TC-040955.step1.purchase.json, TD-TC-040955.step2.timeout-reversal.json<br>TC-040956 → TD-TC-040956.step1.purchase.json, TD-TC-040956.step2.timeout-reversal.json, TD-TC-040956.step3.timeout-reversal.json<br>TC-040958 → TD-TC-040958.step1.purchase.json, TD-TC-040958.step2.timeout-reversal.json<br>TC-040959 → TD-TC-040959.step1.purchase.json, TD-TC-040959.step2.timeout-reversal.json<br>TC-040960 → TD-TC-040960.step1.purchase.json, TD-TC-040960.step2.timeout-reversal.json, TD-TC-040960.step3.timeout-reversal.json, TD-TC-040960.step4.timeout-reversal.json<br>TC-040961 → TD-TC-040961.step1.purchase.json, TD-TC-040961.step2.reversal.json, TD-TC-040961.step3.totals.json<br>TC-040987 → TD-TC-040987.step1.purchase.json, TD-TC-040987.step2.reversal.json<br>TC-040988 → TD-TC-040988.step1.purchase.json, TD-TC-040988.step2.timeout-reversal.json<br>TC-040989 → TD-TC-040989.step1.purchase.json, TD-TC-040989.step2.timeout-reversal.json, TD-TC-040989.step3.timeout-reversal.json<br>TC-040991 → TD-TC-040991.step1.purchase.json, TD-TC-040991.step2.timeout-reversal.json<br>TC-040992 → TD-TC-040992.step1.purchase.json, TD-TC-040992.step2.timeout-reversal.json<br>TC-040993 → TD-TC-040993.step1.purchase.json, TD-TC-040993.step2.timeout-reversal.json, TD-TC-040993.step3.timeout-reversal.json, TD-TC-040993.step4.timeout-reversal.json<br>TC-040994 → TD-TC-040994.step1.purchase.json, TD-TC-040994.step2.reversal.json, TD-TC-040994.step3.totals.json<br>TC-041019 → TD-TC-041019.step1.purchase.json, TD-TC-041019.step2.reversal.json<br>TC-041020 → TD-TC-041020.step1.purchase.json, TD-TC-041020.step2.timeout-reversal.json<br>TC-041021 → TD-TC-041021.step1.purchase.json, TD-TC-041021.step2.timeout-reversal.json, TD-TC-041021.step3.timeout-reversal.json<br>TC-041023 → TD-TC-041023.step1.purchase.json, TD-TC-041023.step2.timeout-reversal.json<br>TC-041024 → TD-TC-041024.step1.purchase.json, TD-TC-041024.step2.timeout-reversal.json<br>TC-041025 → TD-TC-041025.step1.purchase.json, TD-TC-041025.step2.timeout-reversal.json, TD-TC-041025.step3.timeout-reversal.json, TD-TC-041025.step4.timeout-reversal.json<br>TC-041026 → TD-TC-041026.step1.purchase.json, TD-TC-041026.step2.reversal.json, TD-TC-041026.step3.totals.json<br>TC-041053 → TD-TC-041053.step1.purchase.json, TD-TC-041053.step2.reversal.json<br>TC-041054 → TD-TC-041054.step1.purchase.json, TD-TC-041054.step2.timeout-reversal.json<br>TC-041055 → TD-TC-041055.step1.purchase.json, TD-TC-041055.step2.timeout-reversal.json, TD-TC-041055.step3.timeout-reversal.json<br>TC-041057 → TD-TC-041057.step1.purchase.json, TD-TC-041057.step2.timeout-reversal.json<br>TC-041058 → TD-TC-041058.step1.purchase.json, TD-TC-041058.step2.timeout-reversal.json<br>TC-041059 → TD-TC-041059.step1.purchase.json, TD-TC-041059.step2.timeout-reversal.json, TD-TC-041059.step3.timeout-reversal.json, TD-TC-041059.step4.timeout-reversal.json<br>TC-041060 → TD-TC-041060.step1.purchase.json, TD-TC-041060.step2.reversal.json, TD-TC-041060.step3.totals.json<br>TC-041067 → TD-TC-041067.json<br>TC-041068 → TD-TC-041068.step1.return.json, TD-TC-041068.step2.void-return.json<br>TC-041069 → TD-TC-041069.step1.return.json, TD-TC-041069.step2.void-return.json<br>TC-041070 → TD-TC-041070.step1.return.json, TD-TC-041070.step2.void-return.json<br>TC-041071 → TD-TC-041071.step1.return.json, TD-TC-041071.step2.void-return.json, TD-TC-041071.step3.void-return.json<br>TC-041072 → TD-TC-041072.step1.return.json, TD-TC-041072.step2.void-return.json, TD-TC-041072.step3.totals.json<br>TC-041073 → TD-TC-041073.step1.return.json, TD-TC-041073.step2.totals.json<br>TC-041074 → TD-TC-041074.json<br>TC-041076 → TD-TC-041076.json<br>TC-041077 → TD-TC-041077.step1.return.json, TD-TC-041077.step2.void-return.json<br>TC-041078 → TD-TC-041078.step1.return.json, TD-TC-041078.step2.void-return.json<br>TC-041079 → TD-TC-041079.step1.return.json, TD-TC-041079.step2.void-return.json<br>TC-041080 → TD-TC-041080.step1.return.json, TD-TC-041080.step2.void-return.json, TD-TC-041080.step3.void-return.json<br>TC-041081 → TD-TC-041081.step1.return.json, TD-TC-041081.step2.void-return.json, TD-TC-041081.step3.totals.json<br>TC-041082 → TD-TC-041082.step1.return.json, TD-TC-041082.step2.totals.json<br>TC-041083 → TD-TC-041083.json<br>TC-041085 → TD-TC-041085.step1.return.json, TD-TC-041085.step2.void-return.json<br>TC-041086 → TD-TC-041086.json<br>TC-041087 → TD-TC-041087.step1.return.json, TD-TC-041087.step2.void-return.json<br>TC-041088 → TD-TC-041088.step1.return.json, TD-TC-041088.step2.void-return.json<br>TC-041089 → TD-TC-041089.step1.return.json, TD-TC-041089.step2.void-return.json<br>TC-041090 → TD-TC-041090.step1.return.json, TD-TC-041090.step2.void-return.json, TD-TC-041090.step3.void-return.json<br>TC-041091 → TD-TC-041091.step1.return.json, TD-TC-041091.step2.void-return.json, TD-TC-041091.step3.totals.json<br>TC-041092 → TD-TC-041092.step1.return.json, TD-TC-041092.step2.totals.json<br>TC-041094 → TD-TC-041094.json<br>TC-041095 → TD-TC-041095.step1.return.json, TD-TC-041095.step2.void-return.json<br>TC-041096 → TD-TC-041096.step1.return.json, TD-TC-041096.step2.void-return.json<br>TC-041097 → TD-TC-041097.step1.return.json, TD-TC-041097.step2.void-return.json<br>TC-041098 → TD-TC-041098.step1.return.json, TD-TC-041098.step2.void-return.json, TD-TC-041098.step3.void-return.json<br>TC-041099 → TD-TC-041099.step1.return.json, TD-TC-041099.step2.void-return.json, TD-TC-041099.step3.totals.json<br>TC-041100 → TD-TC-041100.step1.return.json, TD-TC-041100.step2.totals.json<br>TC-041102 → TD-TC-041102.json<br>TC-041103 → TD-TC-041103.step1.return.json, TD-TC-041103.step2.void-return.json<br>TC-041104 → TD-TC-041104.step1.return.json, TD-TC-041104.step2.void-return.json<br>TC-041105 → TD-TC-041105.step1.return.json, TD-TC-041105.step2.void-return.json<br>TC-041106 → TD-TC-041106.step1.return.json, TD-TC-041106.step2.void-return.json, TD-TC-041106.step3.void-return.json<br>TC-041107 → TD-TC-041107.step1.return.json, TD-TC-041107.step2.void-return.json, TD-TC-041107.step3.totals.json<br>TC-041108 → TD-TC-041108.step1.return.json, TD-TC-041108.step2.totals.json<br>TC-041110 → TD-TC-041110.json<br>TC-041111 → TD-TC-041111.step1.return.json, TD-TC-041111.step2.void-return.json<br>TC-041112 → TD-TC-041112.step1.return.json, TD-TC-041112.step2.void-return.json<br>TC-041113 → TD-TC-041113.step1.return.json, TD-TC-041113.step2.void-return.json<br>TC-041114 → TD-TC-041114.step1.return.json, TD-TC-041114.step2.void-return.json, TD-TC-041114.step3.void-return.json<br>TC-041115 → TD-TC-041115.step1.return.json, TD-TC-041115.step2.void-return.json, TD-TC-041115.step3.totals.json<br>TC-041116 → TD-TC-041116.step1.return.json, TD-TC-041116.step2.totals.json<br>TC-041118 → TD-TC-041118.json<br>TC-041119 → TD-TC-041119.step1.return.json, TD-TC-041119.step2.void-return.json<br>TC-041120 → TD-TC-041120.step1.return.json, TD-TC-041120.step2.void-return.json<br>TC-041121 → TD-TC-041121.step1.return.json, TD-TC-041121.step2.void-return.json<br>TC-041122 → TD-TC-041122.step1.return.json, TD-TC-041122.step2.void-return.json, TD-TC-041122.step3.void-return.json<br>TC-041123 → TD-TC-041123.step1.return.json, TD-TC-041123.step2.void-return.json, TD-TC-041123.step3.totals.json<br>TC-041124 → TD-TC-041124.step1.return.json, TD-TC-041124.step2.totals.json<br>TC-041126 → TD-TC-041126.json<br>TC-041127 → TD-TC-041127.step1.return.json, TD-TC-041127.step2.void-return.json<br>TC-041128 → TD-TC-041128.step1.return.json, TD-TC-041128.step2.void-return.json<br>TC-041129 → TD-TC-041129.step1.return.json, TD-TC-041129.step2.void-return.json<br>TC-041130 → TD-TC-041130.step1.return.json, TD-TC-041130.step2.void-return.json, TD-TC-041130.step3.void-return.json<br>TC-041131 → TD-TC-041131.step1.return.json, TD-TC-041131.step2.void-return.json, TD-TC-041131.step3.totals.json<br>TC-041132 → TD-TC-041132.step1.return.json, TD-TC-041132.step2.totals.json<br>TC-041134 → TD-TC-041134.json<br>TC-041135 → TD-TC-041135.step1.balance-inquiry.json, TD-TC-041135.step2.totals.json<br>TC-041136 → TD-TC-041136.json<br>TC-041138 → TD-TC-041138.json<br>TC-041139 → TD-TC-041139.step1.balance-inquiry.json, TD-TC-041139.step2.totals.json<br>TC-041140 → TD-TC-041140.json<br>TC-041142 → TD-TC-041142.json<br>TC-041143 → TD-TC-041143.step1.balance-inquiry.json, TD-TC-041143.step2.totals.json<br>TC-041145 → TD-TC-041145.json<br>TC-041146 → TD-TC-041146.step1.balance-inquiry.json, TD-TC-041146.step2.totals.json<br>TC-041148 → TD-TC-041148.json<br>TC-041149 → TD-TC-041149.step1.balance-inquiry.json, TD-TC-041149.step2.totals.json<br>TC-041151 → TD-TC-041151.json<br>TC-041152 → TD-TC-041152.step1.balance-inquiry.json, TD-TC-041152.step2.totals.json<br>TC-041154 → TD-TC-041154.json<br>TC-041155 → TD-TC-041155.step1.balance-inquiry.json, TD-TC-041155.step2.totals.json<br>TC-041157 → TD-TC-041157.json<br>TC-041158 → TD-TC-041158.step1.balance-inquiry.json, TD-TC-041158.step2.totals.json<br>TC-041168 → TD-TC-041168.step1.purchase.json, TD-TC-041168.step2.reversal.json, TD-TC-041168.step3.reversal.json<br>TC-041171 → TD-TC-041171.step1.purchase.json, TD-TC-041171.step2.reversal.json, TD-TC-041171.step3.reversal.json<br>TC-041174 → TD-TC-041174.step1.purchase.json, TD-TC-041174.step2.reversal.json, TD-TC-041174.step3.reversal.json<br>TC-041176 → TD-TC-041176.step1.purchase.json, TD-TC-041176.step2.reversal.json, TD-TC-041176.step3.reversal.json<br>TC-041178 → TD-TC-041178.step1.purchase.json, TD-TC-041178.step2.reversal.json, TD-TC-041178.step3.reversal.json<br>TC-041180 → TD-TC-041180.step1.purchase.json, TD-TC-041180.step2.reversal.json, TD-TC-041180.step3.reversal.json<br>TC-041182 → TD-TC-041182.step1.purchase.json, TD-TC-041182.step2.reversal.json, TD-TC-041182.step3.reversal.json<br>TC-041183 → TD-TC-041183.json<br>TC-041184 → TD-TC-041184.json<br>TC-041185 → TD-TC-041185.json<br>TC-041186 → TD-TC-041186.json<br>TC-041187 → TD-TC-041187.json<br>TC-041188 → TD-TC-041188.json<br>TC-041189 → TD-TC-041189.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-040900.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/northeast_coalition_of_states_ebt/Northeast_Coalition_of_States_EBT_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040809** (BR71_TS1_TC24)<br>**Name:** *"BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-040809.step1.purchase.json`, `TD-TC-040809.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-040809.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5567394859528524`**<br>• **Card Discretionary Block Data** = **`32032015439396535310`**<br>• **Encrypted PIN Block Data** = **`ECD5C3B91FB68A2E5C3248C12201380859AE`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`408091`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-040809.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5567394859528524`**<br>• **Card Discretionary Block Data** = **`3203`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`408091`**<br>• **Approval Number** = **`0Z643W`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 21](<../../../../30_11_11_full_run/northeast_coalition_of_states_ebt/test_cases/test_cases.jsonl#L21>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**33 TCs** (Main)<br>TC-040790 → TD-TC-040790.json<br>TC-040796 → TD-TC-040796.json<br>TC-040797 → TD-TC-040797.json<br>TC-040805 → TD-TC-040805.json<br>TC-040827 → TD-TC-040827.json<br>TC-040833 → TD-TC-040833.json<br>TC-040834 → TD-TC-040834.json<br>TC-040842 → TD-TC-040842.json<br>TC-040863 → TD-TC-040863.json<br>TC-040870 → TD-TC-040870.json<br>TC-040878 → TD-TC-040878.json<br>TC-040902 → TD-TC-040902.json<br>TC-040909 → TD-TC-040909.json<br>TC-040917 → TD-TC-040917.json<br>TC-040935 → TD-TC-040935.json<br>TC-040942 → TD-TC-040942.json<br>TC-040950 → TD-TC-040950.json<br>TC-040968 → TD-TC-040968.json<br>TC-040975 → TD-TC-040975.json<br>TC-040983 → TD-TC-040983.json<br>TC-041001 → TD-TC-041001.json<br>TC-041008 → TD-TC-041008.json<br>TC-041016 → TD-TC-041016.json<br>TC-041034 → TD-TC-041034.json<br>TC-041041 → TD-TC-041041.json<br>TC-041049 → TD-TC-041049.json<br>TC-041197 → TD-TC-041197.json<br>TC-041199 → TD-TC-041199.json<br>TC-041200 → TD-TC-041200.json<br>TC-041201 → TD-TC-041201.json<br>TC-041202 → TD-TC-041202.json<br>TC-041203 → TD-TC-041203.json<br>TC-041206 → TD-TC-041206.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/northeast_coalition_of_states_ebt/Northeast_Coalition_of_States_EBT_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040790** (BR71_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-040790.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5561516791789287`**<br>• **Card Discretionary Block Data** = **`31102010647628451110`**<br>• **Encrypted PIN Block Data** = **`30B61233CCC471CDDE29B2ABD53630E1BA51`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`407901`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/northeast_coalition_of_states_ebt/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-041208 → TD-TC-041208.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/northeast_coalition_of_states_ebt/Northeast_Coalition_of_States_EBT_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041208** (BR71_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-041208.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5562873022146699`**<br>• **Card Discretionary Block Data** = **`32072013660623906110`**<br>• **Encrypted PIN Block Data** = **`426D1FBD9083D72BE39E44677EF057CEE73A`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`412081`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 365](<../../../../30_11_11_full_run/northeast_coalition_of_states_ebt/test_cases/test_cases.jsonl#L365>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-040807`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 082.**<br><br>Worklist main A4 (30-11): Opened TD-TC-040807.json: Table 082 = 0746 on a single 'incremental = original' request with no subsequent IA legs; uniqueness per terminal and retention across a series cannot be shown from one request.<br><br>**Action:** Unique TTN per open original; same value on its subsequent transactions<br><br>**Recorded review:** `27b1ea82`; **NEEDS_SME**; confidence `medium`; rules read: VARINFO-RULE-196<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/northeast_coalition_of_states_ebt/Northeast_Coalition_of_States_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040807** (BR71_TS1_TC22)<br>**Name:** *"BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-040807.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 082`<br><br>**Step 2: What the test data sends / setup.** `0746 on a single original request` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A4 (30-11): Opened TD-TC-040807.json: Table 082 = 0746 on a single 'incremental = original' request with no subsequent IA legs; uniqueness per terminal and retention across a series cannot be shown from one request. ⚠️<br><br>**Step 4: Action.** Unique TTN per open original; same value on its subsequent transactions

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-041001`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/18; response K-034.**<br><br>Worklist main A7 (30-11): Opened TD-TC-041001.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Check returned K-034 against its request gate<br><br>**Recorded review:** `8f77e169`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/northeast_coalition_of_states_ebt/Northeast_Coalition_of_States_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041001** (BR71_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-041001.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/18; response K-034`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; sub-table 18 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): Opened TD-TC-041001.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Check returned K-034 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-041001`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/22; response K-038.**<br><br>Worklist main A8 (30-11): Opened TD-TC-041001.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Check returned K-038 against its request gate<br><br>**Recorded review:** `7d1c9522`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/northeast_coalition_of_states_ebt/Northeast_Coalition_of_States_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041001** (BR71_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-041001.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/22; response K-038`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; sub-table 22 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): Opened TD-TC-041001.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Check returned K-038 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-041001`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/26; response K-039.**<br><br>Worklist main A9 (30-11): Opened TD-TC-041001.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Check returned K-039 against its request gate<br><br>**Recorded review:** `4635c0be`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/northeast_coalition_of_states_ebt/Northeast_Coalition_of_States_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041001** (BR71_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-041001.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/26; response K-039`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; sub-table 26 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): Opened TD-TC-041001.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Check returned K-039 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-041001`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/25; response K-044.**<br><br>Worklist main A10 (30-11): Opened TD-TC-041001.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Check returned K-044 against its request gate<br><br>**Recorded review:** `5136a772`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/northeast_coalition_of_states_ebt/Northeast_Coalition_of_States_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041001** (BR71_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-041001.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/25; response K-044`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; sub-table 25 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): Opened TD-TC-041001.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Check returned K-044 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-041001`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/27; response K-045.**<br><br>Worklist main A11 (30-11): Opened TD-TC-041001.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Check returned K-045 against its request gate<br><br>**Recorded review:** `1d1f82e6`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/northeast_coalition_of_states_ebt/Northeast_Coalition_of_States_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041001** (BR71_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-041001.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/27; response K-045`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; sub-table 27 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): Opened TD-TC-041001.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Check returned K-045 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-041001`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/28; response K-046.**<br><br>Worklist main A12 (30-11): Opened TD-TC-041001.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Check returned K-046 against its request gate<br><br>**Recorded review:** `9367e319`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/northeast_coalition_of_states_ebt/Northeast_Coalition_of_States_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041001** (BR71_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-041001.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/28; response K-046`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; sub-table 28 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): Opened TD-TC-041001.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Check returned K-046 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-041001`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/30; response K-047.**<br><br>Worklist main A13 (30-11): Opened TD-TC-041001.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Check returned K-047 against its request gate<br><br>**Recorded review:** `c2b82cd2`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/northeast_coalition_of_states_ebt/Northeast_Coalition_of_States_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041001** (BR71_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-041001.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/30; response K-047`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; sub-table 30 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): Opened TD-TC-041001.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Check returned K-047 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-041072`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals Request: card bucket count/amount does not match the transactions of the flow.**<br><br>Worklist main C3 (30-11): Opened all three legs: 1500 Merchandise Return (7), Void of that Merchandise Return (U), then totals. The rule gives no count/amount effect for a void of a merchandise return, so the expected count and amount are not decided.<br><br>**Action:** Totals after a Merchandise Return and its void<br><br>**Recorded review:** `952db7b9`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/northeast_coalition_of_states_ebt/Northeast_Coalition_of_States_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041072** (BR71_TS9_TC6)<br>**Name:** *"BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return → Void of a Merchandise Return → Totals Request<br>**File:** `TD-TC-041072.step1.return.json`, `TD-TC-041072.step2.void-return.json`, `TD-TC-041072.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 3 Segment 105 → totals`<br><br>**Step 2: What the test data sends / setup.** `EF count 00001; amount/grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): Opened all three legs: 1500 Merchandise Return (7), Void of that Merchandise Return (U), then totals. The rule gives no count/amount effect for a void of a merchandise return, so the expected count and amount are not decided. ⚠️<br><br>**Step 4: Action.** Totals after a Merchandise Return and its void

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-040900`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): Opened the test case and its request: the Cancellation (S) test is itself an SME question about support on EBT and accepts 0 or 2. Several acceptable codes without a stated host setup (precedent).<br><br>**Action:** One BUYPASS-confirmed Response Code<br><br>**Recorded review:** `3095f43a`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/northeast_coalition_of_states_ebt/Northeast_Coalition_of_States_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040900** (BR71_TS3_TC33)<br>**Name:** *"BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-040900.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `value null; acceptable 0 or 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): Opened the test case and its request: the Cancellation (S) test is itself an SME question about support on EBT and accepts 0 or 2. Several acceptable codes without a stated host setup (precedent). ⚠️<br><br>**Step 4: Action.** One BUYPASS-confirmed Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-041001`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): Opened TD-TC-041001.json: Table 005 = 101 (stored credential), not manual entry; the MMYY rule is conditional on manually keyed cards and does not decide the COF layout.<br><br>**Action:** Clarify expiry format for stored credentials<br><br>**Recorded review:** `29ba3596`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-A-RULE-036<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/northeast_coalition_of_states_ebt/Northeast_Coalition_of_States_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041001** (BR71_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-041001.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0830; entry mode 10` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): Opened TD-TC-041001.json: Table 005 = 101 (stored credential), not manual entry; the MMYY rule is conditional on manually keyed cards and does not decide the COF layout. ⚠️<br><br>**Step 4: Action.** Clarify expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-041073`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C9 (30-11): Opened both legs: a 1500 Merchandise Return reduces the amount, giving a negative net; ATL105 defines no sign for the totals amounts, so the expected value cannot be set from the rule.<br><br>**Action:** BUYPASS-confirmed encoding of a negative net amount<br><br>**Recorded review:** `eab54721`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/northeast_coalition_of_states_ebt/Northeast_Coalition_of_States_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041073** (BR71_TS9_TC7)<br>**Name:** *"BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-041073.step1.return.json`, `TD-TC-041073.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 105 → totals`<br><br>**Step 2: What the test data sends / setup.** `EF count 00001; amount/grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): Opened both legs: a 1500 Merchandise Return reduces the amount, giving a negative net; ATL105 defines no sign for the totals amounts, so the expected value cannot be set from the rule. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed encoding of a negative net amount

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**25 TCs** (Main)<br>TC-040804 → TD-TC-040804.step1.purchase.json, TD-TC-040804.step2.timeout-reversal.json<br>TC-040839 → TD-TC-040839.step1.purchase.json, TD-TC-040839.step2.reversal.json<br>TC-040841 → TD-TC-040841.step1.purchase.json, TD-TC-040841.step2.timeout-reversal.json<br>TC-040875 → TD-TC-040875.step1.purchase.json, TD-TC-040875.step2.reversal.json<br>TC-040877 → TD-TC-040877.step1.purchase.json, TD-TC-040877.step2.timeout-reversal.json<br>TC-040914 → TD-TC-040914.step1.purchase.json, TD-TC-040914.step2.reversal.json<br>TC-040916 → TD-TC-040916.step1.purchase.json, TD-TC-040916.step2.timeout-reversal.json<br>TC-040947 → TD-TC-040947.step1.purchase.json, TD-TC-040947.step2.reversal.json<br>TC-040949 → TD-TC-040949.step1.purchase.json, TD-TC-040949.step2.timeout-reversal.json<br>TC-040980 → TD-TC-040980.step1.purchase.json, TD-TC-040980.step2.reversal.json<br>TC-040982 → TD-TC-040982.step1.purchase.json, TD-TC-040982.step2.timeout-reversal.json<br>TC-041013 → TD-TC-041013.step1.purchase.json, TD-TC-041013.step2.reversal.json<br>TC-041015 → TD-TC-041015.step1.purchase.json, TD-TC-041015.step2.timeout-reversal.json<br>TC-041046 → TD-TC-041046.step1.purchase.json, TD-TC-041046.step2.reversal.json<br>TC-041048 → TD-TC-041048.step1.purchase.json, TD-TC-041048.step2.timeout-reversal.json<br>TC-041069 → TD-TC-041069.step1.return.json, TD-TC-041069.step2.void-return.json<br>TC-041078 → TD-TC-041078.step1.return.json, TD-TC-041078.step2.void-return.json<br>TC-041088 → TD-TC-041088.step1.return.json, TD-TC-041088.step2.void-return.json<br>TC-041096 → TD-TC-041096.step1.return.json, TD-TC-041096.step2.void-return.json<br>TC-041104 → TD-TC-041104.step1.return.json, TD-TC-041104.step2.void-return.json<br>TC-041112 → TD-TC-041112.step1.return.json, TD-TC-041112.step2.void-return.json<br>TC-041120 → TD-TC-041120.step1.return.json, TD-TC-041120.step2.void-return.json<br>TC-041128 → TD-TC-041128.step1.return.json, TD-TC-041128.step2.void-return.json<br>TC-041200 → TD-TC-041200.json<br>TC-041207 → TD-TC-041207.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/northeast_coalition_of_states_ebt/Northeast_Coalition_of_States_EBT_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040804** (BR71_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-040804.step1.purchase.json`, `TD-TC-040804.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-040804.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-040801`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): Opened the request: Prompt Code 0073 = Transaction Type 0 + Card Type 073. 'code E-2b 073' gives 'EBT food stamps' (Appendix E, compendium p.274); the finding only says it is not 020 (Credit), which is wrong for this non-credit BR.<br><br>**Conclusion:** Card Type 073 (EBT food stamps) is valid for this brand; 020 Credit does not apply<br><br>**Recorded review:** `fde82eed`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/northeast_coalition_of_states_ebt/Northeast_Coalition_of_States_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040801** (BR71_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-040801.step1.purchase.json`, `TD-TC-040801.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0073` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): Opened the request: Prompt Code 0073 = Transaction Type 0 + Card Type 073. 'code E-2b 073' gives 'EBT food stamps' (Appendix E, compendium p.274); the finding only says it is not 020 (Credit), which is wrong for this non-credit BR.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Card Type 073 (EBT food stamps) is valid for this brand; 020 Credit does not apply

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-040899`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): Opened the test case and TD-TC-040899.json (Transaction Type C). The finding cites the credit list (Section 10.1.2); this BR's own list in Section 10.5.3 (EBT, PDF p.112) has no Mail/Phone transactions, so the premise is in ATL105.<br><br>**Conclusion:** Premise backed by the brand's supported-transaction list<br><br>**Recorded review:** `228662ae`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/northeast_coalition_of_states_ebt/Northeast_Coalition_of_States_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040899** (BR71_TS3_TC32)<br>**Name:** *"BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Northeast Coalition of States EBT card (transaction not supported) → declined<br>**File:** `TD-TC-040899.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (Prompt Code C) declared not supported` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): Opened the test case and TD-TC-040899.json (Transaction Type C). The finding cites the credit list (Section 10.1.2); this BR's own list in Section 10.5.3 (EBT, PDF p.112) has no Mail/Phone transactions, so the premise is in ATL105.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Premise backed by the brand's supported-transaction list

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-040789`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): Opened the request: Prompt Code 0073 = Transaction Type 0 + Card Type 073. 'code E-2b 073' gives 'EBT food stamps' (Appendix E, compendium p.274); the finding only says it is not 020 (Credit), which is wrong for this non-credit BR.<br><br>**Conclusion:** Card Type 073 (EBT food stamps) is valid for this brand; 020 Credit does not apply<br><br>**Recorded review:** `3939a624`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/northeast_coalition_of_states_ebt/Northeast_Coalition_of_States_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040789** (BR71_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-040789.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0073` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): Opened the request: Prompt Code 0073 = Transaction Type 0 + Card Type 073. 'code E-2b 073' gives 'EBT food stamps' (Appendix E, compendium p.274); the finding only says it is not 020 (Credit), which is wrong for this non-credit BR.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Card Type 073 (EBT food stamps) is valid for this brand; 020 Credit does not apply

</td>
</tr>
<tr>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

**Main**<br>`TC-040802`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): Opened both legs of TC-040802: the reversal deliberately uses a second generated terminal (the test's single broken rule). Per the recorded ba_dev_filter decision for C-07, the generated terminal is an environment value, not a test data defect.<br><br>**Conclusion:** Environment value assigned by BUYPASS at execution<br><br>**Recorded review:** `f8dfad01`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/northeast_coalition_of_states_ebt/Northeast_Coalition_of_States_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040802** (BR71_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-040802.step1.purchase.json`, `TD-TC-040802.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1 JX41894821001)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): Opened both legs of TC-040802: the reversal deliberately uses a second generated terminal (the test's single broken rule). Per the recorded ba_dev_filter decision for C-07, the generated terminal is an environment value, not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Environment value assigned by BUYPASS at execution

</td>
</tr>
</tbody>
</table>
