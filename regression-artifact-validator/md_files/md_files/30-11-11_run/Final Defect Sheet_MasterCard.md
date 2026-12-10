# Run Set 30-11-2026: Defect Sheet (MasterCard Credit, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/mastercard_credit/test_cases/test_cases.jsonl>) (839 TCs)<br>**Data element:** [test_cases.jsonl](<../../../../30_11_11_full_run/data_element_validation/test_cases/test_cases.jsonl>) (928 TCs)<br>**Terminal / host:** [test_cases.jsonl](<../../../../30_11_11_full_run/terminal_and_host_operations/test_cases/test_cases.jsonl>) (199 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/mastercard_credit/test_data>) (1,440 files)<br>**Data element:** [test_data](<../../../../30_11_11_full_run/data_element_validation/test_data>) (927 files)<br>**Terminal / host:** [test_data](<../../../../30_11_11_full_run/terminal_and_host_operations/test_data>) (46 files)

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

**Main:** `atl105-full-generated-942cca839b`<br>**Data element:** `atl105-full-generated-5040fa4fe6`<br>**Terminal / host:** `atl105-full-generated-0cdd09bc67`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `mastercard_credit:main:20261130-221354-7a8cd3` (status `finalized`)<br>**Data element:** `30_11_11_full_run:data_element_validation:20261130-222125-c9df89` (status `finalized`)<br>**Terminal / host:** `30_11_11_full_run:terminal_and_host_operations:20261130-222125-c9df89` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** BLOCKED 804 · FAIL 34 · REVIEW 1<br>**Data element:** BLOCKED 75 · FAIL 418 · NOT CHECKED 59 · REVIEW 376<br>**Terminal / host:** BLOCKED 9 · DEVICE 156 · FAIL 3 · NOT CHECKED 1 · REVIEW 30

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [MasterCard_Credit_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/mastercard_credit/MasterCard_Credit_Defect_Demo_Sheet.md>) · easy-read: [MasterCard_Credit_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/mastercard_credit/MasterCard_Credit_Defect_Sheet_Easy_Read.md>)<br>**Data element:** [Data_Element_Validation_Defect_Sheet.md](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md>) · easy-read: [Data_Element_Validation_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md>)<br>**Terminal / host:** [Terminal_Host_Operations_Defect_Sheet.md](<../../../../30_11_11_full_run_output/_shared_parts/Terminal_Host_Operations/Terminal_Host_Operations_Defect_Sheet.md>) · easy-read: [Terminal_Host_Operations_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/_shared_parts/Terminal_Host_Operations/Terminal_Host_Operations_Defect_Sheet_Easy_Read.md>)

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

1-34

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

35-52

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

53-54

</td>
<td align="left" valign="top">

**Coverage limitations**: some delivered request layouts have no field-level validator

</td>
<td align="left" valign="top">

Framework owners add rules, or reviewer checks the message layouts by hand

</td>
</tr>
<tr>
<td align="left" valign="top">

55-93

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

94-101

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

§ Main: all 11 finalized easy-read defect cards

</td>
<td align="left" valign="top">

1-6, 35-39

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Data element: all 37 finalized easy-read defect cards

</td>
<td align="left" valign="top">

7-32, 40-50

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Terminal / host: all 4 finalized easy-read defect cards

</td>
<td align="left" valign="top">

33-34, 51-52

</td>
</tr>
<tr>
<td align="left" valign="top">

Field-level validation limitations

</td>
<td align="left" valign="top">

53-54

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (34 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

55-93

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (8 results)

</td>
<td align="left" valign="top">

94-101

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

11 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 13 CONFIRMED / NEW_DEFECT results; 17 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (3 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `mastercard_credit@20261130-221354-7a8cd3`, `30_11_11_full_run@20261130-222125-c9df89`, `30_11_11_full_run@20261130-222125-c9df89`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**28 TCs** (Main)<br>TC-009226 → TD-TC-009226.step1.auth-only.json, TD-TC-009226.step2.completion.json, TD-TC-009226.step3.totals.json<br>TC-009227 → TD-TC-009227.step1.auth-only.json, TD-TC-009227.step2.totals.json<br>TC-009250 → TD-TC-009250.step1.auth-only.json, TD-TC-009250.step2.completion.json, TD-TC-009250.step3.totals.json<br>TC-009251 → TD-TC-009251.step1.auth-only.json, TD-TC-009251.step2.totals.json<br>TC-009276 → TD-TC-009276.step1.auth-only.json, TD-TC-009276.step2.completion.json, TD-TC-009276.step3.totals.json<br>TC-009277 → TD-TC-009277.step1.auth-only.json, TD-TC-009277.step2.totals.json<br>TC-009297 → TD-TC-009297.step1.auth-only.json, TD-TC-009297.step2.completion.json, TD-TC-009297.step3.totals.json<br>TC-009298 → TD-TC-009298.step1.auth-only.json, TD-TC-009298.step2.totals.json<br>TC-009318 → TD-TC-009318.step1.auth-only.json, TD-TC-009318.step2.completion.json, TD-TC-009318.step3.totals.json<br>TC-009319 → TD-TC-009319.step1.auth-only.json, TD-TC-009319.step2.totals.json<br>TC-009339 → TD-TC-009339.step1.auth-only.json, TD-TC-009339.step2.completion.json, TD-TC-009339.step3.totals.json<br>TC-009340 → TD-TC-009340.step1.auth-only.json, TD-TC-009340.step2.totals.json<br>TC-009360 → TD-TC-009360.step1.auth-only.json, TD-TC-009360.step2.completion.json, TD-TC-009360.step3.totals.json<br>TC-009361 → TD-TC-009361.step1.auth-only.json, TD-TC-009361.step2.totals.json<br>TC-009381 → TD-TC-009381.step1.auth-only.json, TD-TC-009381.step2.completion.json, TD-TC-009381.step3.totals.json<br>TC-009382 → TD-TC-009382.step1.auth-only.json, TD-TC-009382.step2.totals.json<br>TC-009395 → TD-TC-009395.step1.moto-auth-only.json, TD-TC-009395.step2.completion.json, TD-TC-009395.step3.totals.json<br>TC-009396 → TD-TC-009396.step1.moto-auth-only.json, TD-TC-009396.step2.totals.json<br>TC-009424 → TD-TC-009424.step1.moto-auth-only.json, TD-TC-009424.step2.completion.json, TD-TC-009424.step3.totals.json<br>TC-009425 → TD-TC-009425.step1.moto-auth-only.json, TD-TC-009425.step2.totals.json<br>TC-009433 → TD-TC-009433.step1.return.json, TD-TC-009433.step2.void-return.json, TD-TC-009433.step3.totals.json<br>TC-009442 → TD-TC-009442.step1.return.json, TD-TC-009442.step2.void-return.json, TD-TC-009442.step3.totals.json<br>TC-009451 → TD-TC-009451.step1.return.json, TD-TC-009451.step2.void-return.json, TD-TC-009451.step3.totals.json<br>TC-009461 → TD-TC-009461.step1.return.json, TD-TC-009461.step2.void-return.json, TD-TC-009461.step3.totals.json<br>TC-009469 → TD-TC-009469.step1.return.json, TD-TC-009469.step2.void-return.json, TD-TC-009469.step3.totals.json<br>TC-009477 → TD-TC-009477.step1.return.json, TD-TC-009477.step2.void-return.json, TD-TC-009477.step3.totals.json<br>TC-009485 → TD-TC-009485.step1.return.json, TD-TC-009485.step2.void-return.json, TD-TC-009485.step3.totals.json<br>TC-009493 → TD-TC-009493.step1.return.json, TD-TC-009493.step2.void-return.json, TD-TC-009493.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Review:** ❌ confirmed for this example (high confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** CC count 00001; amount/grand total 00001500 for this flow<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/mastercard_credit/MasterCard_Credit_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009226** (BR3_TS11_TC23)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-009226.step1.auth-only.json`, `TD-TC-009226.step2.completion.json`, `TD-TC-009226.step3.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-009226.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`083`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `020`<br>• **Account Number** = **`5196663933849620`**<br>• **Card Discretionary Block Data** = **`320220148087727`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`092261`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-009226.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5196663933849620`**<br>• **Card Discretionary Block Data** = **`3202`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`092261`**<br>• **Approval Number** = **`UYQ1F2`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-009226.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`MZ3AAYCX`**<br>• **Software Version** = **`QQND0U7W`**<br>• **Firmware Version** = **`TTHXJWLT`**<br>• **Sequence Number** = **`092262`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`CC  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** CC count 00001; amount/grand total 00001500 for this flow<br><br>**Check by hand:** step 3, [TD-TC-009226.step3.totals.json line 5](<../../../../30_11_11_full_run/mastercard_credit/test_data/TD-TC-009226.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-009135 → TD-TC-009135.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M').<br><br>**Review:** ❌ confirmed for this example (high confidence).<br><br>**Fix:** Table 049 sub-table 02 present with M or C<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.568** (printed Appendix I-26), Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08: "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=568>)<br>
**ATL105 2026-3, PDF p.583** (printed Appendix I-41), Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02: "This field is required for all subsequent Credential on File transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=583>)<br>
**ATL105 2026-3, PDF p.142** (printed 10-65), Section 10.13.2.4.2 Stored Credential Use Cases: "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=142>)<br>
**ATL105 2026-3, PDF p.631** (printed Appendix J-1), Appendix J. Valid Point-of-Service Entry Mode Codes: "10 Credential on file" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=631>)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243>)<br>
**VARINFO-RULE-098** (compendium p.260) [AI review]: "All subsequent COF txns → 049/02 present (M or C)" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=260>)<br>
**VARINFO-RULE-098** (compendium p.260): "All subsequent COF txns → 049/02 present (M or C) pI-40" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=260>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/mastercard_credit/MasterCard_Credit_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009135** (BR3_TS7_TC32)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved"*<br>**Goal:** Response / oracle check: Purchase/Capture sending Merchant Supplementary Data → Merchant Advice Code returned<br>**File:** `TD-TC-009135.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5161527891760486`**<br>• **Card Discretionary Block Data** = **`0929`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`091351`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `078`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`071Y`** ❌<br>• Table `056` **Stored Credentials Transaction Additional Data**: Length = **`008`**, Data = **`0904C101`**<br><br>**What is wrong.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'). ❌<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049, 056` ❌<br>• **Expected** = Add Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M').<br><br>**Corrected version.** Table 049 sub-table 02 present with M or C<br><br>**Check by hand:** step 1, [TD-TC-009135.json line 27](<../../../../30_11_11_full_run/mastercard_credit/test_data/TD-TC-009135.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-009729 → TD-TC-009729.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Table 005 length is wrong (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Table 005 length is wrong (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '' is declared, but the table data 'AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA' is 983 characters long.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** 983<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.243** (printed 12-29), Section 12.10 Variable Information Data Segment: "Identifies the length of Variable Information (Element No. 113)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243>)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243>)<br>
**ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548>)<br>
**Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=228>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/mastercard_credit/MasterCard_Credit_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009729** (BR3_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Variable Information one byte over its documented maximum length → declined"*<br>**Goal:** Variable Information one byte over its documented maximum length (982)<br>**File:** `TD-TC-009729.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5194112665756134`**<br>• **Card Discretionary Block Data** = **`300520194983167`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`097291`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `1019`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **empty**, Data = **`AAAAAAAAAAAA…`** (983 characters) ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '' is declared, but the table data 'AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA' is 983 characters long. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = 983<br><br>**Corrected version.** 983<br><br>**Check by hand:** step 1, [TD-TC-009729.json line 27](<../../../../30_11_11_full_run/mastercard_credit/test_data/TD-TC-009729.json#L27>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-009730 → TD-TC-009730.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The terminal is described two different ways in the same message (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**The terminal is described two different ways in the same message (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** Table 005 '328' says: 32 entry on a terminal with code 8 (contactless magnetic stripe read capability), which Appendix J note 1 reserves for a terminal with a contactless magstripe reader and no chip. Table 031 '12' says: hybrid reader: contact chip and contactless chip, so the terminal has a chip reader. Both cannot be true for the same terminal: a chip-capable terminal must send 1 (not 8), and a terminal without a chip cannot be 12.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Keep Table 005 = 328 and change Table 031 to 07, which means contactless magnetic stripe read (no contact or contactless chip). Use a separate RFID terminal, not the hybrid chip terminal used by the other test cases.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.562** (printed Appendix I-20), Appendix I. Variable Information Data Layouts - Point-of-Service Terminal Capability Codes (Table 031): "12 = Hybrid Integrated Circuit Card Reader (Contact Chip & Contactless Chip) Capabilities" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=562>)<br>
**ATL105 2026-3, PDF p.562** (printed Appendix I-20), Appendix I. Variable Information Data Layouts - Point-of-Service Terminal Capability Codes (Table 031): "07 = Contactless magnetic stripe read capability (no contact or contactless chip capability)" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=562>)<br>
**ATL105 2026-3, PDF p.632** (printed Appendix J-2), Appendix J. Valid Point-of-Service Entry Mode Codes: "If a Contactless MSR is attached to the POS device and it has no chip capability, then all transactions will use Terminal PIN Entry Capability Mode code 8" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=632>)<br>
**ATL105 2026-3, PDF p.632** (printed Appendix J-2), Appendix J. Valid Point-of-Service Entry Mode Codes: "8 Contactless Magnetic Stripe Read Capability" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=632>)<br>
**ATL105 2026-3, PDF p.632** (printed Appendix J-2), Appendix J. Valid Point-of-Service Entry Mode Codes: "For EMV Contact and Contactless the valid PIN Entry Capability Mode code is 1 and not 8." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=632>)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243>)<br>
**ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548>)<br>
**ATL105 2026-3, PDF p.562** (printed Appendix I-20): definition of Table 031 POS Terminal Capability Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=562>)<br>
**Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=228>)<br>
**Compendium p.232**: Table 031 POS Terminal Capability Code, the table in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=232>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/mastercard_credit/MasterCard_Credit_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009730** (BR3_TS11_TC3)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only Variable Information Indicator value not in its documented valid values → declined"*<br>**Goal:** Variable Information Indicator value not in its documented valid values<br>**File:** `TD-TC-009730.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `020`<br>• **Account Number** = **`5174901109543833`**<br>• **Card Discretionary Block Data** = **`0928`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`097301`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `051`.**<br>• Table `AAA` **Variable Information**: Length = **`003`**, Data = **`000`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`** ⚠️<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`328`** ⚠️<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** Table 005 '328' says: 32 entry on a terminal with code 8 (contactless magnetic stripe read capability), which Appendix J note 1 reserves for a terminal with a contactless magstripe reader and no chip. Table 031 '12' says: hybrid reader: contact chip and contactless chip, so the terminal has a chip reader. Both cannot be true for the same terminal: a chip-capable terminal must send 1 (not 8), and a terminal without a chip cannot be 12. ⚠️<br>• **Actual** = `Table 005 = 328, Table 031 = 12` ⚠️<br>• **Expected** = Keep Table 005 = 328 and change Table 031 to 07, which means contactless magnetic stripe read (no contact or contactless chip). Use a separate RFID terminal, not the hybrid chip terminal used by the other test cases.<br><br>**Corrected version.** Keep Table 005 = 328 and change Table 031 to 07, which means contactless magnetic stripe read (no contact or contactless chip). Use a separate RFID terminal, not the hybrid chip terminal used by the other test cases.<br><br>**Check by hand:** step 1, [TD-TC-009730.json line 27](<../../../../30_11_11_full_run/mastercard_credit/test_data/TD-TC-009730.json#L27>) → Variable Information Data Segment (Segment 111) → `Table 005 and Table 031`

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**3 TCs** (Main)<br>TC-009724 → TD-TC-009724.json<br>TC-009730 → TD-TC-009730.json<br>TC-009731 → TD-TC-009731.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card read from the chip or stripe, but the card data is only an MMYY expiry)<br>`D-13`

</td>
<td align="left" valign="top">

**Card read from the chip or stripe, but the card data is only an MMYY expiry.**<br><br>**What the checker reports:** '0527' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-009723.<br><br>**Fix:** A value that meets: AN, variable length 51.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=79>)<br>
**ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=80>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/mastercard_credit/MasterCard_Credit_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009724** (BR3_TS174_TC1)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only Required field Prompt Code sent empty → declined"*<br>**Goal:** Required field Prompt Code sent empty<br>**File:** `TD-TC-009724.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `070`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`VZ15598162001`**<br>• **Account Number** = **`5125756154372003`**<br>• **Card Discretionary Block Data** = **`0527`** ⚠️<br>• **Pump Lane Number** = **`01`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`097241`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 4: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`00`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`1000000007`**<br><br>**Step 5: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0527' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. ⚠️<br>• **Actual** = `0527` ⚠️<br>• **Expected** = `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.<br><br>**Corrected version.** A value that meets: AN, variable length 51.<br><br>**Check by hand:** step 1, [TD-TC-009724.json line 12](<../../../../30_11_11_full_run/mastercard_credit/test_data/TD-TC-009724.json#L12>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**10 TCs** (Main)<br>TC-009227 → TD-TC-009227.step1.auth-only.json, TD-TC-009227.step2.totals.json<br>TC-009251 → TD-TC-009251.step1.auth-only.json, TD-TC-009251.step2.totals.json<br>TC-009277 → TD-TC-009277.step1.auth-only.json, TD-TC-009277.step2.totals.json<br>TC-009298 → TD-TC-009298.step1.auth-only.json, TD-TC-009298.step2.totals.json<br>TC-009319 → TD-TC-009319.step1.auth-only.json, TD-TC-009319.step2.totals.json<br>TC-009340 → TD-TC-009340.step1.auth-only.json, TD-TC-009340.step2.totals.json<br>TC-009361 → TD-TC-009361.step1.auth-only.json, TD-TC-009361.step2.totals.json<br>TC-009382 → TD-TC-009382.step1.auth-only.json, TD-TC-009382.step2.totals.json<br>TC-009396 → TD-TC-009396.step1.moto-auth-only.json, TD-TC-009396.step2.totals.json<br>TC-009425 → TD-TC-009425.step1.moto-auth-only.json, TD-TC-009425.step2.totals.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** 'AO  ' is not the CC bucket of a MasterCard Credit card.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.365** (printed 13-32), Element 13 Card Label (Chapter 13): "Fixed length of four alphanumeric characters; left-aligned and space-filled" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=60>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/mastercard_credit/MasterCard_Credit_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009227** (BR3_TS11_TC24)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only approved → Totals Request<br>**File:** `TD-TC-009227.step1.auth-only.json`, `TD-TC-009227.step2.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-009227.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`083`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `020`<br>• **Account Number** = **`5184181462205852`**<br>• **Card Discretionary Block Data** = **`310720115388681`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`092271`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-009227.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`V4D52HRH`**<br>• **Software Version** = **`4PYV238Z`**<br>• **Firmware Version** = **`SETJSZHM`**<br>• **Sequence Number** = **`092272`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`AO  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'AO  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `AO  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-009227.step2.totals.json line 20](<../../../../30_11_11_full_run/mastercard_credit/test_data/TD-TC-009227.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**7 TCs** (Data element)<br>TC-009884 → TD-TC-009884.json<br>TC-009886 → TD-TC-009886.json<br>TC-009888 → TD-TC-009888.json<br>TC-009889 → TD-TC-009889.json<br>TC-009898 → TD-TC-009898.json<br>TC-009900 → TD-TC-009900.json<br>TC-009902 → TD-TC-009902.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Card Type Total Count (Totals) is not valid (Negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Card Type Total Count (Totals) is not valid (Negative tests that break a second rule besides the one under test).**<br><br>'' Card Type Total Count is required.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** Card Label, Count and Amount sent together; only the Card Label over-length is the intended violation<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.368** (printed 13-35), Element 16 Card Type Total Count (Chapter 13): "Fixed length of five digits" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=368>)<br>
**ATL105 2026-3, PDF p.368** (printed 13-35), Element 16 Card Type Total Count (Chapter 13): "Valid Codes/Values: 00001–99999" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=368>)<br>
**ATL105 2026-3, PDF p.368** (printed 13-35): definition of Element 16 Card Type Total Count (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=368>)<br>
**Compendium p.61**: Element 16 Card Type Total Count, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=61>)<br><br>
**Detailed report:** [Data element defect 1](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009884** (BRDE_TS6_TC15)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Card Label one byte over its documented maximum length (4)"*<br>**Goal:** Card Label one byte over its documented maximum length (4)<br>**File:** `TD-TC-009884.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br><br>**Step 2: Totals Data Segment (Segment 105), Length `089`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`4C7QT1BE`**<br>• **Software Version** = **`6XSCQHWT`**<br>• **Firmware Version** = **`W6T6RW0B`**<br>• **Sequence Number** = **`098841`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`AAAAA`**<br><br>**What is wrong.** '' Card Type Total Count is required. ❌<br>• **Actual** = `(empty)` ❌<br>• **Expected** = A value that meets: Required.<br><br>**Corrected version.** Card Label, Count and Amount sent together; only the Card Label over-length is the intended violation<br><br>**Check by hand:** step 1, [TD-TC-009884.json line 5](<../../../../30_11_11_full_run/data_element_validation/test_data/TD-TC-009884.json#L5>) → Totals Data Segment (Segment 105) → `CardTypeTotalCount` - this is Element 16 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**24 TCs** (Data element)<br>TC-009833 → TD-TC-009833.json<br>TC-009914 → TD-TC-009914.json<br>TC-009957 → TD-TC-009957.json<br>TC-010008 → TD-TC-010008.json<br>TC-010047 → TD-TC-010047.json<br>TC-010099 → TD-TC-010099.json<br>TC-010167 → TD-TC-010167.json<br>TC-010248 → TD-TC-010248.json<br>TC-010282 → TD-TC-010282.json<br>TC-010288 → TD-TC-010288.json<br>TC-010310 → TD-TC-010310.json<br>TC-010316 → TD-TC-010316.json<br>TC-010336 → TD-TC-010336.json<br>TC-052452 → TD-TC-052452.json<br>TC-052459 → TD-TC-052459.json<br>TC-052468 → TD-TC-052468.json<br>TC-052474 → TD-TC-052474.json<br>TC-052480 → TD-TC-052480.json<br>TC-052485 → TD-TC-052485.json<br>TC-052492 → TD-TC-052492.json<br>TC-052533 → TD-TC-052533.json<br>TC-052552 → TD-TC-052552.json<br>TC-052557 → TD-TC-052557.json<br>TC-052562 → TD-TC-052562.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Account Number is not at its documented maximum length (Positive boundary test: the value is not at the documented limit or is not a valid value))<br>`D-15`

</td>
<td align="left" valign="top">

**Account Number is not at its documented maximum length (Positive boundary test: the value is not at the documented limit or is not a valid value).**<br><br>Note: test_data_meta/TD-TC-052459.meta.json declares AccountNumber as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). The test is meant to send Account Number at exactly 24 characters, but '5563537216241157' has 16, so the boundary is not tested.<br><br>**Review:** ❌ confirmed for this example (high confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 24 characters (documented maximum) for the at-limit boundary test<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357>)<br>
**ATL105 2026-3, PDF p.356** (printed 13-23): definition of Element 2 Account Number (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=356>)<br>
**Compendium p.56**: Element 2 Account Number, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=56>)<br><br>
**Detailed report:** [Data element defect 2](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052459** (BRDE_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Account Number exactly at its documented maximum length (24 bytes) is accepted"*<br>**Goal:** Account Number exactly at its documented maximum length (24 bytes) is accepted<br>**File:** `TD-TC-052459.json`, status `pending_sme`<br><br>**Step 1: Message type.** `ECA/TeleCheck Service Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 110, 111, 113). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5563537216241157`** ❌<br>• **Card Discretionary Block Data** = **`29092011093619824610`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`524591`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Check Data Segment (Segment 110), Length `112`.**<br>• **MICR Data** = **`RCNHRTN5UWMM…`** (50 characters)<br>• **Check Type** = **`P`**<br>• **Customer Phone Number** = **`2755380162`**<br>• **Customer Last Name** = **`KLUVBQ4FHTRVC0F7TD6ARMLW`**<br>• **Check Issue Date** = **`06152025`**<br>• **Alternate MICRIND** = **`Y`**<br><br>**Step 4: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`911`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 5: ECA/ TeleCheck Data Segment Format ® (Segment 113), Length `051`.**<br>• **ECA Tele Check Clerk ID** = **`1`**<br>• **ECA Tele Check Phone Number** = **`8202518016`**<br>• **Merchant Trace ID** = **`KJYPZ9KKUAOM6RT0K0C3PXQJG`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-052459.meta.json declares AccountNumber as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). The test is meant to send Account Number at exactly 24 characters, but '5563537216241157' has 16, so the boundary is not tested. ❌<br>• **Actual** = `5563537216241157` ❌<br>• **Expected** = A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved.<br><br>**Corrected version.** 24 characters (documented maximum) for the at-limit boundary test<br><br>**Check by hand:** step 1, [TD-TC-052459.json line 14](<../../../../30_11_11_full_run/data_element_validation/test_data/TD-TC-052459.json#L14>) → Standard Message Data Segment (Segment 100) → `AccountNumber` - this is Element 2 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**1 TC** (Data element)<br>TC-009828 → TD-TC-009828.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Information Byte (Totals) is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value))<br>`D-15`

</td>
<td align="left" valign="top">

**Information Byte (Totals) is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value).**<br><br>'A' is not a valid Information Byte (?, 0 or 1).<br><br>**Review:** ❌ confirmed for this example (high confidence).<br><br>**Fix:** ? , 0 or 1 (ELEM-A-RULE-063)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.379** (printed 13-46), Element 44 Information Byte (Chapter 13): "0 Single-message transmission" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=379>)<br>
**ATL105 2026-3, PDF p.379** (printed 13-46): definition of Element 44 Information Byte (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=379>)<br>
**Compendium p.65**: Element 44 Information Byte, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=65>)<br><br>
**Detailed report:** [Data element defect 3](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009828** (BRDE_TS6_TC9)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Information Byte exactly at its documented maximum length (1 bytes) is accepted"*<br>**Goal:** Information Byte exactly at its documented maximum length (1 bytes) is accepted<br>**File:** `TD-TC-009828.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br><br>**Step 2: Totals Data Segment (Segment 105), Length `084`.**<br>• **Information Byte** = **`A`** ❌<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`4C7QT1BE`**<br>• **Software Version** = **`6XSCQHWT`**<br>• **Firmware Version** = **`W6T6RW0B`**<br>• **Sequence Number** = **`098281`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br><br>**What is wrong.** 'A' is not a valid Information Byte (?, 0 or 1). ❌<br>• **Actual** = `A` ❌<br>• **Expected** = A value that meets: 'A' = not valid.<br><br>**Corrected version.** ? , 0 or 1 (ELEM-A-RULE-063)<br><br>**Check by hand:** step 1, [TD-TC-009828.json line 8](<../../../../30_11_11_full_run/data_element_validation/test_data/TD-TC-009828.json#L8>) → Totals Data Segment (Segment 105) → `InformationByte` - this is Element 44 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**2 TCs** (Data element)<br>TC-052759 → TD-TC-052759.json<br>TC-052760 → TD-TC-052760.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Test data does not meet a rule check written in its own test case)<br>`D-07`

</td>
<td align="left" valign="top">

**Test data does not meet a rule check written in its own test case.**<br><br>The test case asserts 'Appendix J entry mode codes, Table 005 positions 1-2 (p.638)' (table_slice_in, expect hold), but in the test data: Table 005 is not sent.<br><br>**Review:** ❌ confirmed for this example (high confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** Table 005 positions 1-2 = 91 as the test case rule check asserts<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548>)<br>
**Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=228>)<br><br>
**Detailed report:** [Data element defect 5](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052759** (BRDE_TS31_TC2)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Loyalty Card Transaction Request – Message structure: Minimal field-inclusion profile request is accepted"*<br>**Goal:** Minimal field-inclusion profile request is accepted<br>**File:** `TD-TC-052759.json`, status `blocked_verification`<br><br>**Step 1: Message type.** `Loyalty Card Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 108). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `040`<br>• **Account Number** = **`5564356171432472`**<br>• **Card Discretionary Block Data** = **`0927`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`527591`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Loyalty Card Data Segment (Segment 108), Length `029`.**<br>• **Loyalty Program ID** = **`404881`**<br>• **Payment Tender Type** = **`VS`**<br><br>**What is wrong.** The test case asserts 'Appendix J entry mode codes, Table 005 positions 1-2 (p.638)' (table_slice_in, expect hold), but in the test data: Table 005 is not sent. ❌<br>• **Actual** = `rule_checks DIM-ENTRY-MODE (step 1)` = `null` ❌<br>• **Expected** = Correct the test data (or the rule check) so that the assertion holds.<br><br>**Corrected version.** Table 005 positions 1-2 = 91 as the test case rule check asserts<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 847](<../../../../30_11_11_full_run/data_element_validation/test_cases/test_cases.jsonl#L847>)) → `rule_checks DIM-ENTRY-MODE (step 1)`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**1 TC** (Data element)<br>TC-052760 → TD-TC-052760.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Another data segment is longer than its ATL105 maximum or breaks its TLV layout)<br>`D-12`

</td>
<td align="left" valign="top">

**Another data segment is longer than its ATL105 maximum or breaks its TLV layout.**<br><br>The segment is 160 characters long; ATL105 allows at most 142.<br><br>**Review:** ❌ confirmed for this example (medium confidence).<br><br>**Fix:** At most 142 (SEG-RULE-060)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.235** (printed 12-21), Section 12.7 Loyalty Card Data Segment: "All fields are separated by Field Separators, with a Field Separator following Field No. 13." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=235>)<br>
**ATL105 2026-3, PDF p.235** (printed 12-21), Section 12.7 Loyalty Card Data Segment: "It has a maximum length of 142 alphanumeric characters" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=235>)<br>
**ATL105 2026-3, PDF p.235** (printed 12-21): definition of Segment 108 12.7 Loyalty Card Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=235>)<br><br>
**Detailed report:** [Data element defect 6](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052760** (BRDE_TS31_TC1)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Loyalty Card Transaction Request – Message structure: Maximal field-inclusion profile request is accepted"*<br>**Goal:** Maximal field-inclusion profile request is accepted<br>**File:** `TD-TC-052760.json`, status `blocked_verification`<br><br>**Step 1: Message type.** `Loyalty Card Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 108). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `122`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `040`<br>• **Account Number** = **`5569150598084619`**<br>• **Card Discretionary Block Data** = **`0625`**<br>• **Encrypted PIN Block Data** = **`1965E547707C889AFD48D3F0DE814F10F293`**<br>• **Pump Lane Number** = **`1`**<br>• **Fuel Purchase Amount** = **`1`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Tax Amount** = **`1`**<br>• **Cash Amount** = **`1`**<br>• **Sequence Number** = **`527601`**<br>• **Local Date and Local Time** = **`0615251430`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Loyalty Card Data Segment (Segment 108), Length `160`.**<br>• **Loyalty Program ID** = **`404881`**<br>• **Loyalty Account Number** = **`836043488700688814054596`**<br>• **Pointsto Redeem** = **`114060`**<br>• **Coupon ID** = **`5947186004189780842`**<br>• **Coupon Amount** = **`75863416`**<br>• **Update Code** = **`A`**<br>• **Street Address** = **`25817`**<br>• **Phone Number Loyalty** = **`2579207291`**<br>• **Payment Tender Type** = **`VS`**<br>• **Loyalty Track2Data** = **`69873372178575846458029372703936700392`**<br>• **Loyalty Information Version** = **`1`**<br>• **Unit of Work** = **`5557587983853965719`**<br><br>**What is wrong.** The segment is 160 characters long; ATL105 allows at most 142. ❌<br>• **Actual** = `160` ❌<br>• **Expected** = Keep the segment within 142 characters.<br><br>**Corrected version.** At most 142 (SEG-RULE-060)<br><br>**Check by hand:** step 1, [TD-TC-052760.json line 27](<../../../../30_11_11_full_run/data_element_validation/test_data/TD-TC-052760.json#L27>) → Loyalty Card Data Segment (Segment 108)

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**138 TCs** (Data element)<br>TC-052445 → TD-TC-052445.json<br>TC-052446 → TD-TC-052446.json<br>TC-052448 → TD-TC-052448.json<br>TC-052449 → TD-TC-052449.json<br>TC-052450 → TD-TC-052450.json<br>TC-052451 → TD-TC-052451.json<br>TC-052453 → TD-TC-052453.json<br>TC-052454 → TD-TC-052454.json<br>TC-052455 → TD-TC-052455.json<br>TC-052456 → TD-TC-052456.json<br>TC-052457 → TD-TC-052457.json<br>TC-052458 → TD-TC-052458.json<br>TC-052460 → TD-TC-052460.json<br>TC-052461 → TD-TC-052461.json<br>TC-052463 → TD-TC-052463.json<br>TC-052464 → TD-TC-052464.json<br>TC-052466 → TD-TC-052466.json<br>TC-052467 → TD-TC-052467.json<br>TC-052469 → TD-TC-052469.json<br>TC-052470 → TD-TC-052470.json<br>TC-052473 → TD-TC-052473.json<br>TC-052475 → TD-TC-052475.json<br>TC-052476 → TD-TC-052476.json<br>TC-052479 → TD-TC-052479.json<br>TC-052481 → TD-TC-052481.json<br>TC-052482 → TD-TC-052482.json<br>TC-052484 → TD-TC-052484.json<br>TC-052486 → TD-TC-052486.json<br>TC-052487 → TD-TC-052487.json<br>TC-052488 → TD-TC-052488.json<br>TC-052491 → TD-TC-052491.json<br>TC-052493 → TD-TC-052493.json<br>TC-052494 → TD-TC-052494.json<br>TC-052497 → TD-TC-052497.json<br>TC-052499 → TD-TC-052499.json<br>TC-052500 → TD-TC-052500.json<br>TC-052501 → TD-TC-052501.json<br>TC-052502 → TD-TC-052502.json<br>TC-052505 → TD-TC-052505.json<br>TC-052507 → TD-TC-052507.json<br>TC-052508 → TD-TC-052508.json<br>TC-052509 → TD-TC-052509.json<br>TC-052511 → TD-TC-052511.json<br>TC-052512 → TD-TC-052512.json<br>TC-052514 → TD-TC-052514.json<br>TC-052515 → TD-TC-052515.json<br>TC-052516 → TD-TC-052516.json<br>TC-052517 → TD-TC-052517.json<br>TC-052518 → TD-TC-052518.json<br>TC-052570 → TD-TC-052570.json<br>TC-052571 → TD-TC-052571.json<br>TC-052573 → TD-TC-052573.json<br>TC-052574 → TD-TC-052574.json<br>TC-052575 → TD-TC-052575.json<br>TC-052577 → TD-TC-052577.json<br>TC-052578 → TD-TC-052578.json<br>TC-052580 → TD-TC-052580.json<br>TC-052581 → TD-TC-052581.json<br>TC-052582 → TD-TC-052582.json<br>TC-052584 → TD-TC-052584.json<br>TC-052585 → TD-TC-052585.json<br>TC-052587 → TD-TC-052587.json<br>TC-052588 → TD-TC-052588.json<br>TC-052589 → TD-TC-052589.json<br>TC-052590 → TD-TC-052590.json<br>TC-052592 → TD-TC-052592.json<br>TC-052593 → TD-TC-052593.json<br>TC-052595 → TD-TC-052595.json<br>TC-052596 → TD-TC-052596.json<br>TC-052598 → TD-TC-052598.json<br>TC-052599 → TD-TC-052599.json<br>TC-052601 → TD-TC-052601.json<br>TC-052602 → TD-TC-052602.json<br>TC-052603 → TD-TC-052603.json<br>TC-052604 → TD-TC-052604.json<br>TC-052605 → TD-TC-052605.json<br>TC-052606 → TD-TC-052606.json<br>TC-052607 → TD-TC-052607.json<br>TC-052608 → TD-TC-052608.json<br>TC-052609 → TD-TC-052609.json<br>TC-052610 → TD-TC-052610.json<br>TC-052611 → TD-TC-052611.json<br>TC-052612 → TD-TC-052612.json<br>TC-052613 → TD-TC-052613.json<br>TC-052614 → TD-TC-052614.json<br>TC-052617 → TD-TC-052617.json<br>TC-052618 → TD-TC-052618.json<br>TC-052619 → TD-TC-052619.json<br>TC-052620 → TD-TC-052620.json<br>TC-052621 → TD-TC-052621.json<br>TC-052625 → TD-TC-052625.json<br>TC-052626 → TD-TC-052626.json<br>TC-052628 → TD-TC-052628.json<br>TC-052629 → TD-TC-052629.json<br>TC-052630 → TD-TC-052630.json<br>TC-052632 → TD-TC-052632.json<br>TC-052633 → TD-TC-052633.json<br>TC-052635 → TD-TC-052635.json<br>TC-052636 → TD-TC-052636.json<br>TC-052638 → TD-TC-052638.json<br>TC-052639 → TD-TC-052639.json<br>TC-052641 → TD-TC-052641.json<br>TC-052642 → TD-TC-052642.json<br>TC-052644 → TD-TC-052644.json<br>TC-052645 → TD-TC-052645.json<br>TC-052647 → TD-TC-052647.json<br>TC-052648 → TD-TC-052648.json<br>TC-052649 → TD-TC-052649.json<br>TC-052753 → TD-TC-052753.json<br>TC-052754 → TD-TC-052754.json<br>TC-052755 → TD-TC-052755.json<br>TC-052756 → TD-TC-052756.json<br>TC-052757 → TD-TC-052757.json<br>TC-052758 → TD-TC-052758.json<br>TC-052761 → TD-TC-052761.json<br>TC-052762 → TD-TC-052762.json<br>TC-052763 → TD-TC-052763.json<br>TC-052764 → TD-TC-052764.json<br>TC-052765 → TD-TC-052765.json<br>TC-052766 → TD-TC-052766.json<br>TC-052767 → TD-TC-052767.json<br>TC-052768 → TD-TC-052768.json<br>TC-052769 → TD-TC-052769.json<br>TC-052770 → TD-TC-052770.json<br>TC-052771 → TD-TC-052771.json<br>TC-052772 → TD-TC-052772.json<br>TC-052773 → TD-TC-052773.json<br>TC-052774 → TD-TC-052774.json<br>TC-052775 → TD-TC-052775.json<br>TC-052776 → TD-TC-052776.json<br>TC-052777 → TD-TC-052777.json<br>TC-052780 → TD-TC-052780.json<br>TC-052781 → TD-TC-052781.json<br>TC-052782 → TD-TC-052782.json<br>TC-052783 → TD-TC-052783.json<br>TC-052784 → TD-TC-052784.json<br>TC-052785 → TD-TC-052785.json<br>TC-052786 → TD-TC-052786.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The file is not a Financial Transaction Request (Negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**The file is not a Financial Transaction Request (Negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** The test data root must be 'Financial Transaction Request' or 'EMV Financial Transaction Request'.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Regenerate the test data file.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.164** (printed 11-4), Section 11.1 Financial Transactions (Data Section No. 1): "All Financial Transaction Requests contain Element Nos. 55 and 63." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=164>)<br><br>
**Detailed report:** [Data element defect 7](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052445** (BRDE_TS1_TC52)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Segment Type differs from its fixed value '100'"*<br>**Goal:** Segment Type differs from its fixed value '100'<br>**File:** `TD-TC-052445.json`, status `pending_sme`<br><br>**Step 1: Message type.** `ECA/TeleCheck Service Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 101, 110, 111, 113). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 101), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5564645795049104`**<br>• **Card Discretionary Block Data** = **`29122018539526971110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`524451`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Check Data Segment (Segment 110), Length `112`.**<br>• **MICR Data** = **`RCNHRTN5UWMM…`** (50 characters)<br>• **Check Type** = **`P`**<br>• **Customer Phone Number** = **`2755380162`**<br>• **Customer Last Name** = **`KLUVBQ4FHTRVC0F7TD6ARMLW`**<br>• **Check Issue Date** = **`06152025`**<br>• **Alternate MICRIND** = **`Y`**<br><br>**Step 4: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`911`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 5: ECA/ TeleCheck Data Segment Format ® (Segment 113), Length `051`.**<br>• **ECA Tele Check Clerk ID** = **`1`**<br>• **ECA Tele Check Phone Number** = **`8202518016`**<br>• **Merchant Trace ID** = **`KJYPZ9KKUAOM6RT0K0C3PXQJG`**<br><br>**The question.** The test data root must be 'Financial Transaction Request' or 'EMV Financial Transaction Request'. ⚠️<br>• **Actual** = `ECA/TeleCheck Service Transaction Request` ⚠️<br>• **Expected** = Regenerate the test data file.<br><br>**Corrected version.** Regenerate the test data file.<br><br>**Check by hand:** TD-TC-052445.json

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**124 TCs** (Data element)<br>TC-052525 → TD-TC-052525.json<br>TC-052623 → TD-TC-052623.json<br>TC-052624 → TD-TC-052624.json<br>TC-052650 → TD-TC-052650.json<br>TC-052651 → TD-TC-052651.json<br>TC-052653 → TD-TC-052653.json<br>TC-052654 → TD-TC-052654.json<br>TC-052655 → TD-TC-052655.json<br>TC-052657 → TD-TC-052657.json<br>TC-052658 → TD-TC-052658.json<br>TC-052659 → TD-TC-052659.json<br>TC-052660 → TD-TC-052660.json<br>TC-052662 → TD-TC-052662.json<br>TC-052663 → TD-TC-052663.json<br>TC-052664 → TD-TC-052664.json<br>TC-052667 → TD-TC-052667.json<br>TC-052668 → TD-TC-052668.json<br>TC-052669 → TD-TC-052669.json<br>TC-052671 → TD-TC-052671.json<br>TC-052672 → TD-TC-052672.json<br>TC-052673 → TD-TC-052673.json<br>TC-052674 → TD-TC-052674.json<br>TC-052676 → TD-TC-052676.json<br>TC-052677 → TD-TC-052677.json<br>TC-052678 → TD-TC-052678.json<br>TC-052679 → TD-TC-052679.json<br>TC-052680 → TD-TC-052680.json<br>TC-052683 → TD-TC-052683.json<br>TC-052685 → TD-TC-052685.json<br>TC-052686 → TD-TC-052686.json<br>TC-052687 → TD-TC-052687.json<br>TC-052688 → TD-TC-052688.json<br>TC-052689 → TD-TC-052689.json<br>TC-052690 → TD-TC-052690.json<br>TC-052691 → TD-TC-052691.json<br>TC-052692 → TD-TC-052692.json<br>TC-052693 → TD-TC-052693.json<br>TC-052694 → TD-TC-052694.json<br>TC-052695 → TD-TC-052695.json<br>TC-052696 → TD-TC-052696.json<br>TC-052697 → TD-TC-052697.json<br>TC-052698 → TD-TC-052698.json<br>TC-052699 → TD-TC-052699.json<br>TC-052700 → TD-TC-052700.json<br>TC-052701 → TD-TC-052701.json<br>TC-052702 → TD-TC-052702.json<br>TC-052703 → TD-TC-052703.json<br>TC-052704 → TD-TC-052704.json<br>TC-052705 → TD-TC-052705.json<br>TC-052706 → TD-TC-052706.json<br>TC-052709 → TD-TC-052709.json<br>TC-052710 → TD-TC-052710.json<br>TC-052719 → TD-TC-052719.json<br>TC-052720 → TD-TC-052720.json<br>TC-052721 → TD-TC-052721.json<br>TC-052722 → TD-TC-052722.json<br>TC-052723 → TD-TC-052723.json<br>TC-052724 → TD-TC-052724.json<br>TC-052725 → TD-TC-052725.json<br>TC-052726 → TD-TC-052726.json<br>TC-052727 → TD-TC-052727.json<br>TC-052728 → TD-TC-052728.json<br>TC-052729 → TD-TC-052729.json<br>TC-052730 → TD-TC-052730.json<br>TC-052731 → TD-TC-052731.json<br>TC-052732 → TD-TC-052732.json<br>TC-052733 → TD-TC-052733.json<br>TC-052734 → TD-TC-052734.json<br>TC-052735 → TD-TC-052735.json<br>TC-052736 → TD-TC-052736.json<br>TC-052737 → TD-TC-052737.json<br>TC-052743 → TD-TC-052743.json<br>TC-052744 → TD-TC-052744.json<br>TC-052745 → TD-TC-052745.json<br>TC-052746 → TD-TC-052746.json<br>TC-052747 → TD-TC-052747.json<br>TC-052748 → TD-TC-052748.json<br>TC-052749 → TD-TC-052749.json<br>TC-052750 → TD-TC-052750.json<br>TC-052751 → TD-TC-052751.json<br>TC-052752 → TD-TC-052752.json<br>TC-052787 → TD-TC-052787.json<br>TC-052788 → TD-TC-052788.json<br>TC-052789 → TD-TC-052789.json<br>TC-052791 → TD-TC-052791.json<br>TC-052792 → TD-TC-052792.json<br>TC-052793 → TD-TC-052793.json<br>TC-052794 → TD-TC-052794.json<br>TC-052795 → TD-TC-052795.json<br>TC-052796 → TD-TC-052796.json<br>TC-052797 → TD-TC-052797.json<br>TC-052805 → TD-TC-052805.json<br>TC-052806 → TD-TC-052806.json<br>TC-052807 → TD-TC-052807.json<br>TC-052808 → TD-TC-052808.json<br>TC-052809 → TD-TC-052809.json<br>TC-052810 → TD-TC-052810.json<br>TC-052811 → TD-TC-052811.json<br>TC-052812 → TD-TC-052812.json<br>TC-052813 → TD-TC-052813.json<br>TC-052814 → TD-TC-052814.json<br>TC-052815 → TD-TC-052815.json<br>TC-052816 → TD-TC-052816.json<br>TC-052820 → TD-TC-052820.json<br>TC-052821 → TD-TC-052821.json<br>TC-052822 → TD-TC-052822.json<br>TC-052823 → TD-TC-052823.json<br>TC-052824 → TD-TC-052824.json<br>TC-052825 → TD-TC-052825.json<br>TC-052826 → TD-TC-052826.json<br>TC-052827 → TD-TC-052827.json<br>TC-052828 → TD-TC-052828.json<br>TC-052829 → TD-TC-052829.json<br>TC-052830 → TD-TC-052830.json<br>TC-052831 → TD-TC-052831.json<br>TC-052832 → TD-TC-052832.json<br>TC-052833 → TD-TC-052833.json<br>TC-052834 → TD-TC-052834.json<br>TC-052835 → TD-TC-052835.json<br>TC-052836 → TD-TC-052836.json<br>TC-052837 → TD-TC-052837.json<br>TC-052838 → TD-TC-052838.json<br>TC-052839 → TD-TC-052839.json<br>TC-052840 → TD-TC-052840.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Account Number is not valid (Negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Account Number is not valid (Negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** 'TOTALS REQUEST' fails the card-number check digit (Luhn).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-052707.<br><br>**Fix:** A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357>)<br>
**ATL105 2026-3, PDF p.356** (printed 13-23): definition of Element 2 Account Number (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=356>)<br>
**Compendium p.56**: Element 2 Account Number, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=56>)<br><br>
**Detailed report:** [Data element defect 8](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052525** (BRDE_TS1_TC73)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Card Discretionary Block Data of a manually entered card is not a valid MMYY expiration date (impossible month)"*<br>**Goal:** Card Discretionary Block Data of a manually entered card is not a valid MMYY expiration date (impossible month)<br>**File:** `TD-TC-052525.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `070`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`TOTALS REQUEST`** ⚠️<br>• **Card Discretionary Block Data** = **`1326`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`525251`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** 'TOTALS REQUEST' fails the card-number check digit (Luhn). ⚠️<br>• **Actual** = `TOTALS REQUEST` ⚠️<br>• **Expected** = A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).<br><br>**Corrected version.** A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).<br><br>**Check by hand:** step 1, [TD-TC-052525.json line 14](<../../../../30_11_11_full_run/data_element_validation/test_data/TD-TC-052525.json#L14>) → Standard Message Data Segment (Segment 100) → `AccountNumber` - this is Element 2 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**39 TCs** (Data element)<br>TC-052519 → TD-TC-052519.json<br>TC-052520 → TD-TC-052520.json<br>TC-052521 → TD-TC-052521.json<br>TC-052522 → TD-TC-052522.json<br>TC-052523 → TD-TC-052523.json<br>TC-052524 → TD-TC-052524.json<br>TC-052526 → TD-TC-052526.json<br>TC-052527 → TD-TC-052527.json<br>TC-052529 → TD-TC-052529.json<br>TC-052530 → TD-TC-052530.json<br>TC-052531 → TD-TC-052531.json<br>TC-052532 → TD-TC-052532.json<br>TC-052534 → TD-TC-052534.json<br>TC-052535 → TD-TC-052535.json<br>TC-052536 → TD-TC-052536.json<br>TC-052537 → TD-TC-052537.json<br>TC-052538 → TD-TC-052538.json<br>TC-052541 → TD-TC-052541.json<br>TC-052543 → TD-TC-052543.json<br>TC-052544 → TD-TC-052544.json<br>TC-052545 → TD-TC-052545.json<br>TC-052546 → TD-TC-052546.json<br>TC-052548 → TD-TC-052548.json<br>TC-052549 → TD-TC-052549.json<br>TC-052550 → TD-TC-052550.json<br>TC-052551 → TD-TC-052551.json<br>TC-052553 → TD-TC-052553.json<br>TC-052554 → TD-TC-052554.json<br>TC-052555 → TD-TC-052555.json<br>TC-052556 → TD-TC-052556.json<br>TC-052558 → TD-TC-052558.json<br>TC-052559 → TD-TC-052559.json<br>TC-052560 → TD-TC-052560.json<br>TC-052561 → TD-TC-052561.json<br>TC-052563 → TD-TC-052563.json<br>TC-052564 → TD-TC-052564.json<br>TC-052565 → TD-TC-052565.json<br>TC-052568 → TD-TC-052568.json<br>TC-052569 → TD-TC-052569.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0011' has Card Type '011', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Data element defect 9](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052519** (BRDE_TS1_TC76)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Encrypted PIN Block Data omitted on a DEBIT transaction"*<br>**Goal:** Encrypted PIN Block Data omitted on a DEBIT transaction<br>**File:** `TD-TC-052519.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011` ⚠️<br>• **Account Number** = **`5533567582412204`**<br>• **Card Discretionary Block Data** = **`27032015167550971310`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`525191`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0011' has Card Type '011', not 020 (Credit). ⚠️<br>• **Actual** = `0011` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-052519.json line 10](<../../../../30_11_11_full_run/data_element_validation/test_data/TD-TC-052519.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**12 TCs** (Data element)<br>TC-052753 → TD-TC-052753.json<br>TC-052754 → TD-TC-052754.json<br>TC-052755 → TD-TC-052755.json<br>TC-052756 → TD-TC-052756.json<br>TC-052757 → TD-TC-052757.json<br>TC-052758 → TD-TC-052758.json<br>TC-052761 → TD-TC-052761.json<br>TC-052762 → TD-TC-052762.json<br>TC-052763 → TD-TC-052763.json<br>TC-052764 → TD-TC-052764.json<br>TC-052765 → TD-TC-052765.json<br>TC-052782 → TD-TC-052782.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Test data does not meet the test case's own rule check DIM-ENTRY-MODE (Negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Test data does not meet the test case's own rule check DIM-ENTRY-MODE (Negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** The test case asserts 'Appendix J entry mode codes, Table 005 positions 1-2 (p.638)' (table_slice_in, expect hold), but in the test data: Table 005 is not sent.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Correct the test data (or the rule check) so that the assertion holds.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548>)<br>
**Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=228>)<br><br>
**Detailed report:** [Data element defect 10](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052753** (BRDE_TS31_TC4)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Loyalty Card Transaction Request – Message structure: Required field Information Byte omitted"*<br>**Goal:** Required field Information Byte omitted<br>**File:** `TD-TC-052753.json`, status `blocked_verification`<br><br>**Step 1: Message type.** `Loyalty Card Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 108). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `071`.**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `040`<br>• **Account Number** = **`5532640890336760`**<br>• **Card Discretionary Block Data** = **`0228`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`527531`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Loyalty Card Data Segment (Segment 108), Length `120`.**<br>• **Loyalty Program ID** = **`404881`**<br>• **Pointsto Redeem** = **`114060`**<br>• **Coupon ID** = **`5947186004189780842`**<br>• **Coupon Amount** = **`75863416`**<br>• **Payment Tender Type** = **`VS`**<br>• **Loyalty Track2Data** = **`30977349222680045492814799320875548874`**<br>• **Loyalty Information Version** = **`1`**<br>• **Unit of Work** = **`5557587983853965719`**<br><br>**The question.** The test case asserts 'Appendix J entry mode codes, Table 005 positions 1-2 (p.638)' (table_slice_in, expect hold), but in the test data: Table 005 is not sent. ⚠️<br>• **Actual** = `rule_checks DIM-ENTRY-MODE (step 1)` = `null` ⚠️<br>• **Expected** = Correct the test data (or the rule check) so that the assertion holds.<br><br>**Corrected version.** Correct the test data (or the rule check) so that the assertion holds.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 841](<../../../../30_11_11_full_run/data_element_validation/test_cases/test_cases.jsonl#L841>)) → `rule_checks DIM-ENTRY-MODE (step 1)`

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**8 TCs** (Data element)<br>TC-009884 → TD-TC-009884.json<br>TC-009886 → TD-TC-009886.json<br>TC-009888 → TD-TC-009888.json<br>TC-009889 → TD-TC-009889.json<br>TC-009890 → TD-TC-009890.json<br>TC-009892 → TD-TC-009892.json<br>TC-009894 → TD-TC-009894.json<br>TC-009895 → TD-TC-009895.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card Type Total Amount (Totals) is not valid (Negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Card Type Total Amount (Totals) is not valid (Negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '' Card Type Total Amount is required.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** A value that meets: Required.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.367** (printed 13-34), Element 15 Card Type Total Amount (Chapter 13): "Fixed length of eight digits with two assumed decimal places" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=367>)<br>
**ATL105 2026-3, PDF p.367** (printed 13-34): definition of Element 15 Card Type Total Amount (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=367>)<br>
**Compendium p.61**: Element 15 Card Type Total Amount, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=61>)<br><br>
**Detailed report:** [Data element defect 11](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009884** (BRDE_TS6_TC15)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Card Label one byte over its documented maximum length (4)"*<br>**Goal:** Card Label one byte over its documented maximum length (4)<br>**File:** `TD-TC-009884.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br><br>**Step 2: Totals Data Segment (Segment 105), Length `089`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`4C7QT1BE`**<br>• **Software Version** = **`6XSCQHWT`**<br>• **Firmware Version** = **`W6T6RW0B`**<br>• **Sequence Number** = **`098841`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`AAAAA`**<br><br>**The question.** '' Card Type Total Amount is required. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = A value that meets: Required.<br><br>**Corrected version.** A value that meets: Required.<br><br>**Check by hand:** step 1, [TD-TC-009884.json line 5](<../../../../30_11_11_full_run/data_element_validation/test_data/TD-TC-009884.json#L5>) → Totals Data Segment (Segment 105) → `CardTypeTotalAmount` - this is Element 15 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**7 TCs** (Data element)<br>TC-009890 → TD-TC-009890.json<br>TC-009892 → TD-TC-009892.json<br>TC-009894 → TD-TC-009894.json<br>TC-009895 → TD-TC-009895.json<br>TC-009898 → TD-TC-009898.json<br>TC-009900 → TD-TC-009900.json<br>TC-009902 → TD-TC-009902.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card Label (Totals) is not valid (Negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Card Label (Totals) is not valid (Negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '' Card Label is required.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** A value that meets: Required.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.365** (printed 13-32), Element 13 Card Label (Chapter 13): "Fixed length of four alphanumeric characters; left-aligned and space-filled" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=60>)<br><br>
**Detailed report:** [Data element defect 12](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009890** (BRDE_TS6_TC17)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Card Type Total Count one byte over its documented maximum length (5)"*<br>**Goal:** Card Type Total Count one byte over its documented maximum length (5)<br>**File:** `TD-TC-009890.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br><br>**Step 2: Totals Data Segment (Segment 105), Length `090`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`4C7QT1BE`**<br>• **Software Version** = **`6XSCQHWT`**<br>• **Firmware Version** = **`W6T6RW0B`**<br>• **Sequence Number** = **`098901`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Type Total Count** = **`000000`**<br><br>**The question.** '' Card Label is required. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = A value that meets: Required.<br><br>**Corrected version.** A value that meets: Required.<br><br>**Check by hand:** step 1, [TD-TC-009890.json line 5](<../../../../30_11_11_full_run/data_element_validation/test_data/TD-TC-009890.json#L5>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**6 TCs** (Data element)<br>TC-052723 → TD-TC-052723.json<br>TC-052728 → TD-TC-052728.json<br>TC-052733 → TD-TC-052733.json<br>TC-052738 → TD-TC-052738.json<br>TC-052743 → TD-TC-052743.json<br>TC-052748 → TD-TC-052748.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Table 005 value is not valid (Negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Table 005 value is not valid (Negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** 021<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.548** (printed Appendix I-6), Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005): "Point-of-Service Entry Mode Information" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548>)<br>
**ATL105 2026-3, PDF p.631** (printed Appendix J-1), Appendix J. Valid Point-of-Service Entry Mode Codes: "02 Magnetic stripe read with partial track data" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=631>)<br>
**ATL105 2026-3, PDF p.632** (printed Appendix J-2), Appendix J. Valid Point-of-Service Entry Mode Codes: "1 PIN entry capability (including both EMV Contact and Contactless)" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=632>)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243>)<br>
**ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548>)<br>
**Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=228>)<br><br>
**Detailed report:** [Data element defect 13](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052723** (BRDE_TS30_TC15)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Message structure: Required field Information Byte omitted (Authorization Only)"*<br>**Goal:** Required field Information Byte omitted (Authorization Only)<br>**File:** `TD-TC-052723.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `081`.**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `020`<br>• **Account Number** = **`348249523132912`**<br>• **Card Discretionary Block Data** = **`310710143403445`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`527231`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-052723.json line 27](<../../../../30_11_11_full_run/data_element_validation/test_data/TD-TC-052723.json#L27>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**3 TCs** (Data element)<br>TC-052623 → TD-TC-052623.json<br>TC-052624 → TD-TC-052624.json<br>TC-052719 → TD-TC-052719.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Table 030 (POS Condition Code) is missing (Negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Table 030 (POS Condition Code) is missing (Negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.561** (printed Appendix I-19), Appendix I. Variable Information Data Layouts - POS Condition Code (Table 030): "Required for all EMV transactions, all internet based transactions (Ex: Mobile Commerce, ecommerce and In App), and all Credential on File transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=561>)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243>)<br>
**ATL105 2026-3, PDF p.561** (printed Appendix I-19): definition of Table 030 POS Condition Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=561>)<br>
**Compendium p.232**: Table 030 POS Condition Code, the table in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=232>)<br><br>
**Detailed report:** [Data element defect 14](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p14>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052623** (BRDE_TS10_TC10)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment: POS Additional Information Indicator - Initial/Credential on File Indicator (Sub Table 08): code 'X' outside its documented valid codes I/C"*<br>**Goal:** Table 032 POS Additional Information Indicator - Initial/Credential on File Indicator (Sub Table 08): code 'X' outside its documented valid codes I/C<br>**File:** `TD-TC-052623.json`, status `requires_review`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `071`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`349478657130363`**<br>• **Card Discretionary Block Data** = **`0529`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`526231`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `038`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001X`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 032, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-052623.json line 27](<../../../../30_11_11_full_run/data_element_validation/test_data/TD-TC-052623.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**2 TCs** (Data element)<br>TC-052623 → TD-TC-052623.json<br>TC-052624 → TD-TC-052624.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The Credential on File indicators are missing (Negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**The Credential on File indicators are missing (Negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.568** (printed Appendix I-26), Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08: "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=568>)<br>
**ATL105 2026-3, PDF p.583** (printed Appendix I-41), Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02: "This field is required for all subsequent Credential on File transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=583>)<br>
**ATL105 2026-3, PDF p.142** (printed 10-65), Section 10.13.2.4.2 Stored Credential Use Cases: "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=142>)<br>
**ATL105 2026-3, PDF p.631** (printed Appendix J-1), Appendix J. Valid Point-of-Service Entry Mode Codes: "10 Credential on file" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=631>)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243>)<br><br>
**Detailed report:** [Data element defect 15](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p15>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052623** (BRDE_TS10_TC10)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment: POS Additional Information Indicator - Initial/Credential on File Indicator (Sub Table 08): code 'X' outside its documented valid codes I/C"*<br>**Goal:** Table 032 POS Additional Information Indicator - Initial/Credential on File Indicator (Sub Table 08): code 'X' outside its documented valid codes I/C<br>**File:** `TD-TC-052623.json`, status `requires_review`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `071`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`349478657130363`**<br>• **Card Discretionary Block Data** = **`0529`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`526231`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `038`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001X`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 032, 031` ⚠️<br>• **Expected** = Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-052623.json line 27](<../../../../30_11_11_full_run/data_element_validation/test_data/TD-TC-052623.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**1 TC** (Data element)<br>TC-010451 → TD-TC-010451.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The Totals Request carries the wrong segments (Negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**The Totals Request carries the wrong segments (Negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** A Totals Request contains Data Section 1 and the Totals Data Segment (105) only.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Send only the Totals Data Segment.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.175** (printed 11-15), Section 11.4.1.1 Totals Request: "Note: Totals Request messages do not contain Data Section No. 2 [Standard Message Data Segment (Data Segment No. 100)]." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=175>)<br><br>
**Detailed report:** [Data element defect 16](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p16>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010451** (BRDE_TS34_TC6)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Totals Request – Message structure: required Totals Data Segment omitted"*<br>**Goal:** required segment 105 Totals Data Segment omitted<br>**File:** `TD-TC-010451.json`, status `ready`<br><br>**Step 1: Message type.** `Totals Request`, version **`ATL105`**, **Number of Segments** = **`None`** (Segments none). ⚠️ (declared `None`, 0 block(s) present)<br><br>**The question.** A Totals Request contains Data Section 1 and the Totals Data Segment (105) only. ⚠️<br>• **Actual** = `(none)` ⚠️<br>• **Expected** = Send only the Totals Data Segment.<br><br>**Corrected version.** Send only the Totals Data Segment.<br><br>**Check by hand:** TD-TC-010451.json

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**1 TC** (Data element)<br>TC-052782 → TD-TC-052782.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Variable Information Data Segment is in the test case but not in the test data (Negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Variable Information Data Segment is in the test case but not in the test data (Negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** The test case request carries this segment with values, but the test data file does not send it.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Regenerate the test data file from the test case.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243>)<br><br>
**Detailed report:** [Data element defect 17](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p17>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052782** (BRDE_TS32_TC20)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS ECA/TeleCheck Service Transaction Request – Message structure: required Variable Information Data Segment omitted"*<br>**Goal:** required segment 111 Variable Information Data Segment omitted<br>**File:** `TD-TC-052782.json`, status `blocked_verification`<br><br>**Step 1: Message type.** `ECA/TeleCheck Service Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 110, 113). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5568989699486475`**<br>• **Card Discretionary Block Data** = **`1231`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`527821`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Check Data Segment (Segment 110), Length `112`.**<br>• **MICR Data** = **`RCNHRTN5UWMM…`** (50 characters)<br>• **Check Type** = **`P`**<br>• **Customer Phone Number** = **`2755380162`**<br>• **Customer Last Name** = **`KLUVBQ4FHTRVC0F7TD6ARMLW`**<br>• **Check Issue Date** = **`06152025`**<br>• **Alternate MICRIND** = **`Y`**<br><br>**Step 4: ECA/ TeleCheck Data Segment Format ® (Segment 113), Length `051`.**<br>• **ECA Tele Check Clerk ID** = **`1`**<br>• **ECA Tele Check Phone Number** = **`8202518016`**<br>• **Merchant Trace ID** = **`KJYPZ9KKUAOM6RT0K0C3PXQJG`**<br><br>**The question.** The test case request carries this segment with values, but the test data file does not send it. ⚠️<br>• **Actual** = `(absent)` ⚠️<br>• **Expected** = Regenerate the test data file from the test case.<br><br>**Corrected version.** Regenerate the test data file from the test case.<br><br>**Check by hand:** step 1, [TD-TC-052782.json](<../../../../30_11_11_full_run/data_element_validation/test_data/TD-TC-052782.json>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**15 TCs** (Data element)<br>TC-052708 → TD-TC-052708.json<br>TC-052733 → TD-TC-052733.json<br>TC-052734 → TD-TC-052734.json<br>TC-052735 → TD-TC-052735.json<br>TC-052738 → TD-TC-052738.json<br>TC-052739 → TD-TC-052739.json<br>TC-052740 → TD-TC-052740.json<br>TC-052789 → TD-TC-052789.json<br>TC-052790 → TD-TC-052790.json<br>TC-052814 → TD-TC-052814.json<br>TC-052815 → TD-TC-052815.json<br>TC-052816 → TD-TC-052816.json<br>TC-052817 → TD-TC-052817.json<br>TC-052818 → TD-TC-052818.json<br>TC-052819 → TD-TC-052819.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card read from the chip or stripe, but the card data is only an MMYY expiry)<br>`D-13`

</td>
<td align="left" valign="top">

**Card read from the chip or stripe, but the card data is only an MMYY expiry.**<br><br>**What the checker reports:** '0327' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-052707.<br><br>**Fix:** A value that meets: AN, variable length 51.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=79>)<br>
**ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=80>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Data element defect 18](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p18>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052708** (BRDE_TS30_TC8)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Message structure: Required field Account Number omitted"*<br>**Goal:** Required field Account Number omitted<br>**File:** `TD-TC-052708.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `056`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Card Discretionary Block Data** = **`0327`** ⚠️<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`527081`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`911`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0327' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. ⚠️<br>• **Actual** = `0327` ⚠️<br>• **Expected** = `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.<br><br>**Corrected version.** A value that meets: AN, variable length 51.<br><br>**Check by hand:** step 1, [TD-TC-052708.json line 15](<../../../../30_11_11_full_run/data_element_validation/test_data/TD-TC-052708.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**1 TC** (Data element)<br>TC-009845 → TD-TC-009845.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Totals Date (Totals) is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value))<br>`D-15`

</td>
<td align="left" valign="top">

**Totals Date (Totals) is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value).**<br><br>**What the checker reports:** '000000' is neither a valid MMDDYY date nor a Totals Date code (111111-555555, 999999).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** A value that meets: .<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.412** (printed 13-79), Element 105 Totals Date (Chapter 13): "Fixed length of six digits" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=412>)<br>
**ATL105 2026-3, PDF p.412** (printed 13-79): definition of Element 105 Totals Date (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=412>)<br>
**Compendium p.76**: Element 105 Totals Date, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=76>)<br><br>
**Detailed report:** [Data element defect 20](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p20>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009845** (BRDE_TS6_TC14)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Totals Date exactly at its documented maximum length (6 bytes) is accepted"*<br>**Goal:** Totals Date exactly at its documented maximum length (6 bytes) is accepted<br>**File:** `TD-TC-009845.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br><br>**Step 2: Totals Data Segment (Segment 105), Length `084`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`000000`** ⚠️<br>• **Hardware Version** = **`4C7QT1BE`**<br>• **Software Version** = **`6XSCQHWT`**<br>• **Firmware Version** = **`W6T6RW0B`**<br>• **Sequence Number** = **`098451`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br><br>**The question.** '000000' is neither a valid MMDDYY date nor a Totals Date code (111111-555555, 999999). ⚠️<br>• **Actual** = `000000` ⚠️<br>• **Expected** = A value that meets: .<br><br>**Corrected version.** A value that meets: .<br><br>**Check by hand:** step 1, [TD-TC-009845.json line 13](<../../../../30_11_11_full_run/data_element_validation/test_data/TD-TC-009845.json#L13>) → Totals Data Segment (Segment 105) → `TotalsDate` - this is Element 105 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**1 TC** (Data element)<br>TC-052483 → TD-TC-052483.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Test data does not meet the test case's own rule check LEG-NONFUEL-AMOUNT-MAX-LENGTH (Positive boundary test: the value is not at the documented limit or is not a valid value))<br>`D-15`

</td>
<td align="left" valign="top">

**Test data does not meet the test case's own rule check LEG-NONFUEL-AMOUNT-MAX-LENGTH (Positive boundary test: the value is not at the documented limit or is not a valid value).**<br><br>**What the checker reports:** The test case asserts 'Nonfuel Amount maximum length 7 for this network (p.393: A maximum length of 7 bytes is allowed for all other card types.)' (value_length_max, expect hold), but in the test data: Nonfuel Amount '00000001' has 8 characters, maximum 7.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Correct the test data (or the rule check) so that the assertion holds.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Data element defect 21](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p21>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052483** (BRDE_TS1_TC57)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Nonfuel Amount exactly at its documented range minimum (1-99999999) is accepted"*<br>**Goal:** Nonfuel Amount exactly at its documented range minimum (1-99999999) is accepted<br>**File:** `TD-TC-052483.json`, status `blocked_verification`<br><br>**Step 1: Message type.** `ECA/TeleCheck Service Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 110, 111, 113). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `092`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5560860706231618`**<br>• **Card Discretionary Block Data** = **`31022015388868554510`**<br>• **Nonfuel Amount** = **`00000001`** ⚠️<br>• **Sequence Number** = **`524831`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Check Data Segment (Segment 110), Length `112`.**<br>• **MICR Data** = **`RCNHRTN5UWMM…`** (50 characters)<br>• **Check Type** = **`P`**<br>• **Customer Phone Number** = **`2755380162`**<br>• **Customer Last Name** = **`KLUVBQ4FHTRVC0F7TD6ARMLW`**<br>• **Check Issue Date** = **`06152025`**<br>• **Alternate MICRIND** = **`Y`**<br><br>**Step 4: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`911`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 5: ECA/ TeleCheck Data Segment Format ® (Segment 113), Length `051`.**<br>• **ECA Tele Check Clerk ID** = **`1`**<br>• **ECA Tele Check Phone Number** = **`8202518016`**<br>• **Merchant Trace ID** = **`KJYPZ9KKUAOM6RT0K0C3PXQJG`**<br><br>**The question.** The test case asserts 'Nonfuel Amount maximum length 7 for this network (p.393: A maximum length of 7 bytes is allowed for all other card types.)' (value_length_max, expect hold), but in the test data: Nonfuel Amount '00000001' has 8 characters, maximum 7. ⚠️<br>• **Actual** = `rule_checks LEG-NONFUEL-AMOUNT-MAX-LENGTH (step 1)` = `null` ⚠️<br>• **Expected** = Correct the test data (or the rule check) so that the assertion holds.<br><br>**Corrected version.** Correct the test data (or the rule check) so that the assertion holds.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 571](<../../../../30_11_11_full_run/data_element_validation/test_cases/test_cases.jsonl#L571>)) → `rule_checks LEG-NONFUEL-AMOUNT-MAX-LENGTH (step 1)`

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**1 TC** (Data element)<br>TC-052528 → TD-TC-052528.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Service Level 'A' is not a valid value (Positive boundary test: the value is not at the documented limit or is not a valid value))<br>`D-15`

</td>
<td align="left" valign="top">

**Service Level 'A' is not a valid value (Positive boundary test: the value is not at the documented limit or is not a valid value).**<br><br>**What the checker reports:** Element 87 accepts F, S, N, X, H, O (0-9 reserved for private use; other values reserved for future use). 'A' is not one of them, so an approval cannot be expected.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** A valid Service Level, e.g. F (Full serve).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.403** (printed 13-70), Element 87 Service Level (Chapter 13): "F Full serve S Self-serve N Mini-serve X Maxi-serve H High-Speed Dispense O Other/Fuel not present." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=403>)<br>
**ATL105 2026-3, PDF p.403** (printed 13-70): definition of Element 87 Service Level (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=403>)<br>
**Compendium p.74**: Element 87 Service Level, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=74>)<br><br>
**Detailed report:** [Data element defect 22](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p22>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052528** (BRDE_TS3_TC5)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Product Code Data Segment: Service Level exactly at its documented maximum length (1 bytes) is accepted"*<br>**Goal:** Service Level exactly at its documented maximum length (1 bytes) is accepted<br>**File:** `TD-TC-052528.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560867969370702`**<br>• **Card Discretionary Block Data** = **`32032019640449896412`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`525281`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`A`** ⚠️<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** Element 87 accepts F, S, N, X, H, O (0-9 reserved for private use; other values reserved for future use). 'A' is not one of them, so an approval cannot be expected. ⚠️<br>• **Actual** = `A` ⚠️<br>• **Expected** = A valid Service Level, e.g. F (Full serve).<br><br>**Corrected version.** A valid Service Level, e.g. F (Full serve).<br><br>**Check by hand:** step 1, [TD-TC-052528.json line 50](<../../../../30_11_11_full_run/data_element_validation/test_data/TD-TC-052528.json#L50>) → Product Code Data Segment (Segment 102) → `ServiceLevel` - this is Element 87 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**1 TC** (Data element)<br>TC-052670 → TD-TC-052670.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(EMV Additional Information Indicator (Element 191) is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value))<br>`D-15`

</td>
<td align="left" valign="top">

**EMV Additional Information Indicator (Element 191) is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value).**<br><br>**What the checker reports:** '000' is not a listed code (001 = EMV table data).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** 001<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.472** (printed 13-139), Element 191 EMV Additional Information Indicator (Chapter 13): "001 EMV table data" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=472>)<br>
**ATL105 2026-3, PDF p.472** (printed 13-139): definition of Element 191 EMV Additional Information Indicator (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=472>)<br>
**Compendium p.168**: Element 191 EMV Additional Information Indicator, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=168>)<br><br>
**Detailed report:** [Data element defect 23](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p23>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052670** (BRDE_TS17_TC3)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: EMV Additional Information Indicator exactly at its documented maximum length (3 bytes) is accepted"*<br>**Goal:** EMV Additional Information Indicator exactly at its documented maximum length (3 bytes) is accepted<br>**File:** `TD-TC-052670.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `082`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`344852522183051`**<br>• **Card Discretionary Block Data** = **`280320102398834`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`526701`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `1180`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`145`**<br>• **EMV Additional Information Indicator** = **`000`** ⚠️<br>• **EMV Additional Information Length** = **`984`**<br>• **EMV Additional Information** = **`UUZPL4ZEX557…`** (984 characters)<br><br>**The question.** '000' is not a listed code (001 = EMV table data). ⚠️<br>• **Actual** = `000` ⚠️<br>• **Expected** = 001<br><br>**Corrected version.** 001<br><br>**Check by hand:** step 1, [TD-TC-052670.json line 55](<../../../../30_11_11_full_run/data_element_validation/test_data/TD-TC-052670.json#L55>) → EMV Request Data Segment (Segment 130) → `EMVAdditionalInformationIndicator` - this is Element 191 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**46 TCs** (Data element)<br>TC-052452 → TD-TC-052452.json<br>TC-052459 → TD-TC-052459.json<br>TC-052462 → TD-TC-052462.json<br>TC-052465 → TD-TC-052465.json<br>TC-052468 → TD-TC-052468.json<br>TC-052471 → TD-TC-052471.json<br>TC-052472 → TD-TC-052472.json<br>TC-052474 → TD-TC-052474.json<br>TC-052477 → TD-TC-052477.json<br>TC-052478 → TD-TC-052478.json<br>TC-052480 → TD-TC-052480.json<br>TC-052483 → TD-TC-052483.json<br>TC-052485 → TD-TC-052485.json<br>TC-052489 → TD-TC-052489.json<br>TC-052490 → TD-TC-052490.json<br>TC-052492 → TD-TC-052492.json<br>TC-052495 → TD-TC-052495.json<br>TC-052496 → TD-TC-052496.json<br>TC-052498 → TD-TC-052498.json<br>TC-052503 → TD-TC-052503.json<br>TC-052504 → TD-TC-052504.json<br>TC-052506 → TD-TC-052506.json<br>TC-052510 → TD-TC-052510.json<br>TC-052513 → TD-TC-052513.json<br>TC-052572 → TD-TC-052572.json<br>TC-052576 → TD-TC-052576.json<br>TC-052579 → TD-TC-052579.json<br>TC-052583 → TD-TC-052583.json<br>TC-052586 → TD-TC-052586.json<br>TC-052591 → TD-TC-052591.json<br>TC-052594 → TD-TC-052594.json<br>TC-052597 → TD-TC-052597.json<br>TC-052600 → TD-TC-052600.json<br>TC-052615 → TD-TC-052615.json<br>TC-052616 → TD-TC-052616.json<br>TC-052627 → TD-TC-052627.json<br>TC-052631 → TD-TC-052631.json<br>TC-052634 → TD-TC-052634.json<br>TC-052637 → TD-TC-052637.json<br>TC-052640 → TD-TC-052640.json<br>TC-052643 → TD-TC-052643.json<br>TC-052646 → TD-TC-052646.json<br>TC-052759 → TD-TC-052759.json<br>TC-052760 → TD-TC-052760.json<br>TC-052778 → TD-TC-052778.json<br>TC-052779 → TD-TC-052779.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The file is not a Financial Transaction Request (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**The file is not a Financial Transaction Request (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** The test data root must be 'Financial Transaction Request' or 'EMV Financial Transaction Request'.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-052447.<br><br>**Fix:** Regenerate the test data file.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.164** (printed 11-4), Section 11.1 Financial Transactions (Data Section No. 1): "All Financial Transaction Requests contain Element Nos. 55 and 63." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=164>)<br><br>
**Detailed report:** [Data element defect 24](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p24>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052452** (BRDE_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted"*<br>**Goal:** Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted<br>**File:** `TD-TC-052452.json`, status `pending_sme`<br><br>**Step 1: Message type.** `ECA/TeleCheck Service Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 110, 111, 113). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5568024699867928`**<br>• **Card Discretionary Block Data** = **`32072018243908503310`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`524521`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Check Data Segment (Segment 110), Length `112`.**<br>• **MICR Data** = **`RCNHRTN5UWMM…`** (50 characters)<br>• **Check Type** = **`P`**<br>• **Customer Phone Number** = **`2755380162`**<br>• **Customer Last Name** = **`KLUVBQ4FHTRVC0F7TD6ARMLW`**<br>• **Check Issue Date** = **`06152025`**<br>• **Alternate MICRIND** = **`Y`**<br><br>**Step 4: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`911`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 5: ECA/ TeleCheck Data Segment Format ® (Segment 113), Length `051`.**<br>• **ECA Tele Check Clerk ID** = **`1`**<br>• **ECA Tele Check Phone Number** = **`8202518016`**<br>• **Merchant Trace ID** = **`KJYPZ9KKUAOM6RT0K0C3PXQJG`**<br><br>**The question.** The test data root must be 'Financial Transaction Request' or 'EMV Financial Transaction Request'. ⚠️<br>• **Actual** = `ECA/TeleCheck Service Transaction Request` ⚠️<br>• **Expected** = Regenerate the test data file.<br><br>**Corrected version.** Regenerate the test data file.<br><br>**Check by hand:** TD-TC-052452.json

</td>
</tr>
<tr>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

**18 TCs** (Data element)<br>TC-052528 → TD-TC-052528.json<br>TC-052533 → TD-TC-052533.json<br>TC-052539 → TD-TC-052539.json<br>TC-052540 → TD-TC-052540.json<br>TC-052542 → TD-TC-052542.json<br>TC-052547 → TD-TC-052547.json<br>TC-052552 → TD-TC-052552.json<br>TC-052557 → TD-TC-052557.json<br>TC-052562 → TD-TC-052562.json<br>TC-052566 → TD-TC-052566.json<br>TC-052567 → TD-TC-052567.json<br>TC-052713 → TD-TC-052713.json<br>TC-052714 → TD-TC-052714.json<br>TC-052715 → TD-TC-052715.json<br>TC-052716 → TD-TC-052716.json<br>TC-052800 → TD-TC-052800.json<br>TC-052801 → TD-TC-052801.json<br>TC-052802 → TD-TC-052802.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Data element defect 25](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p25>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052528** (BRDE_TS3_TC5)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Product Code Data Segment: Service Level exactly at its documented maximum length (1 bytes) is accepted"*<br>**Goal:** Service Level exactly at its documented maximum length (1 bytes) is accepted<br>**File:** `TD-TC-052528.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5560867969370702`**<br>• **Card Discretionary Block Data** = **`32032019640449896412`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`525281`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`A`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-052528.json line 10](<../../../../30_11_11_full_run/data_element_validation/test_data/TD-TC-052528.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

30

</td>
<td align="left" valign="top">

**16 TCs** (Data element)<br>TC-052652 → TD-TC-052652.json<br>TC-052656 → TD-TC-052656.json<br>TC-052661 → TD-TC-052661.json<br>TC-052665 → TD-TC-052665.json<br>TC-052666 → TD-TC-052666.json<br>TC-052670 → TD-TC-052670.json<br>TC-052675 → TD-TC-052675.json<br>TC-052681 → TD-TC-052681.json<br>TC-052682 → TD-TC-052682.json<br>TC-052684 → TD-TC-052684.json<br>TC-052711 → TD-TC-052711.json<br>TC-052712 → TD-TC-052712.json<br>TC-052717 → TD-TC-052717.json<br>TC-052798 → TD-TC-052798.json<br>TC-052799 → TD-TC-052799.json<br>TC-052803 → TD-TC-052803.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Account Number is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Account Number is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '340461176157942' has BIN 340461, which is not in the MasterCard range.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357>)<br>
**ATL105 2026-3, PDF p.356** (printed 13-23): definition of Element 2 Account Number (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=356>)<br>
**Compendium p.56**: Element 2 Account Number, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=56>)<br><br>
**Detailed report:** [Data element defect 26](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p26>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052652** (BRDE_TS17_TC2)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: CA Public Key File Checksum exactly at its documented maximum length (25 bytes) is accepted"*<br>**Goal:** CA Public Key File Checksum exactly at its documented maximum length (25 bytes) is accepted<br>**File:** `TD-TC-052652.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `082`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`340461176157942`** ⚠️<br>• **Card Discretionary Block Data** = **`320420153303515`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`526521`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0202`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`0000000000000000000000000`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`145`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '340461176157942' has BIN 340461, which is not in the MasterCard range. ⚠️<br>• **Actual** = `340461176157942` ⚠️<br>• **Expected** = A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).<br><br>**Corrected version.** A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).<br><br>**Check by hand:** step 1, [TD-TC-052652.json line 14](<../../../../30_11_11_full_run/data_element_validation/test_data/TD-TC-052652.json#L14>) → Standard Message Data Segment (Segment 100) → `AccountNumber` - this is Element 2 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

31

</td>
<td align="left" valign="top">

**2 TCs** (Data element)<br>TC-052713 → TD-TC-052713.json<br>TC-052714 → TD-TC-052714.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Table 005 value is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Table 005 value is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** 021<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.548** (printed Appendix I-6), Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005): "Point-of-Service Entry Mode Information" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548>)<br>
**ATL105 2026-3, PDF p.631** (printed Appendix J-1), Appendix J. Valid Point-of-Service Entry Mode Codes: "02 Magnetic stripe read with partial track data" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=631>)<br>
**ATL105 2026-3, PDF p.632** (printed Appendix J-2), Appendix J. Valid Point-of-Service Entry Mode Codes: "1 PIN entry capability (including both EMV Contact and Contactless)" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=632>)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243>)<br>
**ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548>)<br>
**Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=228>)<br><br>
**Detailed report:** [Data element defect 27](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p27>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052713** (BRDE_TS30_TC3)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Message structure: 101 Fleet Data Segment present"*<br>**Goal:** 101 Fleet Data Segment present<br>**File:** `TD-TC-052713.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `080`<br>• **Account Number** = **`5560994357210983`**<br>• **Card Discretionary Block Data** = **`32111014118702235212`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`527131`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-052713.json line 58](<../../../../30_11_11_full_run/data_element_validation/test_data/TD-TC-052713.json#L58>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

32

</td>
<td align="left" valign="top">

**8 TCs** (Data element)<br>TC-052472 → TD-TC-052472.json<br>TC-052477 → TD-TC-052477.json<br>TC-052478 → TD-TC-052478.json<br>TC-052510 → TD-TC-052510.json<br>TC-052712 → TD-TC-052712.json<br>TC-052760 → TD-TC-052760.json<br>TC-052779 → TD-TC-052779.json<br>TC-052799 → TD-TC-052799.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Optional Segment 100 fields filled with invalid values or with values whose conditions do not apply)<br>`D-02`

</td>
<td align="left" valign="top">

**Optional Segment 100 fields filled with invalid values or with values whose conditions do not apply.**<br><br>**What the checker reports:** Pump/Lane Number '99' at a general (non-petroleum) merchant.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-052471.<br><br>**Fix:** Send conditional fields only when their condition holds.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.222** (printed 12-8), Section 12.1 Standard Message Data Segment: "Identifies the local date and local time of the preauthorized transaction." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=222>)<br>
**ATL105 2026-3, PDF p.220** (printed 12-6): definition of Segment 100 12.1 Standard Message Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=220>)<br>
**ELEM-A-RULE-026** (compendium p.79): "Approval Number present in a Purchase Request → treated as preauthorized; BUYPASS does not seek authorization. p13-28" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=79>)<br>
**SEG-RULE-016** (compendium p.38): "Seg 100 Local Date and Local Time (F16, Elem 49) -> 10 bytes, local date/time of the preauthorized transaction. (p12-8)" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=38>)<br>
**SEG-RULE-013** (compendium p.38): "Seg 100 PIN transaction using DUKPT -> Encrypted PIN Block Data (F8, Elem 33, max 36) = 16-20 byte KSN + 16-byte PIN block. (p12-7)" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=38>)<br>
**ELEM-A-RULE-054** (compendium p.80): "Encrypted PIN Block Data (33) AN ≤36 = KSN (16–20) + PIN block (16); DUKPT; required for debit/EBT; not for completion; FS inserted if absent. p13-42" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=80>)<br><br>
**Detailed report:** [Data element defect 28](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p28>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052472** (BRDE_TS1_TC58)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Pump/Lane Number exactly at its documented range maximum (1-99) is accepted"*<br>**Goal:** Pump/Lane Number exactly at its documented range maximum (1-99) is accepted<br>**File:** `TD-TC-052472.json`, status `pending_sme`<br><br>**Step 1: Message type.** `ECA/TeleCheck Service Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 110, 111, 113). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `090`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5533364568909795`**<br>• **Card Discretionary Block Data** = **`28122011133186311010`**<br>• **Pump Lane Number** = **`99`** ⚠️<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`524721`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Check Data Segment (Segment 110), Length `112`.**<br>• **MICR Data** = **`RCNHRTN5UWMM…`** (50 characters)<br>• **Check Type** = **`P`**<br>• **Customer Phone Number** = **`2755380162`**<br>• **Customer Last Name** = **`KLUVBQ4FHTRVC0F7TD6ARMLW`**<br>• **Check Issue Date** = **`06152025`**<br>• **Alternate MICRIND** = **`Y`**<br><br>**Step 4: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`911`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 5: ECA/ TeleCheck Data Segment Format ® (Segment 113), Length `051`.**<br>• **ECA Tele Check Clerk ID** = **`1`**<br>• **ECA Tele Check Phone Number** = **`8202518016`**<br>• **Merchant Trace ID** = **`KJYPZ9KKUAOM6RT0K0C3PXQJG`**<br><br>**The question.** Pump/Lane Number '99' at a general (non-petroleum) merchant. ⚠️<br>• **Actual** = `Pump/Lane Number '99' at a general (non-petroleum) merchant` ⚠️<br>• **Expected** = Send conditional fields only when their condition holds.<br><br>**Corrected version.** Send conditional fields only when their condition holds.<br><br>**Check by hand:** step 1, [TD-TC-052472.json line 17](<../../../../30_11_11_full_run/data_element_validation/test_data/TD-TC-052472.json#L17>) → Standard Message Data Segment (Segment 100) → `PumpLaneNumber`

</td>
</tr>
<tr>
<td align="left" valign="top">

33

</td>
<td align="left" valign="top">

**1 TC** (Terminal / host)<br>TC-053007 → TD-TC-053007.step1.totals.json, TD-TC-053007.step2.totals.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The totals do not match the transactions of the flow (Negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**The totals do not match the transactions of the flow (Negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** Section 9.2 counts each approved transaction into its card bucket: . The TE bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Leave out the TE bucket and send Grand Total 00000000<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.232** (printed 12-18): definition of Segment 105 12.6 Totals Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=232>)<br><br>
**Detailed report:** [Terminal / host defect 1](<../../../../30_11_11_full_run_output/_shared_parts/Terminal_Host_Operations/Terminal_Host_Operations_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-053007** (BROP_TS2_TC11)<br>**Name:** *"BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Totals Request: Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response declined"*<br>**Goal:** Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response declined<br>**File:** `TD-TC-053007.step1.totals.json`, `TD-TC-053007.step2.totals.json`, status `blocked_verification`<br><br>**Step 1 file: `TD-TC-053007.step1.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`084`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`333333`**<br>• **Hardware Version** = **`TIEP3LXN`**<br>• **Software Version** = **`Z4QW77BV`**<br>• **Firmware Version** = **`D2281OOT`**<br>• **Sequence Number** = **`530071`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br><br>**Step 2 file: `TD-TC-053007.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`ZH2URZ06`**<br>• **Software Version** = **`OOLCXEFG`**<br>• **Firmware Version** = **`QAOBMVQN`**<br>• **Sequence Number** = **`530072`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`TE  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`**<br><br>**The question.** Section 9.2 counts each approved transaction into its card bucket: . The TE bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. ⚠️<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ⚠️<br>• **Expected** = Leave out the TE bucket and send Grand Total 00000000<br><br>**Corrected version.** Leave out the TE bucket and send Grand Total 00000000<br><br>**Check by hand:** step 2, [TD-TC-053007.step2.totals.json line 5](<../../../../30_11_11_full_run/terminal_and_host_operations/test_data/TD-TC-053007.step2.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

34

</td>
<td align="left" valign="top">

**1 TC** (Terminal / host)<br>TC-053039 → TD-TC-053039.step1.purchase.json, TD-TC-053039.step2.table-load.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Account Number is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Account Number is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '342675486994086' has BIN 342675, which is not in the MasterCard range.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357>)<br>
**ATL105 2026-3, PDF p.356** (printed 13-23): definition of Element 2 Account Number (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=356>)<br>
**Compendium p.56**: Element 2 Account Number, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=56>)<br><br>
**Detailed report:** [Terminal / host defect 2](<../../../../30_11_11_full_run_output/_shared_parts/Terminal_Host_Operations/Terminal_Host_Operations_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-053039** (BROP_TS9_TC7)<br>**Name:** *"BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Downloads (Downline Load Request): Transaction response requests a download → device sends a Partial Table Load"*<br>**Goal:** Transaction response requests a download → device sends a Partial Table Load<br>**File:** `TD-TC-053039.step1.purchase.json`, `TD-TC-053039.step2.table-load.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-053039.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`082`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`342675486994086`** ⚠️<br>• **Card Discretionary Block Data** = **`320920179110024`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`530391`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0202`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`145`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-053039.step2.table-load.json`**<br>`Table Load Request`, version **``**, **Number of Segments** = **`None`** (Segments none). ⚠️ (declared `None`, 0 block(s) present)<br><br>**The question.** '342675486994086' has BIN 342675, which is not in the MasterCard range. ⚠️<br>• **Actual** = `342675486994086` ⚠️<br>• **Expected** = A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).<br><br>**Corrected version.** A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).<br><br>**Check by hand:** step 1, [TD-TC-053039.step1.purchase.json line 14](<../../../../30_11_11_full_run/terminal_and_host_operations/test_data/TD-TC-053039.step1.purchase.json#L14>) → Standard Message Data Segment (Segment 100) → `AccountNumber` - this is Element 2 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

35

</td>
<td align="left" valign="top">

**298 TCs** (Main)<br>TC-008875 → TD-TC-008875.step1.purchase.json, TD-TC-008875.step2.timeout-reversal.json<br>TC-008876 → TD-TC-008876.step1.purchase.json, TD-TC-008876.step2.void.json<br>TC-008878 → TD-TC-008878.step1.purchase.json, TD-TC-008878.step2.timeout-reversal.json, TD-TC-008878.step3.timeout-reversal.json<br>TC-008880 → TD-TC-008880.step1.purchase.json, TD-TC-008880.step2.timeout-reversal.json<br>TC-008881 → TD-TC-008881.step1.purchase.json, TD-TC-008881.step2.timeout-reversal.json<br>TC-008882 → TD-TC-008882.step1.purchase.json, TD-TC-008882.step2.timeout-reversal.json<br>TC-008883 → TD-TC-008883.step1.purchase.json, TD-TC-008883.step2.timeout-reversal.json, TD-TC-008883.step3.timeout-reversal.json, TD-TC-008883.step4.timeout-reversal.json<br>TC-008884 → TD-TC-008884.step1.purchase.json, TD-TC-008884.step2.reversal.json, TD-TC-008884.step3.totals.json<br>TC-008918 → TD-TC-008918.step1.purchase.json, TD-TC-008918.step2.reversal.json<br>TC-008919 → TD-TC-008919.step1.purchase.json, TD-TC-008919.step2.timeout-reversal.json<br>TC-008920 → TD-TC-008920.step1.purchase.json, TD-TC-008920.step2.void.json<br>TC-008922 → TD-TC-008922.step1.purchase.json, TD-TC-008922.step2.timeout-reversal.json, TD-TC-008922.step3.timeout-reversal.json<br>TC-008924 → TD-TC-008924.step1.purchase.json, TD-TC-008924.step2.timeout-reversal.json<br>TC-008925 → TD-TC-008925.step1.purchase.json, TD-TC-008925.step2.timeout-reversal.json<br>TC-008926 → TD-TC-008926.step1.purchase.json, TD-TC-008926.step2.timeout-reversal.json<br>TC-008927 → TD-TC-008927.step1.purchase.json, TD-TC-008927.step2.timeout-reversal.json, TD-TC-008927.step3.timeout-reversal.json, TD-TC-008927.step4.timeout-reversal.json<br>TC-008928 → TD-TC-008928.step1.purchase.json, TD-TC-008928.step2.reversal.json, TD-TC-008928.step3.totals.json<br>TC-008938 → TD-TC-008938.step1.purchase.json, TD-TC-008938.step2.reversal.json<br>TC-008939 → TD-TC-008939.step1.purchase.json, TD-TC-008939.step2.reversal.json<br>TC-008961 → TD-TC-008961.step1.purchase.json, TD-TC-008961.step2.reversal.json<br>TC-008962 → TD-TC-008962.step1.purchase.json, TD-TC-008962.step2.timeout-reversal.json<br>TC-008963 → TD-TC-008963.step1.purchase.json, TD-TC-008963.step2.void.json<br>TC-008965 → TD-TC-008965.step1.purchase.json, TD-TC-008965.step2.timeout-reversal.json, TD-TC-008965.step3.timeout-reversal.json<br>TC-008967 → TD-TC-008967.step1.purchase.json, TD-TC-008967.step2.timeout-reversal.json<br>TC-008968 → TD-TC-008968.step1.purchase.json, TD-TC-008968.step2.timeout-reversal.json<br>TC-008969 → TD-TC-008969.step1.purchase.json, TD-TC-008969.step2.timeout-reversal.json<br>TC-008970 → TD-TC-008970.step1.purchase.json, TD-TC-008970.step2.timeout-reversal.json, TD-TC-008970.step3.timeout-reversal.json, TD-TC-008970.step4.timeout-reversal.json<br>TC-008971 → TD-TC-008971.step1.purchase.json, TD-TC-008971.step2.reversal.json, TD-TC-008971.step3.totals.json<br>TC-008979 → TD-TC-008979.json<br>TC-009001 → TD-TC-009001.step1.purchase.json, TD-TC-009001.step2.reversal.json<br>TC-009002 → TD-TC-009002.step1.purchase.json, TD-TC-009002.step2.timeout-reversal.json<br>TC-009003 → TD-TC-009003.step1.purchase.json, TD-TC-009003.step2.void.json<br>TC-009005 → TD-TC-009005.step1.purchase.json, TD-TC-009005.step2.timeout-reversal.json, TD-TC-009005.step3.timeout-reversal.json<br>TC-009007 → TD-TC-009007.step1.purchase.json, TD-TC-009007.step2.timeout-reversal.json<br>TC-009008 → TD-TC-009008.step1.purchase.json, TD-TC-009008.step2.timeout-reversal.json<br>TC-009009 → TD-TC-009009.step1.purchase.json, TD-TC-009009.step2.timeout-reversal.json<br>TC-009010 → TD-TC-009010.step1.purchase.json, TD-TC-009010.step2.timeout-reversal.json, TD-TC-009010.step3.timeout-reversal.json, TD-TC-009010.step4.timeout-reversal.json<br>TC-009011 → TD-TC-009011.step1.purchase.json, TD-TC-009011.step2.reversal.json, TD-TC-009011.step3.totals.json<br>TC-009040 → TD-TC-009040.step1.purchase.json, TD-TC-009040.step2.reversal.json<br>TC-009041 → TD-TC-009041.step1.purchase.json, TD-TC-009041.step2.timeout-reversal.json<br>TC-009042 → TD-TC-009042.step1.purchase.json, TD-TC-009042.step2.void.json<br>TC-009044 → TD-TC-009044.step1.purchase.json, TD-TC-009044.step2.timeout-reversal.json, TD-TC-009044.step3.timeout-reversal.json<br>TC-009046 → TD-TC-009046.step1.purchase.json, TD-TC-009046.step2.timeout-reversal.json<br>TC-009047 → TD-TC-009047.step1.purchase.json, TD-TC-009047.step2.timeout-reversal.json<br>TC-009048 → TD-TC-009048.step1.purchase.json, TD-TC-009048.step2.timeout-reversal.json<br>TC-009049 → TD-TC-009049.step1.purchase.json, TD-TC-009049.step2.timeout-reversal.json, TD-TC-009049.step3.timeout-reversal.json, TD-TC-009049.step4.timeout-reversal.json<br>TC-009050 → TD-TC-009050.step1.purchase.json, TD-TC-009050.step2.reversal.json, TD-TC-009050.step3.totals.json<br>TC-009079 → TD-TC-009079.step1.purchase.json, TD-TC-009079.step2.reversal.json<br>TC-009080 → TD-TC-009080.step1.purchase.json, TD-TC-009080.step2.timeout-reversal.json<br>TC-009081 → TD-TC-009081.step1.purchase.json, TD-TC-009081.step2.void.json<br>TC-009083 → TD-TC-009083.step1.purchase.json, TD-TC-009083.step2.timeout-reversal.json, TD-TC-009083.step3.timeout-reversal.json<br>TC-009085 → TD-TC-009085.step1.purchase.json, TD-TC-009085.step2.timeout-reversal.json<br>TC-009086 → TD-TC-009086.step1.purchase.json, TD-TC-009086.step2.timeout-reversal.json<br>TC-009087 → TD-TC-009087.step1.purchase.json, TD-TC-009087.step2.timeout-reversal.json<br>TC-009088 → TD-TC-009088.step1.purchase.json, TD-TC-009088.step2.timeout-reversal.json, TD-TC-009088.step3.timeout-reversal.json, TD-TC-009088.step4.timeout-reversal.json<br>TC-009089 → TD-TC-009089.step1.purchase.json, TD-TC-009089.step2.reversal.json, TD-TC-009089.step3.totals.json<br>TC-009098 → TD-TC-009098.step1.purchase.json, TD-TC-009098.step2.reversal.json<br>TC-009119 → TD-TC-009119.step1.purchase.json, TD-TC-009119.step2.reversal.json<br>TC-009120 → TD-TC-009120.step1.purchase.json, TD-TC-009120.step2.timeout-reversal.json<br>TC-009121 → TD-TC-009121.step1.purchase.json, TD-TC-009121.step2.void.json<br>TC-009123 → TD-TC-009123.step1.purchase.json, TD-TC-009123.step2.timeout-reversal.json, TD-TC-009123.step3.timeout-reversal.json<br>TC-009125 → TD-TC-009125.step1.purchase.json, TD-TC-009125.step2.timeout-reversal.json<br>TC-009126 → TD-TC-009126.step1.purchase.json, TD-TC-009126.step2.timeout-reversal.json<br>TC-009127 → TD-TC-009127.step1.purchase.json, TD-TC-009127.step2.timeout-reversal.json<br>TC-009128 → TD-TC-009128.step1.purchase.json, TD-TC-009128.step2.timeout-reversal.json, TD-TC-009128.step3.timeout-reversal.json, TD-TC-009128.step4.timeout-reversal.json<br>TC-009129 → TD-TC-009129.step1.purchase.json, TD-TC-009129.step2.reversal.json, TD-TC-009129.step3.totals.json<br>TC-009159 → TD-TC-009159.step1.purchase.json, TD-TC-009159.step2.reversal.json<br>TC-009160 → TD-TC-009160.step1.purchase.json, TD-TC-009160.step2.timeout-reversal.json<br>TC-009161 → TD-TC-009161.step1.purchase.json, TD-TC-009161.step2.void.json<br>TC-009163 → TD-TC-009163.step1.purchase.json, TD-TC-009163.step2.timeout-reversal.json, TD-TC-009163.step3.timeout-reversal.json<br>TC-009165 → TD-TC-009165.step1.purchase.json, TD-TC-009165.step2.timeout-reversal.json<br>TC-009166 → TD-TC-009166.step1.purchase.json, TD-TC-009166.step2.timeout-reversal.json<br>TC-009167 → TD-TC-009167.step1.purchase.json, TD-TC-009167.step2.timeout-reversal.json<br>TC-009168 → TD-TC-009168.step1.purchase.json, TD-TC-009168.step2.timeout-reversal.json, TD-TC-009168.step3.timeout-reversal.json, TD-TC-009168.step4.timeout-reversal.json<br>TC-009169 → TD-TC-009169.step1.purchase.json, TD-TC-009169.step2.reversal.json, TD-TC-009169.step3.totals.json<br>TC-009177 → TD-TC-009177.step1.moto-purchase.json, TD-TC-009177.step2.moto-reversal.json<br>TC-009178 → TD-TC-009178.step1.moto-purchase.json, TD-TC-009178.step2.moto-reversal.json<br>TC-009185 → TD-TC-009185.step1.moto-purchase.json, TD-TC-009185.step2.moto-reversal.json<br>TC-009186 → TD-TC-009186.step1.moto-purchase.json, TD-TC-009186.step2.timeout-reversal.json<br>TC-009187 → TD-TC-009187.step1.moto-purchase.json, TD-TC-009187.step2.moto-reversal.json, TD-TC-009187.step3.moto-reversal.json<br>TC-009188 → TD-TC-009188.step1.moto-purchase.json, TD-TC-009188.step2.timeout-reversal.json, TD-TC-009188.step3.timeout-reversal.json<br>TC-009189 → TD-TC-009189.step1.moto-purchase.json, TD-TC-009189.step2.timeout-reversal.json<br>TC-009190 → TD-TC-009190.step1.moto-purchase.json, TD-TC-009190.step2.moto-reversal.json, TD-TC-009190.step3.totals.json<br>TC-009199 → TD-TC-009199.step1.moto-purchase.json, TD-TC-009199.step2.moto-reversal.json<br>TC-009200 → TD-TC-009200.step1.moto-purchase.json, TD-TC-009200.step2.timeout-reversal.json<br>TC-009201 → TD-TC-009201.step1.moto-purchase.json, TD-TC-009201.step2.moto-reversal.json, TD-TC-009201.step3.moto-reversal.json<br>TC-009202 → TD-TC-009202.step1.moto-purchase.json, TD-TC-009202.step2.timeout-reversal.json, TD-TC-009202.step3.timeout-reversal.json<br>TC-009203 → TD-TC-009203.step1.moto-purchase.json, TD-TC-009203.step2.timeout-reversal.json<br>TC-009204 → TD-TC-009204.step1.moto-purchase.json, TD-TC-009204.step2.moto-reversal.json, TD-TC-009204.step3.totals.json<br>TC-009213 → TD-TC-009213.step1.auth-only.json, TD-TC-009213.step2.cancellation.json<br>TC-009215 → TD-TC-009215.step1.auth-only.json, TD-TC-009215.step2.completion.json, TD-TC-009215.step3.reversal.json<br>TC-009216 → TD-TC-009216.step1.auth-only.json, TD-TC-009216.step2.completion.json, TD-TC-009216.step3.timeout-reversal.json<br>TC-009219 → TD-TC-009219.step1.auth-only.json, TD-TC-009219.step2.cancellation.json<br>TC-009223 → TD-TC-009223.step1.auth-only.json, TD-TC-009223.step2.cancellation.json, TD-TC-009223.step3.cancellation.json<br>TC-009224 → TD-TC-009224.step1.auth-only.json, TD-TC-009224.step2.cancellation.json<br>TC-009225 → TD-TC-009225.step1.auth-only.json, TD-TC-009225.step2.cancellation.json, TD-TC-009225.step3.totals.json<br>TC-009237 → TD-TC-009237.step1.auth-only.json, TD-TC-009237.step2.cancellation.json<br>TC-009239 → TD-TC-009239.step1.auth-only.json, TD-TC-009239.step2.completion.json, TD-TC-009239.step3.reversal.json<br>TC-009240 → TD-TC-009240.step1.auth-only.json, TD-TC-009240.step2.completion.json, TD-TC-009240.step3.timeout-reversal.json<br>TC-009243 → TD-TC-009243.step1.auth-only.json, TD-TC-009243.step2.cancellation.json<br>TC-009247 → TD-TC-009247.step1.auth-only.json, TD-TC-009247.step2.cancellation.json, TD-TC-009247.step3.cancellation.json<br>TC-009248 → TD-TC-009248.step1.auth-only.json, TD-TC-009248.step2.cancellation.json<br>TC-009249 → TD-TC-009249.step1.auth-only.json, TD-TC-009249.step2.cancellation.json, TD-TC-009249.step3.totals.json<br>TC-009255 → TD-TC-009255.step1.auth-only.json, TD-TC-009255.step2.cancellation.json<br>TC-009257 → TD-TC-009257.step1.auth-only.json, TD-TC-009257.step2.cancellation.json<br>TC-009265 → TD-TC-009265.step1.auth-only.json, TD-TC-009265.step2.cancellation.json<br>TC-009267 → TD-TC-009267.step1.auth-only.json, TD-TC-009267.step2.completion.json, TD-TC-009267.step3.reversal.json<br>TC-009268 → TD-TC-009268.step1.auth-only.json, TD-TC-009268.step2.completion.json, TD-TC-009268.step3.timeout-reversal.json<br>TC-009271 → TD-TC-009271.step1.auth-only.json, TD-TC-009271.step2.cancellation.json<br>TC-009273 → TD-TC-009273.step1.auth-only.json, TD-TC-009273.step2.cancellation.json, TD-TC-009273.step3.cancellation.json<br>TC-009274 → TD-TC-009274.step1.auth-only.json, TD-TC-009274.step2.cancellation.json<br>TC-009275 → TD-TC-009275.step1.auth-only.json, TD-TC-009275.step2.cancellation.json, TD-TC-009275.step3.totals.json<br>TC-009286 → TD-TC-009286.step1.auth-only.json, TD-TC-009286.step2.cancellation.json<br>TC-009288 → TD-TC-009288.step1.auth-only.json, TD-TC-009288.step2.completion.json, TD-TC-009288.step3.reversal.json<br>TC-009289 → TD-TC-009289.step1.auth-only.json, TD-TC-009289.step2.completion.json, TD-TC-009289.step3.timeout-reversal.json<br>TC-009292 → TD-TC-009292.step1.auth-only.json, TD-TC-009292.step2.cancellation.json<br>TC-009294 → TD-TC-009294.step1.auth-only.json, TD-TC-009294.step2.cancellation.json, TD-TC-009294.step3.cancellation.json<br>TC-009295 → TD-TC-009295.step1.auth-only.json, TD-TC-009295.step2.cancellation.json<br>TC-009296 → TD-TC-009296.step1.auth-only.json, TD-TC-009296.step2.cancellation.json, TD-TC-009296.step3.totals.json<br>TC-009307 → TD-TC-009307.step1.auth-only.json, TD-TC-009307.step2.cancellation.json<br>TC-009309 → TD-TC-009309.step1.auth-only.json, TD-TC-009309.step2.completion.json, TD-TC-009309.step3.reversal.json<br>TC-009310 → TD-TC-009310.step1.auth-only.json, TD-TC-009310.step2.completion.json, TD-TC-009310.step3.timeout-reversal.json<br>TC-009313 → TD-TC-009313.step1.auth-only.json, TD-TC-009313.step2.cancellation.json<br>TC-009315 → TD-TC-009315.step1.auth-only.json, TD-TC-009315.step2.cancellation.json, TD-TC-009315.step3.cancellation.json<br>TC-009316 → TD-TC-009316.step1.auth-only.json, TD-TC-009316.step2.cancellation.json<br>TC-009317 → TD-TC-009317.step1.auth-only.json, TD-TC-009317.step2.cancellation.json, TD-TC-009317.step3.totals.json<br>TC-009328 → TD-TC-009328.step1.auth-only.json, TD-TC-009328.step2.cancellation.json<br>TC-009330 → TD-TC-009330.step1.auth-only.json, TD-TC-009330.step2.completion.json, TD-TC-009330.step3.reversal.json<br>TC-009331 → TD-TC-009331.step1.auth-only.json, TD-TC-009331.step2.completion.json, TD-TC-009331.step3.timeout-reversal.json<br>TC-009334 → TD-TC-009334.step1.auth-only.json, TD-TC-009334.step2.cancellation.json<br>TC-009336 → TD-TC-009336.step1.auth-only.json, TD-TC-009336.step2.cancellation.json, TD-TC-009336.step3.cancellation.json<br>TC-009337 → TD-TC-009337.step1.auth-only.json, TD-TC-009337.step2.cancellation.json<br>TC-009338 → TD-TC-009338.step1.auth-only.json, TD-TC-009338.step2.cancellation.json, TD-TC-009338.step3.totals.json<br>TC-009349 → TD-TC-009349.step1.auth-only.json, TD-TC-009349.step2.cancellation.json<br>TC-009351 → TD-TC-009351.step1.auth-only.json, TD-TC-009351.step2.completion.json, TD-TC-009351.step3.reversal.json<br>TC-009352 → TD-TC-009352.step1.auth-only.json, TD-TC-009352.step2.completion.json, TD-TC-009352.step3.timeout-reversal.json<br>TC-009355 → TD-TC-009355.step1.auth-only.json, TD-TC-009355.step2.cancellation.json<br>TC-009357 → TD-TC-009357.step1.auth-only.json, TD-TC-009357.step2.cancellation.json, TD-TC-009357.step3.cancellation.json<br>TC-009358 → TD-TC-009358.step1.auth-only.json, TD-TC-009358.step2.cancellation.json<br>TC-009359 → TD-TC-009359.step1.auth-only.json, TD-TC-009359.step2.cancellation.json, TD-TC-009359.step3.totals.json<br>TC-009370 → TD-TC-009370.step1.auth-only.json, TD-TC-009370.step2.cancellation.json<br>TC-009372 → TD-TC-009372.step1.auth-only.json, TD-TC-009372.step2.completion.json, TD-TC-009372.step3.reversal.json<br>TC-009373 → TD-TC-009373.step1.auth-only.json, TD-TC-009373.step2.completion.json, TD-TC-009373.step3.timeout-reversal.json<br>TC-009376 → TD-TC-009376.step1.auth-only.json, TD-TC-009376.step2.cancellation.json<br>TC-009378 → TD-TC-009378.step1.auth-only.json, TD-TC-009378.step2.cancellation.json, TD-TC-009378.step3.cancellation.json<br>TC-009379 → TD-TC-009379.step1.auth-only.json, TD-TC-009379.step2.cancellation.json<br>TC-009380 → TD-TC-009380.step1.auth-only.json, TD-TC-009380.step2.cancellation.json, TD-TC-009380.step3.totals.json<br>TC-009390 → TD-TC-009390.step1.moto-auth-only.json, TD-TC-009390.step2.cancellation.json<br>TC-009392 → TD-TC-009392.step1.moto-auth-only.json, TD-TC-009392.step2.cancellation.json, TD-TC-009392.step3.cancellation.json<br>TC-009393 → TD-TC-009393.step1.moto-auth-only.json, TD-TC-009393.step2.cancellation.json<br>TC-009394 → TD-TC-009394.step1.moto-auth-only.json, TD-TC-009394.step2.cancellation.json, TD-TC-009394.step3.totals.json<br>TC-009399 → TD-TC-009399.json<br>TC-009400 → TD-TC-009400.json<br>TC-009401 → TD-TC-009401.json<br>TC-009402 → TD-TC-009402.json<br>TC-009403 → TD-TC-009403.json<br>TC-009404 → TD-TC-009404.json<br>TC-009405 → TD-TC-009405.json<br>TC-009406 → TD-TC-009406.json<br>TC-009407 → TD-TC-009407.json<br>TC-009419 → TD-TC-009419.step1.moto-auth-only.json, TD-TC-009419.step2.cancellation.json<br>TC-009421 → TD-TC-009421.step1.moto-auth-only.json, TD-TC-009421.step2.cancellation.json, TD-TC-009421.step3.cancellation.json<br>TC-009422 → TD-TC-009422.step1.moto-auth-only.json, TD-TC-009422.step2.cancellation.json<br>TC-009423 → TD-TC-009423.step1.moto-auth-only.json, TD-TC-009423.step2.cancellation.json, TD-TC-009423.step3.totals.json<br>TC-009428 → TD-TC-009428.json<br>TC-009429 → TD-TC-009429.step1.return.json, TD-TC-009429.step2.void-return.json<br>TC-009430 → TD-TC-009430.step1.return.json, TD-TC-009430.step2.void-return.json<br>TC-009431 → TD-TC-009431.step1.return.json, TD-TC-009431.step2.void-return.json<br>TC-009432 → TD-TC-009432.step1.return.json, TD-TC-009432.step2.void-return.json, TD-TC-009432.step3.void-return.json<br>TC-009433 → TD-TC-009433.step1.return.json, TD-TC-009433.step2.void-return.json, TD-TC-009433.step3.totals.json<br>TC-009434 → TD-TC-009434.step1.return.json, TD-TC-009434.step2.totals.json<br>TC-009435 → TD-TC-009435.json<br>TC-009437 → TD-TC-009437.json<br>TC-009438 → TD-TC-009438.step1.return.json, TD-TC-009438.step2.void-return.json<br>TC-009439 → TD-TC-009439.step1.return.json, TD-TC-009439.step2.void-return.json<br>TC-009440 → TD-TC-009440.step1.return.json, TD-TC-009440.step2.void-return.json<br>TC-009441 → TD-TC-009441.step1.return.json, TD-TC-009441.step2.void-return.json, TD-TC-009441.step3.void-return.json<br>TC-009442 → TD-TC-009442.step1.return.json, TD-TC-009442.step2.void-return.json, TD-TC-009442.step3.totals.json<br>TC-009443 → TD-TC-009443.step1.return.json, TD-TC-009443.step2.totals.json<br>TC-009444 → TD-TC-009444.json<br>TC-009446 → TD-TC-009446.json<br>TC-009447 → TD-TC-009447.step1.return.json, TD-TC-009447.step2.void-return.json<br>TC-009448 → TD-TC-009448.step1.return.json, TD-TC-009448.step2.void-return.json<br>TC-009449 → TD-TC-009449.step1.return.json, TD-TC-009449.step2.void-return.json<br>TC-009450 → TD-TC-009450.step1.return.json, TD-TC-009450.step2.void-return.json, TD-TC-009450.step3.void-return.json<br>TC-009451 → TD-TC-009451.step1.return.json, TD-TC-009451.step2.void-return.json, TD-TC-009451.step3.totals.json<br>TC-009452 → TD-TC-009452.step1.return.json, TD-TC-009452.step2.totals.json<br>TC-009454 → TD-TC-009454.step1.return.json, TD-TC-009454.step2.void-return.json<br>TC-009455 → TD-TC-009455.step1.return.json, TD-TC-009455.step2.void-return.json<br>TC-009456 → TD-TC-009456.json<br>TC-009457 → TD-TC-009457.step1.return.json, TD-TC-009457.step2.void-return.json<br>TC-009458 → TD-TC-009458.step1.return.json, TD-TC-009458.step2.void-return.json<br>TC-009459 → TD-TC-009459.step1.return.json, TD-TC-009459.step2.void-return.json<br>TC-009460 → TD-TC-009460.step1.return.json, TD-TC-009460.step2.void-return.json, TD-TC-009460.step3.void-return.json<br>TC-009461 → TD-TC-009461.step1.return.json, TD-TC-009461.step2.void-return.json, TD-TC-009461.step3.totals.json<br>TC-009462 → TD-TC-009462.step1.return.json, TD-TC-009462.step2.totals.json<br>TC-009464 → TD-TC-009464.json<br>TC-009465 → TD-TC-009465.step1.return.json, TD-TC-009465.step2.void-return.json<br>TC-009466 → TD-TC-009466.step1.return.json, TD-TC-009466.step2.void-return.json<br>TC-009467 → TD-TC-009467.step1.return.json, TD-TC-009467.step2.void-return.json<br>TC-009468 → TD-TC-009468.step1.return.json, TD-TC-009468.step2.void-return.json, TD-TC-009468.step3.void-return.json<br>TC-009469 → TD-TC-009469.step1.return.json, TD-TC-009469.step2.void-return.json, TD-TC-009469.step3.totals.json<br>TC-009470 → TD-TC-009470.step1.return.json, TD-TC-009470.step2.totals.json<br>TC-009472 → TD-TC-009472.json<br>TC-009473 → TD-TC-009473.step1.return.json, TD-TC-009473.step2.void-return.json<br>TC-009474 → TD-TC-009474.step1.return.json, TD-TC-009474.step2.void-return.json<br>TC-009475 → TD-TC-009475.step1.return.json, TD-TC-009475.step2.void-return.json<br>TC-009476 → TD-TC-009476.step1.return.json, TD-TC-009476.step2.void-return.json, TD-TC-009476.step3.void-return.json<br>TC-009477 → TD-TC-009477.step1.return.json, TD-TC-009477.step2.void-return.json, TD-TC-009477.step3.totals.json<br>TC-009478 → TD-TC-009478.step1.return.json, TD-TC-009478.step2.totals.json<br>TC-009480 → TD-TC-009480.json<br>TC-009481 → TD-TC-009481.step1.return.json, TD-TC-009481.step2.void-return.json<br>TC-009482 → TD-TC-009482.step1.return.json, TD-TC-009482.step2.void-return.json<br>TC-009483 → TD-TC-009483.step1.return.json, TD-TC-009483.step2.void-return.json<br>TC-009484 → TD-TC-009484.step1.return.json, TD-TC-009484.step2.void-return.json, TD-TC-009484.step3.void-return.json<br>TC-009485 → TD-TC-009485.step1.return.json, TD-TC-009485.step2.void-return.json, TD-TC-009485.step3.totals.json<br>TC-009486 → TD-TC-009486.step1.return.json, TD-TC-009486.step2.totals.json<br>TC-009488 → TD-TC-009488.json<br>TC-009489 → TD-TC-009489.step1.return.json, TD-TC-009489.step2.void-return.json<br>TC-009490 → TD-TC-009490.step1.return.json, TD-TC-009490.step2.void-return.json<br>TC-009491 → TD-TC-009491.step1.return.json, TD-TC-009491.step2.void-return.json<br>TC-009492 → TD-TC-009492.step1.return.json, TD-TC-009492.step2.void-return.json, TD-TC-009492.step3.void-return.json<br>TC-009493 → TD-TC-009493.step1.return.json, TD-TC-009493.step2.void-return.json, TD-TC-009493.step3.totals.json<br>TC-009494 → TD-TC-009494.step1.return.json, TD-TC-009494.step2.totals.json<br>TC-009496 → TD-TC-009496.json<br>TC-009497 → TD-TC-009497.step1.balance-inquiry.json, TD-TC-009497.step2.totals.json<br>TC-009498 → TD-TC-009498.json<br>TC-009500 → TD-TC-009500.json<br>TC-009501 → TD-TC-009501.step1.balance-inquiry.json, TD-TC-009501.step2.totals.json<br>TC-009502 → TD-TC-009502.json<br>TC-009504 → TD-TC-009504.json<br>TC-009505 → TD-TC-009505.step1.balance-inquiry.json, TD-TC-009505.step2.totals.json<br>TC-009507 → TD-TC-009507.json<br>TC-009508 → TD-TC-009508.step1.balance-inquiry.json, TD-TC-009508.step2.totals.json<br>TC-009510 → TD-TC-009510.json<br>TC-009511 → TD-TC-009511.step1.balance-inquiry.json, TD-TC-009511.step2.totals.json<br>TC-009513 → TD-TC-009513.json<br>TC-009514 → TD-TC-009514.step1.balance-inquiry.json, TD-TC-009514.step2.totals.json<br>TC-009516 → TD-TC-009516.json<br>TC-009517 → TD-TC-009517.step1.balance-inquiry.json, TD-TC-009517.step2.totals.json<br>TC-009519 → TD-TC-009519.json<br>TC-009520 → TD-TC-009520.step1.balance-inquiry.json, TD-TC-009520.step2.totals.json<br>TC-009551 → TD-TC-009551.step1.purchase.json, TD-TC-009551.step2.reversal.json, TD-TC-009551.step3.reversal.json<br>TC-009555 → TD-TC-009555.step1.purchase.json, TD-TC-009555.step2.reversal.json, TD-TC-009555.step3.reversal.json<br>TC-009559 → TD-TC-009559.step1.purchase.json, TD-TC-009559.step2.reversal.json, TD-TC-009559.step3.reversal.json<br>TC-009562 → TD-TC-009562.step1.purchase.json, TD-TC-009562.step2.reversal.json, TD-TC-009562.step3.reversal.json<br>TC-009565 → TD-TC-009565.step1.purchase.json, TD-TC-009565.step2.reversal.json, TD-TC-009565.step3.reversal.json<br>TC-009568 → TD-TC-009568.step1.purchase.json, TD-TC-009568.step2.reversal.json, TD-TC-009568.step3.reversal.json<br>TC-009571 → TD-TC-009571.step1.purchase.json, TD-TC-009571.step2.reversal.json, TD-TC-009571.step3.reversal.json<br>TC-009587 → TD-TC-009587.json<br>TC-009588 → TD-TC-009588.json<br>TC-009589 → TD-TC-009589.json<br>TC-009590 → TD-TC-009590.json<br>TC-009591 → TD-TC-009591.json<br>TC-009592 → TD-TC-009592.json<br>TC-009593 → TD-TC-009593.json<br>TC-009595 → TD-TC-009595.step1.purchase.json, TD-TC-009595.step2.timeout-reversal.json<br>TC-009596 → TD-TC-009596.step1.purchase.json, TD-TC-009596.step2.timeout-reversal.json, TD-TC-009596.step3.timeout-reversal.json<br>TC-009601 → TD-TC-009601.step1.purchase.json, TD-TC-009601.step2.timeout-reversal.json<br>TC-009602 → TD-TC-009602.step1.purchase.json, TD-TC-009602.step2.timeout-reversal.json, TD-TC-009602.step3.timeout-reversal.json<br>TC-009607 → TD-TC-009607.step1.purchase.json, TD-TC-009607.step2.timeout-reversal.json<br>TC-009608 → TD-TC-009608.step1.purchase.json, TD-TC-009608.step2.timeout-reversal.json, TD-TC-009608.step3.timeout-reversal.json<br>TC-009612 → TD-TC-009612.step1.purchase.json, TD-TC-009612.step2.timeout-reversal.json<br>TC-009613 → TD-TC-009613.step1.purchase.json, TD-TC-009613.step2.timeout-reversal.json, TD-TC-009613.step3.timeout-reversal.json<br>TC-009617 → TD-TC-009617.step1.purchase.json, TD-TC-009617.step2.timeout-reversal.json<br>TC-009618 → TD-TC-009618.step1.purchase.json, TD-TC-009618.step2.timeout-reversal.json, TD-TC-009618.step3.timeout-reversal.json<br>TC-009622 → TD-TC-009622.step1.auth-only.json, TD-TC-009622.step2.cancellation.json<br>TC-009624 → TD-TC-009624.step1.auth-only.json, TD-TC-009624.step2.completion.json, TD-TC-009624.step3.timeout-reversal.json<br>TC-009627 → TD-TC-009627.step1.auth-only.json, TD-TC-009627.step2.cancellation.json<br>TC-009631 → TD-TC-009631.step1.auth-only.json, TD-TC-009631.step2.cancellation.json, TD-TC-009631.step3.cancellation.json<br>TC-009634 → TD-TC-009634.step1.auth-only.json, TD-TC-009634.step2.cancellation.json<br>TC-009636 → TD-TC-009636.step1.auth-only.json, TD-TC-009636.step2.completion.json, TD-TC-009636.step3.timeout-reversal.json<br>TC-009639 → TD-TC-009639.step1.auth-only.json, TD-TC-009639.step2.cancellation.json<br>TC-009643 → TD-TC-009643.step1.auth-only.json, TD-TC-009643.step2.cancellation.json, TD-TC-009643.step3.cancellation.json<br>TC-009645 → TD-TC-009645.step1.auth-only.json, TD-TC-009645.step2.cancellation.json<br>TC-009647 → TD-TC-009647.step1.auth-only.json, TD-TC-009647.step2.cancellation.json<br>TC-009650 → TD-TC-009650.step1.auth-only.json, TD-TC-009650.step2.cancellation.json<br>TC-009652 → TD-TC-009652.step1.auth-only.json, TD-TC-009652.step2.completion.json, TD-TC-009652.step3.timeout-reversal.json<br>TC-009655 → TD-TC-009655.step1.auth-only.json, TD-TC-009655.step2.cancellation.json<br>TC-009657 → TD-TC-009657.step1.auth-only.json, TD-TC-009657.step2.cancellation.json, TD-TC-009657.step3.cancellation.json<br>TC-009660 → TD-TC-009660.step1.auth-only.json, TD-TC-009660.step2.cancellation.json<br>TC-009662 → TD-TC-009662.step1.auth-only.json, TD-TC-009662.step2.completion.json, TD-TC-009662.step3.timeout-reversal.json<br>TC-009665 → TD-TC-009665.step1.auth-only.json, TD-TC-009665.step2.cancellation.json<br>TC-009667 → TD-TC-009667.step1.auth-only.json, TD-TC-009667.step2.cancellation.json, TD-TC-009667.step3.cancellation.json<br>TC-009670 → TD-TC-009670.step1.auth-only.json, TD-TC-009670.step2.cancellation.json<br>TC-009672 → TD-TC-009672.step1.auth-only.json, TD-TC-009672.step2.completion.json, TD-TC-009672.step3.timeout-reversal.json<br>TC-009675 → TD-TC-009675.step1.auth-only.json, TD-TC-009675.step2.cancellation.json<br>TC-009677 → TD-TC-009677.step1.auth-only.json, TD-TC-009677.step2.cancellation.json, TD-TC-009677.step3.cancellation.json<br>TC-009681 → TD-TC-009681.step1.purchase.json, TD-TC-009681.step2.timeout-reversal.json<br>TC-009682 → TD-TC-009682.step1.purchase.json, TD-TC-009682.step2.timeout-reversal.json, TD-TC-009682.step3.timeout-reversal.json<br>TC-009687 → TD-TC-009687.step1.purchase.json, TD-TC-009687.step2.timeout-reversal.json<br>TC-009688 → TD-TC-009688.step1.purchase.json, TD-TC-009688.step2.timeout-reversal.json, TD-TC-009688.step3.timeout-reversal.json<br>TC-009692 → TD-TC-009692.step1.purchase.json, TD-TC-009692.step2.timeout-reversal.json<br>TC-009693 → TD-TC-009693.step1.purchase.json, TD-TC-009693.step2.timeout-reversal.json, TD-TC-009693.step3.timeout-reversal.json<br>TC-009696 → TD-TC-009696.step1.purchase.json, TD-TC-009696.step2.timeout-reversal.json<br>TC-009697 → TD-TC-009697.step1.purchase.json, TD-TC-009697.step2.timeout-reversal.json, TD-TC-009697.step3.timeout-reversal.json<br>TC-009700 → TD-TC-009700.step1.purchase.json, TD-TC-009700.step2.timeout-reversal.json<br>TC-009701 → TD-TC-009701.step1.purchase.json, TD-TC-009701.step2.timeout-reversal.json, TD-TC-009701.step3.timeout-reversal.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-008874.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/mastercard_credit/MasterCard_Credit_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-008875** (BR3_TS1_TC26)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]"*<br>**Goal:** Valid flow: Purchase/Capture → Time-out Reversal<br>**File:** `TD-TC-008875.step1.purchase.json`, `TD-TC-008875.step2.timeout-reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-008875.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`083`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5168088349533432`**<br>• **Card Discretionary Block Data** = **`300420110620052`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`088751`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-008875.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5168088349533432`**<br>• **Card Discretionary Block Data** = **`3004`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`088751`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 23](<../../../../30_11_11_full_run/mastercard_credit/test_cases/test_cases.jsonl#L23>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

36

</td>
<td align="left" valign="top">

**50 TCs** (Main)<br>TC-008876 → TD-TC-008876.step1.purchase.json, TD-TC-008876.step2.void.json<br>TC-008877 → TD-TC-008877.step1.purchase.json, TD-TC-008877.step2.split-tender.json<br>TC-008881 → TD-TC-008881.step1.purchase.json, TD-TC-008881.step2.timeout-reversal.json<br>TC-008920 → TD-TC-008920.step1.purchase.json, TD-TC-008920.step2.void.json<br>TC-008921 → TD-TC-008921.step1.purchase.json, TD-TC-008921.step2.split-tender.json<br>TC-008925 → TD-TC-008925.step1.purchase.json, TD-TC-008925.step2.timeout-reversal.json<br>TC-008963 → TD-TC-008963.step1.purchase.json, TD-TC-008963.step2.void.json<br>TC-008964 → TD-TC-008964.step1.purchase.json, TD-TC-008964.step2.split-tender.json<br>TC-008968 → TD-TC-008968.step1.purchase.json, TD-TC-008968.step2.timeout-reversal.json<br>TC-009003 → TD-TC-009003.step1.purchase.json, TD-TC-009003.step2.void.json<br>TC-009004 → TD-TC-009004.step1.purchase.json, TD-TC-009004.step2.split-tender.json<br>TC-009008 → TD-TC-009008.step1.purchase.json, TD-TC-009008.step2.timeout-reversal.json<br>TC-009042 → TD-TC-009042.step1.purchase.json, TD-TC-009042.step2.void.json<br>TC-009043 → TD-TC-009043.step1.purchase.json, TD-TC-009043.step2.split-tender.json<br>TC-009047 → TD-TC-009047.step1.purchase.json, TD-TC-009047.step2.timeout-reversal.json<br>TC-009081 → TD-TC-009081.step1.purchase.json, TD-TC-009081.step2.void.json<br>TC-009082 → TD-TC-009082.step1.purchase.json, TD-TC-009082.step2.split-tender.json<br>TC-009086 → TD-TC-009086.step1.purchase.json, TD-TC-009086.step2.timeout-reversal.json<br>TC-009121 → TD-TC-009121.step1.purchase.json, TD-TC-009121.step2.void.json<br>TC-009122 → TD-TC-009122.step1.purchase.json, TD-TC-009122.step2.split-tender.json<br>TC-009126 → TD-TC-009126.step1.purchase.json, TD-TC-009126.step2.timeout-reversal.json<br>TC-009161 → TD-TC-009161.step1.purchase.json, TD-TC-009161.step2.void.json<br>TC-009162 → TD-TC-009162.step1.purchase.json, TD-TC-009162.step2.split-tender.json<br>TC-009166 → TD-TC-009166.step1.purchase.json, TD-TC-009166.step2.timeout-reversal.json<br>TC-009219 → TD-TC-009219.step1.auth-only.json, TD-TC-009219.step2.cancellation.json<br>TC-009220 → TD-TC-009220.step1.auth-only.json, TD-TC-009220.step2.split-tender.json<br>TC-009243 → TD-TC-009243.step1.auth-only.json, TD-TC-009243.step2.cancellation.json<br>TC-009244 → TD-TC-009244.step1.auth-only.json, TD-TC-009244.step2.split-tender.json<br>TC-009271 → TD-TC-009271.step1.auth-only.json, TD-TC-009271.step2.cancellation.json<br>TC-009272 → TD-TC-009272.step1.auth-only.json, TD-TC-009272.step2.split-tender.json<br>TC-009292 → TD-TC-009292.step1.auth-only.json, TD-TC-009292.step2.cancellation.json<br>TC-009293 → TD-TC-009293.step1.auth-only.json, TD-TC-009293.step2.split-tender.json<br>TC-009313 → TD-TC-009313.step1.auth-only.json, TD-TC-009313.step2.cancellation.json<br>TC-009314 → TD-TC-009314.step1.auth-only.json, TD-TC-009314.step2.split-tender.json<br>TC-009334 → TD-TC-009334.step1.auth-only.json, TD-TC-009334.step2.cancellation.json<br>TC-009335 → TD-TC-009335.step1.auth-only.json, TD-TC-009335.step2.split-tender.json<br>TC-009355 → TD-TC-009355.step1.auth-only.json, TD-TC-009355.step2.cancellation.json<br>TC-009356 → TD-TC-009356.step1.auth-only.json, TD-TC-009356.step2.split-tender.json<br>TC-009376 → TD-TC-009376.step1.auth-only.json, TD-TC-009376.step2.cancellation.json<br>TC-009377 → TD-TC-009377.step1.auth-only.json, TD-TC-009377.step2.split-tender.json<br>TC-009627 → TD-TC-009627.step1.auth-only.json, TD-TC-009627.step2.cancellation.json<br>TC-009628 → TD-TC-009628.step1.auth-only.json, TD-TC-009628.step2.split-tender.json<br>TC-009639 → TD-TC-009639.step1.auth-only.json, TD-TC-009639.step2.cancellation.json<br>TC-009640 → TD-TC-009640.step1.auth-only.json, TD-TC-009640.step2.split-tender.json<br>TC-009655 → TD-TC-009655.step1.auth-only.json, TD-TC-009655.step2.cancellation.json<br>TC-009656 → TD-TC-009656.step1.auth-only.json, TD-TC-009656.step2.split-tender.json<br>TC-009665 → TD-TC-009665.step1.auth-only.json, TD-TC-009665.step2.cancellation.json<br>TC-009666 → TD-TC-009666.step1.auth-only.json, TD-TC-009666.step2.split-tender.json<br>TC-009675 → TD-TC-009675.step1.auth-only.json, TD-TC-009675.step2.cancellation.json<br>TC-009676 → TD-TC-009676.step1.auth-only.json, TD-TC-009676.step2.split-tender.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.87 comes from an unrelated section (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The quote cited for p.87 comes from an unrelated section (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The quote is word-for-word, but it comes from Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service), PDF p.87 (printed 10-8); that section is about FSA/HRA healthcare benefit cards.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 10.1.2.1 Partial Approval Transaction, PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.85** (printed 10-8), Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service): "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=85>)<br>
**ATL105 2026-3, PDF p.82** (printed 10-5), Section 10.1.2.1 Partial Approval Transaction: "Approved Amount (Element No. 6) contains the approved partial amount, and the POS device must prompt for payment of the remaining balance due on the sale." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=82>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/mastercard_credit/MasterCard_Credit_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-008876** (BR3_TS1_TC27)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved"*<br>**Goal:** Valid flow: Purchase/Capture partially approved → Purchase Reversal for the approved amount<br>**File:** `TD-TC-008876.step1.purchase.json`, `TD-TC-008876.step2.void.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-008876.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`083`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5108116058904727`**<br>• **Card Discretionary Block Data** = **`300520108635138`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`088761`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-008876.step2.void.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`077`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `020`<br>• **Account Number** = **`5108116058904727`**<br>• **Card Discretionary Block Data** = **`3005`**<br>• **Nonfuel Amount** = **`750`**<br>• **Sequence Number** = **`088761`**<br>• **Approval Number** = **`Z8SPSX`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The quote is word-for-word, but it comes from Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service), PDF p.87 (printed 10-8); that section is about FSA/HRA healthcare benefit cards. ⚠️<br>• **Actual** = `spec_basis[1]` = p.87: "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." ⚠️<br>• **Expected** = Cite Section 10.1.2.1 Partial Approval Transaction, PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card.<br><br>**Corrected version.** Cite Section 10.1.2.1 Partial Approval Transaction, PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 24](<../../../../30_11_11_full_run/mastercard_credit/test_cases/test_cases.jsonl#L24>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

37

</td>
<td align="left" valign="top">

**44 TCs** (Main)<br>TC-008854 → TD-TC-008854.json<br>TC-008860 → TD-TC-008860.json<br>TC-008861 → TD-TC-008861.json<br>TC-008866 → TD-TC-008866.json<br>TC-008897 → TD-TC-008897.json<br>TC-008903 → TD-TC-008903.json<br>TC-008904 → TD-TC-008904.json<br>TC-008909 → TD-TC-008909.json<br>TC-008940 → TD-TC-008940.json<br>TC-008947 → TD-TC-008947.json<br>TC-008980 → TD-TC-008980.json<br>TC-008987 → TD-TC-008987.json<br>TC-009019 → TD-TC-009019.json<br>TC-009026 → TD-TC-009026.json<br>TC-009059 → TD-TC-009059.json<br>TC-009066 → TD-TC-009066.json<br>TC-009098 → TD-TC-009098.step1.purchase.json, TD-TC-009098.step2.reversal.json<br>TC-009099 → TD-TC-009099.json<br>TC-009106 → TD-TC-009106.json<br>TC-009139 → TD-TC-009139.json<br>TC-009146 → TD-TC-009146.json<br>TC-009399 → TD-TC-009399.json<br>TC-009400 → TD-TC-009400.json<br>TC-009401 → TD-TC-009401.json<br>TC-009402 → TD-TC-009402.json<br>TC-009403 → TD-TC-009403.json<br>TC-009404 → TD-TC-009404.json<br>TC-009405 → TD-TC-009405.json<br>TC-009406 → TD-TC-009406.json<br>TC-009407 → TD-TC-009407.json<br>TC-009680 → TD-TC-009680.json<br>TC-009686 → TD-TC-009686.json<br>TC-009717 → TD-TC-009717.json<br>TC-009718 → TD-TC-009718.json<br>TC-009720 → TD-TC-009720.json<br>TC-009722 → TD-TC-009722.json<br>TC-009723 → TD-TC-009723.json<br>TC-009724 → TD-TC-009724.json<br>TC-009726 → TD-TC-009726.json<br>TC-009728 → TD-TC-009728.json<br>TC-009729 → TD-TC-009729.json<br>TC-009730 → TD-TC-009730.json<br>TC-009731 → TD-TC-009731.json<br>TC-009732 → TD-TC-009732.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/mastercard_credit/MasterCard_Credit_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-008854** (BR3_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-008854.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5158644613167836`**<br>• **Card Discretionary Block Data** = **`311020127370826`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`088541`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/mastercard_credit/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

38

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-009727 → TD-TC-009727.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/mastercard_credit/MasterCard_Credit_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009727** (BR3_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-009727.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5180544778622934`**<br>• **Card Discretionary Block Data** = **`300420162852830`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`097271`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 834](<../../../../30_11_11_full_run/mastercard_credit/test_cases/test_cases.jsonl#L834>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

39

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-009729 → TD-TC-009729.json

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
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/mastercard_credit/MasterCard_Credit_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009729** (BR3_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Variable Information one byte over its documented maximum length → declined"*<br>**Goal:** Variable Information one byte over its documented maximum length (982)<br>**File:** `TD-TC-009729.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5194112665756134`**<br>• **Card Discretionary Block Data** = **`300520194983167`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`097291`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `1019`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **empty**, Data = **`AAAAAAAAAAAA…`** (983 characters) ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case cites p.246 for the POS Entry Mode table (Table 005). In ATL105 2026-4, PDF p.246 (printed 12-29) does not contain it; it is on PDF p.555 (printed Appendix I-6). ⚠️<br>• **Actual** = `request → Variable Information Data Segment → Variable Information (source_page), every step` = `null` ⚠️<br>• **Expected** = Change the cited page from 246 to 555. The data values are not affected.<br><br>**Corrected version.** Change the cited page from 246 to 555. The data values are not affected.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 836](<../../../../30_11_11_full_run/mastercard_credit/test_cases/test_cases.jsonl#L836>)) → `request -> Variable Information Data Segment -> Variable Information (source_page), every step`

</td>
</tr>
<tr>
<td align="left" valign="top">

40

</td>
<td align="left" valign="top">

**3 TCs** (Data element)<br>TC-052450 → TD-TC-052450.json<br>TC-052502 → TD-TC-052502.json<br>TC-052589 → TD-TC-052589.json

</td>
<td align="left" valign="top">

**Test design / labelling defect**<br>(Same request as another test case but a different expected result)<br>`C-01`

</td>
<td align="left" valign="top">

**Same request as another test case but a different expected result.**<br><br>Apart from the Sequence Number the message is identical to TC-052447 (all segments compared). TC-052447 expects 0; this test expects 1.<br><br>**Review:** ❌ confirmed for this example (high confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** Different requests for different expected outcomes<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Data element defect 4](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052450** (BRDE_TS1_TC50)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Information Byte value not in its documented valid values"*<br>**Goal:** Information Byte value not in its documented valid values<br>**File:** `TD-TC-052450.json`, status `pending_sme`<br><br>**Step 1: Message type.** `ECA/TeleCheck Service Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 110, 111, 113). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`A`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5560926025739944`**<br>• **Card Discretionary Block Data** = **`28022019496960108110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`524501`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Check Data Segment (Segment 110), Length `112`.**<br>• **MICR Data** = **`RCNHRTN5UWMM…`** (50 characters)<br>• **Check Type** = **`P`**<br>• **Customer Phone Number** = **`2755380162`**<br>• **Customer Last Name** = **`KLUVBQ4FHTRVC0F7TD6ARMLW`**<br>• **Check Issue Date** = **`06152025`**<br>• **Alternate MICRIND** = **`Y`**<br><br>**Step 4: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`911`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 5: ECA/ TeleCheck Data Segment Format ® (Segment 113), Length `051`.**<br>• **ECA Tele Check Clerk ID** = **`1`**<br>• **ECA Tele Check Phone Number** = **`8202518016`**<br>• **Merchant Trace ID** = **`KJYPZ9KKUAOM6RT0K0C3PXQJG`**<br><br>**What is wrong.** Apart from the Sequence Number the message is identical to TC-052447 (all segments compared). TC-052447 expects 0; this test expects 1. ❌<br>• **Actual** = `expected 1 vs 0` ❌<br>• **Expected** = Make the request of the decline test different (decline test card, amount or simulator rule).<br><br>**Corrected version.** Different requests for different expected outcomes<br><br>**Check by hand:** TD-TC-052450.json vs TD-TC-052447.json

</td>
</tr>
<tr>
<td align="left" valign="top">

41

</td>
<td align="left" valign="top">

**1 TC** (Data element)<br>TC-009834 → TD-TC-009834.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Marked 'ready' although the terminal is a placeholder (The Terminal Identifier is a generated placeholder, yet the test cases are marked ready))<br>`C-03`

</td>
<td align="left" valign="top">

**Marked 'ready' although the terminal is a placeholder (The Terminal Identifier is a generated placeholder, yet the test cases are marked ready).**<br><br>**What the checker reports:** The test case status is 'ready', but its Terminal Identifier is still a placeholder.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-009832.<br><br>**Fix:** Keep the test case out of 'ready' until the real Terminal Identifier is supplied.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "The Terminal Identifier must be assigned by and set up at BUYPASS." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br><br>
**Detailed report:** [Data element defect 19](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p19>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009834** (BRDE_TS6_TC41)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Terminal Identifier contains a character outside its character type (AN)"*<br>**Goal:** Terminal Identifier contains a character outside its character type (AN)<br>**File:** `TD-TC-009834.json`, status `ready`<br><br>**Step 1: Message type.** `Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br><br>**Step 2: Totals Data Segment (Segment 105), Length `093`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`AAAAAAAAAAAAAAAAAAAAA#`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`4C7QT1BE`**<br>• **Software Version** = **`6XSCQHWT`**<br>• **Firmware Version** = **`W6T6RW0B`**<br>• **Sequence Number** = **`098341`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br><br>**The question.** The test case status is 'ready', but its Terminal Identifier is still a placeholder. ⚠️<br>• **Actual** = `status` = `ready` ⚠️<br>• **Expected** = `status` = `requires_review` (not `ready`) until the real Terminal Identifier is supplied.<br><br>**Corrected version.** Keep the test case out of 'ready' until the real Terminal Identifier is supplied.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 9](<../../../../30_11_11_full_run/data_element_validation/test_cases/test_cases.jsonl#L9>)) → `status`

</td>
</tr>
<tr>
<td align="left" valign="top">

42

</td>
<td align="left" valign="top">

**1 TC** (Data element)<br>TC-010462 → TD-TC-010462.json

</td>
<td align="left" valign="top">

**Test design / labelling defect**<br>(Same request as another test case (difference only on the device / response side))<br>`C-08`

</td>
<td align="left" valign="top">

**Same request as another test case (difference only on the device / response side).**<br><br>Apart from the Sequence Number the message is identical to TC-010010 (all segments compared). TC-010010 expects 1; this test expects 1. What makes the two tests different is not in the message sent to BUYPASS.<br><br>**Review:** ❌ confirmed for this example (medium confidence).<br><br>**Fix:** Distinct requests for distinct tests (omitted vs empty)<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Data element defect 29](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p29>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010462** (BRDE_TS36_TC7)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS TransArmor Key Load Request – Message structure: Required field Terminal Identifier omitted"*<br>**Goal:** Required field Terminal Identifier omitted<br>**File:** `TD-TC-010462.json`, status `ready`<br><br>**Step 1: Message type.** `TransArmor Key Load Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 116). ✅ (declared count matches the blocks present)<br><br>**Step 2: TransArmor Load Data Segment (Segment 116), Length `046`.**<br>• **Sequence Number** = **`000001`**<br>• **Load Type** = **`K`**<br>• **Hardware Version** = **`G7S0Q4B2`**<br>• **Software Version** = **`X06F44JP`**<br>• **Firmware Version** = **`IL34ZCZ7`**<br><br>**What is wrong.** Apart from the Sequence Number the message is identical to TC-010010 (all segments compared). TC-010010 expects 1; this test expects 1. What makes the two tests different is not in the message sent to BUYPASS. ❌<br>• **Actual** = `expected 1 vs 1` ❌<br>• **Expected** = Check the difference on the device / in the response; optionally use another card.<br><br>**Corrected version.** Distinct requests for distinct tests (omitted vs empty)<br><br>**Check by hand:** TD-TC-010462.json vs TD-TC-010010.json

</td>
</tr>
<tr>
<td align="left" valign="top">

43

</td>
<td align="left" valign="top">

**120 TCs** (Data element)<br>TC-009833 → TD-TC-009833.json<br>TC-009838 → TD-TC-009838.json<br>TC-009842 → TD-TC-009842.json<br>TC-009845 → TD-TC-009845.json<br>TC-009852 → TD-TC-009852.json<br>TC-009856 → TD-TC-009856.json<br>TC-009861 → TD-TC-009861.json<br>TC-009866 → TD-TC-009866.json<br>TC-009871 → TD-TC-009871.json<br>TC-009872 → TD-TC-009872.json<br>TC-009874 → TD-TC-009874.json<br>TC-009878 → TD-TC-009878.json<br>TC-009882 → TD-TC-009882.json<br>TC-009883 → TD-TC-009883.json<br>TC-009885 → TD-TC-009885.json<br>TC-009891 → TD-TC-009891.json<br>TC-009896 → TD-TC-009896.json<br>TC-009897 → TD-TC-009897.json<br>TC-009899 → TD-TC-009899.json<br>TC-009903 → TD-TC-009903.json<br>TC-009904 → TD-TC-009904.json<br>TC-009909 → TD-TC-009909.json<br>TC-009914 → TD-TC-009914.json<br>TC-009921 → TD-TC-009921.json<br>TC-009927 → TD-TC-009927.json<br>TC-009931 → TD-TC-009931.json<br>TC-009934 → TD-TC-009934.json<br>TC-009939 → TD-TC-009939.json<br>TC-009940 → TD-TC-009940.json<br>TC-009942 → TD-TC-009942.json<br>TC-009947 → TD-TC-009947.json<br>TC-009952 → TD-TC-009952.json<br>TC-009957 → TD-TC-009957.json<br>TC-009961 → TD-TC-009961.json<br>TC-009962 → TD-TC-009962.json<br>TC-009964 → TD-TC-009964.json<br>TC-010000 → TD-TC-010000.json<br>TC-010005 → TD-TC-010005.json<br>TC-010006 → TD-TC-010006.json<br>TC-010008 → TD-TC-010008.json<br>TC-010013 → TD-TC-010013.json<br>TC-010017 → TD-TC-010017.json<br>TC-010022 → TD-TC-010022.json<br>TC-010027 → TD-TC-010027.json<br>TC-010034 → TD-TC-010034.json<br>TC-010039 → TD-TC-010039.json<br>TC-010040 → TD-TC-010040.json<br>TC-010042 → TD-TC-010042.json<br>TC-010047 → TD-TC-010047.json<br>TC-010054 → TD-TC-010054.json<br>TC-010060 → TD-TC-010060.json<br>TC-010065 → TD-TC-010065.json<br>TC-010070 → TD-TC-010070.json<br>TC-010076 → TD-TC-010076.json<br>TC-010081 → TD-TC-010081.json<br>TC-010086 → TD-TC-010086.json<br>TC-010094 → TD-TC-010094.json<br>TC-010099 → TD-TC-010099.json<br>TC-010104 → TD-TC-010104.json<br>TC-010108 → TD-TC-010108.json<br>TC-010111 → TD-TC-010111.json<br>TC-010118 → TD-TC-010118.json<br>TC-010122 → TD-TC-010122.json<br>TC-010127 → TD-TC-010127.json<br>TC-010132 → TD-TC-010132.json<br>TC-010137 → TD-TC-010137.json<br>TC-010138 → TD-TC-010138.json<br>TC-010140 → TD-TC-010140.json<br>TC-010145 → TD-TC-010145.json<br>TC-010150 → TD-TC-010150.json<br>TC-010154 → TD-TC-010154.json<br>TC-010158 → TD-TC-010158.json<br>TC-010159 → TD-TC-010159.json<br>TC-010161 → TD-TC-010161.json<br>TC-010167 → TD-TC-010167.json<br>TC-010172 → TD-TC-010172.json<br>TC-010173 → TD-TC-010173.json<br>TC-010175 → TD-TC-010175.json<br>TC-010179 → TD-TC-010179.json<br>TC-010180 → TD-TC-010180.json<br>TC-010240 → TD-TC-010240.json<br>TC-010245 → TD-TC-010245.json<br>TC-010246 → TD-TC-010246.json<br>TC-010248 → TD-TC-010248.json<br>TC-010253 → TD-TC-010253.json<br>TC-010257 → TD-TC-010257.json<br>TC-010262 → TD-TC-010262.json<br>TC-010267 → TD-TC-010267.json<br>TC-010272 → TD-TC-010272.json<br>TC-010282 → TD-TC-010282.json<br>TC-010288 → TD-TC-010288.json<br>TC-010294 → TD-TC-010294.json<br>TC-010299 → TD-TC-010299.json<br>TC-010304 → TD-TC-010304.json<br>TC-010310 → TD-TC-010310.json<br>TC-010316 → TD-TC-010316.json<br>TC-010321 → TD-TC-010321.json<br>TC-010325 → TD-TC-010325.json<br>TC-010330 → TD-TC-010330.json<br>TC-010336 → TD-TC-010336.json<br>TC-010341 → TD-TC-010341.json<br>TC-010345 → TD-TC-010345.json<br>TC-010350 → TD-TC-010350.json<br>TC-010449 → TD-TC-010449.json<br>TC-010450 → TD-TC-010450.json<br>TC-010455 → TD-TC-010455.json<br>TC-010456 → TD-TC-010456.json<br>TC-010466 → TD-TC-010466.json<br>TC-010467 → TD-TC-010467.json<br>TC-010482 → TD-TC-010482.json<br>TC-010483 → TD-TC-010483.json<br>TC-010501 → TD-TC-010501.json<br>TC-010502 → TD-TC-010502.json<br>TC-010514 → TD-TC-010514.json<br>TC-010520 → TD-TC-010520.json<br>TC-010526 → TD-TC-010526.json<br>TC-010529 → TD-TC-010529.json<br>TC-010532 → TD-TC-010532.json<br>TC-010538 → TD-TC-010538.json<br>TC-010544 → TD-TC-010544.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 5 = Approved - Totals; 6 = Approved - Totals with electronic mail retrieval pending; B = Approved - Totals with electronic mail retrieval pending and proprietary data pending; D = Approved - Totals with proprietary data pending; N = Approved - Totals with Proprietary Host Discount data pending; W = Approved - Totals with Proprietary Custom Receipt Text pending for the purchase step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-009828.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "5 Approved—Totals" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "6 Approved—Totals with electronic mail retrieval pending" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "B Approved—Totals with electronic mail retrieval pending and proprietary data pending" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "D Approved—Totals with proprietary data pending" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "N Approved—Totals with Proprietary Host Discount data pending" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Data element defect 30](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p30>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009833** (BRDE_TS6_TC13)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted"*<br>**Goal:** Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted<br>**File:** `TD-TC-009833.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br><br>**Step 2: Totals Data Segment (Segment 105), Length `084`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`4C7QT1BE`**<br>• **Software Version** = **`6XSCQHWT`**<br>• **Firmware Version** = **`W6T6RW0B`**<br>• **Sequence Number** = **`098331`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br><br>**The question.** The test case accepts any of 5 = Approved - Totals; 6 = Approved - Totals with electronic mail retrieval pending; B = Approved - Totals with electronic mail retrieval pending and proprietary data pending; D = Approved - Totals with proprietary data pending; N = Approved - Totals with Proprietary Host Discount data pending; W = Approved - Totals with Proprietary Custom Receipt Text pending for the purchase step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 1)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 8](<../../../../30_11_11_full_run/data_element_validation/test_cases/test_cases.jsonl#L8>)) → `expected_response.response_code (step 1)`

</td>
</tr>
<tr>
<td align="left" valign="top">

44

</td>
<td align="left" valign="top">

**635 TCs** (Data element)<br>TC-009826 → TD-TC-009826.json<br>TC-009827 → TD-TC-009827.json<br>TC-009828 → TD-TC-009828.json<br>TC-009829 → TD-TC-009829.json<br>TC-009830 → TD-TC-009830.json<br>TC-009831 → TD-TC-009831.json<br>TC-009832 → TD-TC-009832.json<br>TC-009833 → TD-TC-009833.json<br>TC-009834 → TD-TC-009834.json<br>TC-009835 → TD-TC-009835.json<br>TC-009837 → TD-TC-009837.json<br>TC-009838 → TD-TC-009838.json<br>TC-009839 → TD-TC-009839.json<br>TC-009841 → TD-TC-009841.json<br>TC-009842 → TD-TC-009842.json<br>TC-009843 → TD-TC-009843.json<br>TC-009844 → TD-TC-009844.json<br>TC-009845 → TD-TC-009845.json<br>TC-009846 → TD-TC-009846.json<br>TC-009847 → TD-TC-009847.json<br>TC-009848 → TD-TC-009848.json<br>TC-009851 → TD-TC-009851.json<br>TC-009852 → TD-TC-009852.json<br>TC-009853 → TD-TC-009853.json<br>TC-009854 → TD-TC-009854.json<br>TC-009855 → TD-TC-009855.json<br>TC-009856 → TD-TC-009856.json<br>TC-009857 → TD-TC-009857.json<br>TC-009858 → TD-TC-009858.json<br>TC-009860 → TD-TC-009860.json<br>TC-009861 → TD-TC-009861.json<br>TC-009862 → TD-TC-009862.json<br>TC-009863 → TD-TC-009863.json<br>TC-009865 → TD-TC-009865.json<br>TC-009866 → TD-TC-009866.json<br>TC-009867 → TD-TC-009867.json<br>TC-009868 → TD-TC-009868.json<br>TC-009873 → TD-TC-009873.json<br>TC-009874 → TD-TC-009874.json<br>TC-009875 → TD-TC-009875.json<br>TC-009877 → TD-TC-009877.json<br>TC-009878 → TD-TC-009878.json<br>TC-009879 → TD-TC-009879.json<br>TC-009880 → TD-TC-009880.json<br>TC-009884 → TD-TC-009884.json<br>TC-009885 → TD-TC-009885.json<br>TC-009886 → TD-TC-009886.json<br>TC-009887 → TD-TC-009887.json<br>TC-009888 → TD-TC-009888.json<br>TC-009890 → TD-TC-009890.json<br>TC-009891 → TD-TC-009891.json<br>TC-009892 → TD-TC-009892.json<br>TC-009893 → TD-TC-009893.json<br>TC-009898 → TD-TC-009898.json<br>TC-009899 → TD-TC-009899.json<br>TC-009900 → TD-TC-009900.json<br>TC-009901 → TD-TC-009901.json<br>TC-009907 → TD-TC-009907.json<br>TC-009908 → TD-TC-009908.json<br>TC-009909 → TD-TC-009909.json<br>TC-009910 → TD-TC-009910.json<br>TC-009911 → TD-TC-009911.json<br>TC-009912 → TD-TC-009912.json<br>TC-009913 → TD-TC-009913.json<br>TC-009914 → TD-TC-009914.json<br>TC-009915 → TD-TC-009915.json<br>TC-009916 → TD-TC-009916.json<br>TC-009917 → TD-TC-009917.json<br>TC-009918 → TD-TC-009918.json<br>TC-009919 → TD-TC-009919.json<br>TC-009920 → TD-TC-009920.json<br>TC-009921 → TD-TC-009921.json<br>TC-009922 → TD-TC-009922.json<br>TC-009923 → TD-TC-009923.json<br>TC-009924 → TD-TC-009924.json<br>TC-009926 → TD-TC-009926.json<br>TC-009927 → TD-TC-009927.json<br>TC-009928 → TD-TC-009928.json<br>TC-009930 → TD-TC-009930.json<br>TC-009931 → TD-TC-009931.json<br>TC-009932 → TD-TC-009932.json<br>TC-009933 → TD-TC-009933.json<br>TC-009934 → TD-TC-009934.json<br>TC-009935 → TD-TC-009935.json<br>TC-009936 → TD-TC-009936.json<br>TC-009941 → TD-TC-009941.json<br>TC-009942 → TD-TC-009942.json<br>TC-009943 → TD-TC-009943.json<br>TC-009946 → TD-TC-009946.json<br>TC-009947 → TD-TC-009947.json<br>TC-009948 → TD-TC-009948.json<br>TC-009951 → TD-TC-009951.json<br>TC-009952 → TD-TC-009952.json<br>TC-009953 → TD-TC-009953.json<br>TC-009956 → TD-TC-009956.json<br>TC-009957 → TD-TC-009957.json<br>TC-009958 → TD-TC-009958.json<br>TC-009963 → TD-TC-009963.json<br>TC-009964 → TD-TC-009964.json<br>TC-009965 → TD-TC-009965.json<br>TC-009998 → TD-TC-009998.json<br>TC-009999 → TD-TC-009999.json<br>TC-010000 → TD-TC-010000.json<br>TC-010001 → TD-TC-010001.json<br>TC-010002 → TD-TC-010002.json<br>TC-010007 → TD-TC-010007.json<br>TC-010008 → TD-TC-010008.json<br>TC-010009 → TD-TC-010009.json<br>TC-010010 → TD-TC-010010.json<br>TC-010011 → TD-TC-010011.json<br>TC-010012 → TD-TC-010012.json<br>TC-010013 → TD-TC-010013.json<br>TC-010014 → TD-TC-010014.json<br>TC-010015 → TD-TC-010015.json<br>TC-010016 → TD-TC-010016.json<br>TC-010017 → TD-TC-010017.json<br>TC-010018 → TD-TC-010018.json<br>TC-010019 → TD-TC-010019.json<br>TC-010021 → TD-TC-010021.json<br>TC-010022 → TD-TC-010022.json<br>TC-010023 → TD-TC-010023.json<br>TC-010024 → TD-TC-010024.json<br>TC-010026 → TD-TC-010026.json<br>TC-010027 → TD-TC-010027.json<br>TC-010028 → TD-TC-010028.json<br>TC-010032 → TD-TC-010032.json<br>TC-010033 → TD-TC-010033.json<br>TC-010034 → TD-TC-010034.json<br>TC-010035 → TD-TC-010035.json<br>TC-010036 → TD-TC-010036.json<br>TC-010041 → TD-TC-010041.json<br>TC-010042 → TD-TC-010042.json<br>TC-010043 → TD-TC-010043.json<br>TC-010044 → TD-TC-010044.json<br>TC-010045 → TD-TC-010045.json<br>TC-010046 → TD-TC-010046.json<br>TC-010047 → TD-TC-010047.json<br>TC-010048 → TD-TC-010048.json<br>TC-010049 → TD-TC-010049.json<br>TC-010050 → TD-TC-010050.json<br>TC-010051 → TD-TC-010051.json<br>TC-010052 → TD-TC-010052.json<br>TC-010053 → TD-TC-010053.json<br>TC-010054 → TD-TC-010054.json<br>TC-010055 → TD-TC-010055.json<br>TC-010056 → TD-TC-010056.json<br>TC-010057 → TD-TC-010057.json<br>TC-010085 → TD-TC-010085.json<br>TC-010086 → TD-TC-010086.json<br>TC-010087 → TD-TC-010087.json<br>TC-010088 → TD-TC-010088.json<br>TC-010092 → TD-TC-010092.json<br>TC-010093 → TD-TC-010093.json<br>TC-010094 → TD-TC-010094.json<br>TC-010095 → TD-TC-010095.json<br>TC-010096 → TD-TC-010096.json<br>TC-010097 → TD-TC-010097.json<br>TC-010098 → TD-TC-010098.json<br>TC-010099 → TD-TC-010099.json<br>TC-010100 → TD-TC-010100.json<br>TC-010101 → TD-TC-010101.json<br>TC-010103 → TD-TC-010103.json<br>TC-010104 → TD-TC-010104.json<br>TC-010105 → TD-TC-010105.json<br>TC-010107 → TD-TC-010107.json<br>TC-010108 → TD-TC-010108.json<br>TC-010109 → TD-TC-010109.json<br>TC-010110 → TD-TC-010110.json<br>TC-010111 → TD-TC-010111.json<br>TC-010112 → TD-TC-010112.json<br>TC-010113 → TD-TC-010113.json<br>TC-010114 → TD-TC-010114.json<br>TC-010117 → TD-TC-010117.json<br>TC-010118 → TD-TC-010118.json<br>TC-010119 → TD-TC-010119.json<br>TC-010120 → TD-TC-010120.json<br>TC-010121 → TD-TC-010121.json<br>TC-010122 → TD-TC-010122.json<br>TC-010123 → TD-TC-010123.json<br>TC-010124 → TD-TC-010124.json<br>TC-010126 → TD-TC-010126.json<br>TC-010127 → TD-TC-010127.json<br>TC-010128 → TD-TC-010128.json<br>TC-010129 → TD-TC-010129.json<br>TC-010131 → TD-TC-010131.json<br>TC-010132 → TD-TC-010132.json<br>TC-010133 → TD-TC-010133.json<br>TC-010134 → TD-TC-010134.json<br>TC-010149 → TD-TC-010149.json<br>TC-010150 → TD-TC-010150.json<br>TC-010151 → TD-TC-010151.json<br>TC-010153 → TD-TC-010153.json<br>TC-010154 → TD-TC-010154.json<br>TC-010155 → TD-TC-010155.json<br>TC-010156 → TD-TC-010156.json<br>TC-010160 → TD-TC-010160.json<br>TC-010161 → TD-TC-010161.json<br>TC-010162 → TD-TC-010162.json<br>TC-010163 → TD-TC-010163.json<br>TC-010164 → TD-TC-010164.json<br>TC-010166 → TD-TC-010166.json<br>TC-010167 → TD-TC-010167.json<br>TC-010168 → TD-TC-010168.json<br>TC-010169 → TD-TC-010169.json<br>TC-010174 → TD-TC-010174.json<br>TC-010175 → TD-TC-010175.json<br>TC-010176 → TD-TC-010176.json<br>TC-010177 → TD-TC-010177.json<br>TC-010238 → TD-TC-010238.json<br>TC-010239 → TD-TC-010239.json<br>TC-010240 → TD-TC-010240.json<br>TC-010241 → TD-TC-010241.json<br>TC-010242 → TD-TC-010242.json<br>TC-010247 → TD-TC-010247.json<br>TC-010248 → TD-TC-010248.json<br>TC-010249 → TD-TC-010249.json<br>TC-010250 → TD-TC-010250.json<br>TC-010251 → TD-TC-010251.json<br>TC-010252 → TD-TC-010252.json<br>TC-010253 → TD-TC-010253.json<br>TC-010254 → TD-TC-010254.json<br>TC-010255 → TD-TC-010255.json<br>TC-010256 → TD-TC-010256.json<br>TC-010257 → TD-TC-010257.json<br>TC-010258 → TD-TC-010258.json<br>TC-010259 → TD-TC-010259.json<br>TC-010261 → TD-TC-010261.json<br>TC-010262 → TD-TC-010262.json<br>TC-010263 → TD-TC-010263.json<br>TC-010264 → TD-TC-010264.json<br>TC-010266 → TD-TC-010266.json<br>TC-010267 → TD-TC-010267.json<br>TC-010268 → TD-TC-010268.json<br>TC-010269 → TD-TC-010269.json<br>TC-010271 → TD-TC-010271.json<br>TC-010272 → TD-TC-010272.json<br>TC-010273 → TD-TC-010273.json<br>TC-010274 → TD-TC-010274.json<br>TC-010275 → TD-TC-010275.json<br>TC-010280 → TD-TC-010280.json<br>TC-010281 → TD-TC-010281.json<br>TC-010282 → TD-TC-010282.json<br>TC-010283 → TD-TC-010283.json<br>TC-010284 → TD-TC-010284.json<br>TC-010285 → TD-TC-010285.json<br>TC-010286 → TD-TC-010286.json<br>TC-010287 → TD-TC-010287.json<br>TC-010288 → TD-TC-010288.json<br>TC-010289 → TD-TC-010289.json<br>TC-010290 → TD-TC-010290.json<br>TC-010291 → TD-TC-010291.json<br>TC-010292 → TD-TC-010292.json<br>TC-010293 → TD-TC-010293.json<br>TC-010294 → TD-TC-010294.json<br>TC-010295 → TD-TC-010295.json<br>TC-010296 → TD-TC-010296.json<br>TC-010298 → TD-TC-010298.json<br>TC-010299 → TD-TC-010299.json<br>TC-010300 → TD-TC-010300.json<br>TC-010301 → TD-TC-010301.json<br>TC-010303 → TD-TC-010303.json<br>TC-010304 → TD-TC-010304.json<br>TC-010305 → TD-TC-010305.json<br>TC-010306 → TD-TC-010306.json<br>TC-010308 → TD-TC-010308.json<br>TC-010309 → TD-TC-010309.json<br>TC-010310 → TD-TC-010310.json<br>TC-010311 → TD-TC-010311.json<br>TC-010312 → TD-TC-010312.json<br>TC-010313 → TD-TC-010313.json<br>TC-010314 → TD-TC-010314.json<br>TC-010315 → TD-TC-010315.json<br>TC-010316 → TD-TC-010316.json<br>TC-010317 → TD-TC-010317.json<br>TC-010318 → TD-TC-010318.json<br>TC-010319 → TD-TC-010319.json<br>TC-010320 → TD-TC-010320.json<br>TC-010321 → TD-TC-010321.json<br>TC-010322 → TD-TC-010322.json<br>TC-010323 → TD-TC-010323.json<br>TC-010324 → TD-TC-010324.json<br>TC-010325 → TD-TC-010325.json<br>TC-010326 → TD-TC-010326.json<br>TC-010327 → TD-TC-010327.json<br>TC-010329 → TD-TC-010329.json<br>TC-010330 → TD-TC-010330.json<br>TC-010331 → TD-TC-010331.json<br>TC-010332 → TD-TC-010332.json<br>TC-010334 → TD-TC-010334.json<br>TC-010335 → TD-TC-010335.json<br>TC-010336 → TD-TC-010336.json<br>TC-010337 → TD-TC-010337.json<br>TC-010338 → TD-TC-010338.json<br>TC-010339 → TD-TC-010339.json<br>TC-010340 → TD-TC-010340.json<br>TC-010341 → TD-TC-010341.json<br>TC-010342 → TD-TC-010342.json<br>TC-010343 → TD-TC-010343.json<br>TC-010344 → TD-TC-010344.json<br>TC-010345 → TD-TC-010345.json<br>TC-010346 → TD-TC-010346.json<br>TC-010347 → TD-TC-010347.json<br>TC-010349 → TD-TC-010349.json<br>TC-010350 → TD-TC-010350.json<br>TC-010351 → TD-TC-010351.json<br>TC-010352 → TD-TC-010352.json<br>TC-010461 → TD-TC-010461.json<br>TC-010462 → TD-TC-010462.json<br>TC-010463 → TD-TC-010463.json<br>TC-010464 → TD-TC-010464.json<br>TC-010465 → TD-TC-010465.json<br>TC-010472 → TD-TC-010472.json<br>TC-010473 → TD-TC-010473.json<br>TC-010474 → TD-TC-010474.json<br>TC-010475 → TD-TC-010475.json<br>TC-010476 → TD-TC-010476.json<br>TC-010488 → TD-TC-010488.json<br>TC-010489 → TD-TC-010489.json<br>TC-010490 → TD-TC-010490.json<br>TC-010491 → TD-TC-010491.json<br>TC-010492 → TD-TC-010492.json<br>TC-010493 → TD-TC-010493.json<br>TC-010494 → TD-TC-010494.json<br>TC-010497 → TD-TC-010497.json<br>TC-010498 → TD-TC-010498.json<br>TC-010499 → TD-TC-010499.json<br>TC-010500 → TD-TC-010500.json<br>TC-010507 → TD-TC-010507.json<br>TC-010508 → TD-TC-010508.json<br>TC-010509 → TD-TC-010509.json<br>TC-010510 → TD-TC-010510.json<br>TC-010511 → TD-TC-010511.json<br>TC-010512 → TD-TC-010512.json<br>TC-010513 → TD-TC-010513.json<br>TC-010522 → TD-TC-010522.json<br>TC-010523 → TD-TC-010523.json<br>TC-010524 → TD-TC-010524.json<br>TC-010525 → TD-TC-010525.json<br>TC-010528 → TD-TC-010528.json<br>TC-010531 → TD-TC-010531.json<br>TC-010534 → TD-TC-010534.json<br>TC-010535 → TD-TC-010535.json<br>TC-010536 → TD-TC-010536.json<br>TC-010537 → TD-TC-010537.json<br>TC-010540 → TD-TC-010540.json<br>TC-010541 → TD-TC-010541.json<br>TC-010542 → TD-TC-010542.json<br>TC-010543 → TD-TC-010543.json<br>TC-052445 → TD-TC-052445.json<br>TC-052446 → TD-TC-052446.json<br>TC-052447 → TD-TC-052447.json<br>TC-052448 → TD-TC-052448.json<br>TC-052449 → TD-TC-052449.json<br>TC-052450 → TD-TC-052450.json<br>TC-052451 → TD-TC-052451.json<br>TC-052452 → TD-TC-052452.json<br>TC-052453 → TD-TC-052453.json<br>TC-052454 → TD-TC-052454.json<br>TC-052455 → TD-TC-052455.json<br>TC-052456 → TD-TC-052456.json<br>TC-052457 → TD-TC-052457.json<br>TC-052458 → TD-TC-052458.json<br>TC-052459 → TD-TC-052459.json<br>TC-052460 → TD-TC-052460.json<br>TC-052461 → TD-TC-052461.json<br>TC-052462 → TD-TC-052462.json<br>TC-052463 → TD-TC-052463.json<br>TC-052464 → TD-TC-052464.json<br>TC-052465 → TD-TC-052465.json<br>TC-052466 → TD-TC-052466.json<br>TC-052467 → TD-TC-052467.json<br>TC-052468 → TD-TC-052468.json<br>TC-052469 → TD-TC-052469.json<br>TC-052473 → TD-TC-052473.json<br>TC-052474 → TD-TC-052474.json<br>TC-052475 → TD-TC-052475.json<br>TC-052479 → TD-TC-052479.json<br>TC-052480 → TD-TC-052480.json<br>TC-052481 → TD-TC-052481.json<br>TC-052484 → TD-TC-052484.json<br>TC-052485 → TD-TC-052485.json<br>TC-052486 → TD-TC-052486.json<br>TC-052491 → TD-TC-052491.json<br>TC-052492 → TD-TC-052492.json<br>TC-052493 → TD-TC-052493.json<br>TC-052497 → TD-TC-052497.json<br>TC-052498 → TD-TC-052498.json<br>TC-052499 → TD-TC-052499.json<br>TC-052500 → TD-TC-052500.json<br>TC-052505 → TD-TC-052505.json<br>TC-052506 → TD-TC-052506.json<br>TC-052507 → TD-TC-052507.json<br>TC-052509 → TD-TC-052509.json<br>TC-052510 → TD-TC-052510.json<br>TC-052511 → TD-TC-052511.json<br>TC-052512 → TD-TC-052512.json<br>TC-052513 → TD-TC-052513.json<br>TC-052514 → TD-TC-052514.json<br>TC-052515 → TD-TC-052515.json<br>TC-052516 → TD-TC-052516.json<br>… and 235 more (full list in `Defects_in_the_run.csv`)

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.408 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.408 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "Segment Type: N max 3, fixed 105" for p.408. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Data element defect 31](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p31>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009826** (BRDE_TS6_TC58)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Segment Type differs from its fixed value '105'"*<br>**Goal:** Segment Type differs from its fixed value '105'<br>**File:** `TD-TC-009826.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 106). ✅ (declared count matches the blocks present)<br><br>**Step 2: Totals Data Segment (Segment 106), Length `084`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`4C7QT1BE`**<br>• **Software Version** = **`6XSCQHWT`**<br>• **Firmware Version** = **`W6T6RW0B`**<br>• **Sequence Number** = **`098261`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br><br>**The question.** The test case quotes "Segment Type: N max 3, fixed 105" for p.408. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[0]` = `p.408: "Segment Type: N max 3, fixed 105"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 1](<../../../../30_11_11_full_run/data_element_validation/test_cases/test_cases.jsonl#L1>)) → `spec_basis[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

45

</td>
<td align="left" valign="top">

**40 TCs** (Data element)<br>TC-009836 → TD-TC-009836.json<br>TC-010059 → TD-TC-010059.json<br>TC-010060 → TD-TC-010060.json<br>TC-010061 → TD-TC-010061.json<br>TC-010062 → TD-TC-010062.json<br>TC-010064 → TD-TC-010064.json<br>TC-010065 → TD-TC-010065.json<br>TC-010066 → TD-TC-010066.json<br>TC-010067 → TD-TC-010067.json<br>TC-010069 → TD-TC-010069.json<br>TC-010070 → TD-TC-010070.json<br>TC-010071 → TD-TC-010071.json<br>TC-010072 → TD-TC-010072.json<br>TC-010073 → TD-TC-010073.json<br>TC-010075 → TD-TC-010075.json<br>TC-010076 → TD-TC-010076.json<br>TC-010077 → TD-TC-010077.json<br>TC-010078 → TD-TC-010078.json<br>TC-010080 → TD-TC-010080.json<br>TC-010081 → TD-TC-010081.json<br>TC-010082 → TD-TC-010082.json<br>TC-010083 → TD-TC-010083.json<br>TC-010102 → TD-TC-010102.json<br>TC-010139 → TD-TC-010139.json<br>TC-010140 → TD-TC-010140.json<br>TC-010141 → TD-TC-010141.json<br>TC-010142 → TD-TC-010142.json<br>TC-010144 → TD-TC-010144.json<br>TC-010145 → TD-TC-010145.json<br>TC-010146 → TD-TC-010146.json<br>TC-010147 → TD-TC-010147.json<br>TC-010477 → TD-TC-010477.json<br>TC-010478 → TD-TC-010478.json<br>TC-010479 → TD-TC-010479.json<br>TC-010480 → TD-TC-010480.json<br>TC-010481 → TD-TC-010481.json<br>TC-010495 → TD-TC-010495.json<br>TC-010496 → TD-TC-010496.json<br>TC-052570 → TD-TC-052570.json<br>TC-052625 → TD-TC-052625.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.400 is not in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-01`

</td>
<td align="left" valign="top">

**The quote cited for p.400 is not in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "Prompt Code: AN max 4, fixed 990" for p.400. Not found in ATL105.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Data element defect 32](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p32>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009836** (BRDE_TS6_TC57)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Prompt Code differs from its fixed value '990'"*<br>**Goal:** Prompt Code differs from its fixed value '990'<br>**File:** `TD-TC-009836.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br><br>**Step 2: Totals Data Segment (Segment 105), Length `084`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`991`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`4C7QT1BE`**<br>• **Software Version** = **`6XSCQHWT`**<br>• **Firmware Version** = **`W6T6RW0B`**<br>• **Sequence Number** = **`098361`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br><br>**The question.** The test case quotes "Prompt Code: AN max 4, fixed 990" for p.400. Not found in ATL105. ⚠️<br>• **Actual** = `spec_basis[0]` = `p.400: "Prompt Code: AN max 4, fixed 990"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 11](<../../../../30_11_11_full_run/data_element_validation/test_cases/test_cases.jsonl#L11>)) → `spec_basis[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

46

</td>
<td align="left" valign="top">

**35 TCs** (Data element)<br>TC-010449 → TD-TC-010449.json<br>TC-010450 → TD-TC-010450.json<br>TC-010453 → TD-TC-010453.json<br>TC-010455 → TD-TC-010455.json<br>TC-010456 → TD-TC-010456.json<br>TC-010459 → TD-TC-010459.json<br>TC-010466 → TD-TC-010466.json<br>TC-010467 → TD-TC-010467.json<br>TC-010470 → TD-TC-010470.json<br>TC-010482 → TD-TC-010482.json<br>TC-010483 → TD-TC-010483.json<br>TC-010486 → TD-TC-010486.json<br>TC-010501 → TD-TC-010501.json<br>TC-010502 → TD-TC-010502.json<br>TC-010505 → TD-TC-010505.json<br>TC-010514 → TD-TC-010514.json<br>TC-010518 → TD-TC-010518.json<br>TC-010520 → TD-TC-010520.json<br>TC-010526 → TD-TC-010526.json<br>TC-010529 → TD-TC-010529.json<br>TC-010532 → TD-TC-010532.json<br>TC-010538 → TD-TC-010538.json<br>TC-010544 → TD-TC-010544.json<br>TC-052711 → TD-TC-052711.json<br>TC-052712 → TD-TC-052712.json<br>TC-052721 → TD-TC-052721.json<br>TC-052759 → TD-TC-052759.json<br>TC-052760 → TD-TC-052760.json<br>TC-052764 → TD-TC-052764.json<br>TC-052778 → TD-TC-052778.json<br>TC-052779 → TD-TC-052779.json<br>TC-052785 → TD-TC-052785.json<br>TC-052798 → TD-TC-052798.json<br>TC-052799 → TD-TC-052799.json<br>TC-052806 → TD-TC-052806.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The citation of the rule gives no ATL105 page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-01`

</td>
<td align="left" valign="top">

**The citation of the rule gives no ATL105 page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The spec_basis entry quotes "minimal" with page = null, so it cannot be traced to ATL105. The text is a summary of the element's attributes, not an ATL105 sentence.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite the Chapter 13 page of the element and quote its ATL105 text word for word.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Data element defect 33](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p33>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010449** (BRDE_TS34_TC2)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Totals Request – Message structure: Minimal field-inclusion profile request is accepted"*<br>**Goal:** Minimal field-inclusion profile request is accepted<br>**File:** `TD-TC-010449.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br><br>**Step 2: Totals Data Segment (Segment 105), Length `081`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`4C7QT1BE`**<br>• **Software Version** = **`6XSCQHWT`**<br>• **Firmware Version** = **`W6T6RW0B`**<br>• **Sequence Number** = **`104491`**<br>• **Grand Total** = **`00000000`**<br><br>**The question.** The spec_basis entry quotes "minimal" with page = null, so it cannot be traced to ATL105. The text is a summary of the element's attributes, not an ATL105 sentence. ⚠️<br>• **Actual** = `spec_basis[0]` = `p.None: "minimal"` ⚠️<br>• **Expected** = Cite the Chapter 13 page of the element and quote its ATL105 text word for word.<br><br>**Corrected version.** Cite the Chapter 13 page of the element and quote its ATL105 text word for word.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 443](<../../../../30_11_11_full_run/data_element_validation/test_cases/test_cases.jsonl#L443>)) → `spec_basis[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

47

</td>
<td align="left" valign="top">

**34 TCs** (Data element)<br>TC-010452 → TD-TC-010452.json<br>TC-010454 → TD-TC-010454.json<br>TC-010458 → TD-TC-010458.json<br>TC-010460 → TD-TC-010460.json<br>TC-010484 → TD-TC-010484.json<br>TC-010485 → TD-TC-010485.json<br>TC-010487 → TD-TC-010487.json<br>TC-010503 → TD-TC-010503.json<br>TC-010504 → TD-TC-010504.json<br>TC-010506 → TD-TC-010506.json<br>TC-010516 → TD-TC-010516.json<br>TC-010517 → TD-TC-010517.json<br>TC-010519 → TD-TC-010519.json<br>TC-052713 → TD-TC-052713.json<br>TC-052715 → TD-TC-052715.json<br>TC-052717 → TD-TC-052717.json<br>TC-052718 → TD-TC-052718.json<br>TC-052719 → TD-TC-052719.json<br>TC-052720 → TD-TC-052720.json<br>TC-052722 → TD-TC-052722.json<br>TC-052761 → TD-TC-052761.json<br>TC-052763 → TD-TC-052763.json<br>TC-052765 → TD-TC-052765.json<br>TC-052780 → TD-TC-052780.json<br>TC-052782 → TD-TC-052782.json<br>TC-052783 → TD-TC-052783.json<br>TC-052784 → TD-TC-052784.json<br>TC-052786 → TD-TC-052786.json<br>TC-052800 → TD-TC-052800.json<br>TC-052802 → TD-TC-052802.json<br>TC-052803 → TD-TC-052803.json<br>TC-052804 → TD-TC-052804.json<br>TC-052805 → TD-TC-052805.json<br>TC-052807 → TD-TC-052807.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The citation of p.179 has no quoted text (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-01`

</td>
<td align="left" valign="top">

**The citation of p.179 has no quoted text (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The spec_basis entry gives a rule id and a page but no ATL105 text, so the basis cannot be checked word for word.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Add the ATL105 sentence the rule is based on.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Data element defect 34](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p34>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010452** (BRDE_TS34_TC5)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Totals Request – Message structure: Segment Type of 105 set to 110"*<br>**Goal:** Segment Type of 105 set to 110<br>**File:** `TD-TC-010452.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 110). ✅ (declared count matches the blocks present)<br><br>**Step 2: Totals Data Segment (Segment 110), Length `084`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`4C7QT1BE`**<br>• **Software Version** = **`6XSCQHWT`**<br>• **Firmware Version** = **`W6T6RW0B`**<br>• **Sequence Number** = **`104521`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br><br>**The question.** The spec_basis entry gives a rule id and a page but no ATL105 text, so the basis cannot be checked word for word. ⚠️<br>• **Actual** = `spec_basis` = [{"rule_id": "BR-179-3", "page": 179, "source_id": "SRC-ATL105-PDF-001", "verbatim": false}, {"rule_id": "BR-235-2", "page": 235, "source_id": "SRC-ATL105-PDF-001", "verbatim": false}] ⚠️<br>• **Expected** = Add the ATL105 sentence the rule is based on.<br><br>**Corrected version.** Add the ATL105 sentence the rule is based on.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 446](<../../../../30_11_11_full_run/data_element_validation/test_cases/test_cases.jsonl#L446>)) → `spec_basis`

</td>
</tr>
<tr>
<td align="left" valign="top">

48

</td>
<td align="left" valign="top">

**11 TCs** (Data element)<br>TC-052610 → TD-TC-052610.json<br>TC-052611 → TD-TC-052611.json<br>TC-052612 → TD-TC-052612.json<br>TC-052613 → TD-TC-052613.json<br>TC-052614 → TD-TC-052614.json<br>TC-052615 → TD-TC-052615.json<br>TC-052616 → TD-TC-052616.json<br>TC-052617 → TD-TC-052617.json<br>TC-052618 → TD-TC-052618.json<br>TC-052619 → TD-TC-052619.json<br>TC-052775 → TD-TC-052775.json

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
**Detailed report:** [Data element defect 35](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p35>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052610** (BRDE_TS10_TC2)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment: Variable Information Length one byte over its documented maximum length (3)"*<br>**Goal:** Variable Information Length one byte over its documented maximum length (3)<br>**File:** `TD-TC-052610.json`, status `pending_sme`<br><br>**Step 1: Message type.** `ECA/TeleCheck Service Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 110, 111, 113). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5533156577679835`**<br>• **Card Discretionary Block Data** = **`32032017391387099410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`526101`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Check Data Segment (Segment 110), Length `112`.**<br>• **MICR Data** = **`RCNHRTN5UWMM…`** (50 characters)<br>• **Check Type** = **`P`**<br>• **Customer Phone Number** = **`2755380162`**<br>• **Customer Last Name** = **`KLUVBQ4FHTRVC0F7TD6ARMLW`**<br>• **Check Issue Date** = **`06152025`**<br>• **Alternate MICRIND** = **`Y`**<br><br>**Step 4: Variable Information Data Segment (Segment 111), Length `027`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`0000`**, Data = **`000`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 5: ECA/ TeleCheck Data Segment Format ® (Segment 113), Length `051`.**<br>• **ECA Tele Check Clerk ID** = **`1`**<br>• **ECA Tele Check Phone Number** = **`8202518016`**<br>• **Merchant Trace ID** = **`KJYPZ9KKUAOM6RT0K0C3PXQJG`**<br><br>**The question.** The test case cites p.246 for the POS Entry Mode table (Table 005). In ATL105 2026-4, PDF p.246 (printed 12-29) does not contain it; it is on PDF p.555 (printed Appendix I-6). ⚠️<br>• **Actual** = `request → Variable Information Data Segment → Variable Information (source_page), every step` = `null` ⚠️<br>• **Expected** = Change the cited page from 246 to 555. The data values are not affected.<br><br>**Corrected version.** Change the cited page from 246 to 555. The data values are not affected.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 698](<../../../../30_11_11_full_run/data_element_validation/test_cases/test_cases.jsonl#L698>)) → `request -> Variable Information Data Segment -> Variable Information (source_page), every step`

</td>
</tr>
<tr>
<td align="left" valign="top">

49

</td>
<td align="left" valign="top">

**5 TCs** (Data element)<br>TC-009850 → TD-TC-009850.json<br>TC-009945 → TD-TC-009945.json<br>TC-009950 → TD-TC-009950.json<br>TC-009955 → TD-TC-009955.json<br>TC-010116 → TD-TC-010116.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.419 is on a different page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-02`

</td>
<td align="left" valign="top">

**The quote cited for p.419 is on a different page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "Format: MMDDYY" for p.419. Found on a different page, not the cited one (p.78, p.698).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite p.78 instead of p.419.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Data element defect 36](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p36>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009850** (BRDE_TS6_TC79)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Totals Date is not a valid MMDDYY value (impossible month / hour)"*<br>**Goal:** Totals Date is not a valid MMDDYY value (impossible month / hour)<br>**File:** `TD-TC-009850.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br><br>**Step 2: Totals Data Segment (Segment 105), Length `084`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`130126`**<br>• **Hardware Version** = **`4C7QT1BE`**<br>• **Software Version** = **`6XSCQHWT`**<br>• **Firmware Version** = **`W6T6RW0B`**<br>• **Sequence Number** = **`098501`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br><br>**The question.** The test case quotes "Format: MMDDYY" for p.419. Found on a different page, not the cited one (p.78, p.698). ⚠️<br>• **Actual** = `spec_basis[0]` = `p.419: "Format: MMDDYY"` ⚠️<br>• **Expected** = `spec_basis[0].page` = `78` instead of `419` - the quoted text itself is right.<br><br>**Corrected version.** Cite p.78 instead of p.419.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 25](<../../../../30_11_11_full_run/data_element_validation/test_cases/test_cases.jsonl#L25>)) → `spec_basis[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

50

</td>
<td align="left" valign="top">

**3 TCs** (Data element)<br>TC-052470 → TD-TC-052470.json<br>TC-052471 → TD-TC-052471.json<br>TC-052472 → TD-TC-052472.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.401 is on the neighbouring page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-02`

</td>
<td align="left" valign="top">

**The quote cited for p.401 is on the neighbouring page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "Valid Codes/Values: 1-99" for p.401. Found on a neighbouring page, not the cited one (p.402).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite p.402 instead of p.401.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Data element defect 37](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p37>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052470** (BRDE_TS1_TC69)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Pump/Lane Number one below its documented range (1-99)"*<br>**Goal:** Pump/Lane Number one below its documented range (1-99)<br>**File:** `TD-TC-052470.json`, status `pending_sme`<br><br>**Step 1: Message type.** `ECA/TeleCheck Service Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 110, 111, 113). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `090`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5564634189917605`**<br>• **Card Discretionary Block Data** = **`32052016231937072610`**<br>• **Pump Lane Number** = **`00`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`524701`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Check Data Segment (Segment 110), Length `112`.**<br>• **MICR Data** = **`RCNHRTN5UWMM…`** (50 characters)<br>• **Check Type** = **`P`**<br>• **Customer Phone Number** = **`2755380162`**<br>• **Customer Last Name** = **`KLUVBQ4FHTRVC0F7TD6ARMLW`**<br>• **Check Issue Date** = **`06152025`**<br>• **Alternate MICRIND** = **`Y`**<br><br>**Step 4: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`911`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 5: ECA/ TeleCheck Data Segment Format ® (Segment 113), Length `051`.**<br>• **ECA Tele Check Clerk ID** = **`1`**<br>• **ECA Tele Check Phone Number** = **`8202518016`**<br>• **Merchant Trace ID** = **`KJYPZ9KKUAOM6RT0K0C3PXQJG`**<br><br>**The question.** The test case quotes "Valid Codes/Values: 1-99" for p.401. Found on a neighbouring page, not the cited one (p.402). ⚠️<br>• **Actual** = `spec_basis[0]` = `p.401: "Valid Codes/Values: 1-99"` ⚠️<br>• **Expected** = Cite p.402 instead of p.401.<br><br>**Corrected version.** Cite p.402 instead of p.401.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 558](<../../../../30_11_11_full_run/data_element_validation/test_cases/test_cases.jsonl#L558>)) → `spec_basis[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

51

</td>
<td align="left" valign="top">

**22 TCs** (Terminal / host)<br>TC-053004 → TD-TC-053004.json<br>TC-053005 → TD-TC-053005.json<br>TC-053007 → TD-TC-053007.step1.totals.json, TD-TC-053007.step2.totals.json<br>TC-053008 → TD-TC-053008.json<br>TC-053010 → TD-TC-053010.json<br>TC-053011 → TD-TC-053011.json<br>TC-053012 → TD-TC-053012.json<br>TC-053013 → TD-TC-053013.json<br>TC-053018 → TD-TC-053018.json<br>TC-053019 → TD-TC-053019.json<br>TC-053020 → TD-TC-053020.json<br>TC-053021 → TD-TC-053021.json<br>TC-053022 → TD-TC-053022.json<br>TC-053028 → TD-TC-053028.json<br>TC-053030 → TD-TC-053030.json<br>TC-053033 → TD-TC-053033.json<br>TC-053034 → TD-TC-053034.json<br>TC-053035 → TD-TC-053035.json<br>TC-053036 → TD-TC-053036.json<br>TC-053037 → TD-TC-053037.json<br>TC-053038 → TD-TC-053038.json<br>TC-053039 → TD-TC-053039.step1.purchase.json, TD-TC-053039.step2.table-load.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 7 = see Element 83; C = see Element 83; E = see Element 83; M = see Element 83; V = see Element 83 for the totals step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-053003.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Terminal / host defect 3](<../../../../30_11_11_full_run_output/_shared_parts/Terminal_Host_Operations/Terminal_Host_Operations_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-053004** (BROP_TS2_TC8)<br>**Name:** *"BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Totals Request: Totals for a date before the third most recent date with activity → declined"*<br>**Goal:** Totals for a date before the third most recent date with activity → declined<br>**File:** `TD-TC-053004.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br><br>**Step 2: Totals Data Segment (Segment 105), Length `084`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`BMHEKHGY`**<br>• **Software Version** = **`SVSFPL00`**<br>• **Firmware Version** = **`24XX6US1`**<br>• **Sequence Number** = **`530041`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br><br>**The question.** The test case accepts any of 7 = see Element 83; C = see Element 83; E = see Element 83; M = see Element 83; V = see Element 83 for the totals step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 1)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 164](<../../../../30_11_11_full_run/terminal_and_host_operations/test_cases/test_cases.jsonl#L164>)) → `expected_response.response_code (step 1)`

</td>
</tr>
<tr>
<td align="left" valign="top">

52

</td>
<td align="left" valign="top">

**11 TCs** (Terminal / host)<br>TC-052846 → no test data file<br>TC-052859 → no test data file<br>TC-052872 → no test data file<br>TC-052877 → no test data file<br>TC-052896 → no test data file<br>TC-052899 → no test data file<br>TC-052908 → no test data file<br>TC-052919 → no test data file<br>TC-052948 → no test data file<br>TC-052986 → no test data file<br>TC-052989 → no test data file

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)<br>`Q-03`

</td>
<td align="left" valign="top">

**ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context.**<br><br>**What the checker reports:** The test case quotes "Host 5 66 Pause 1 C Indicates that the device should pause Indicator approximately one second before proceeding." for p.330. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Terminal / host defect 4](<../../../../30_11_11_full_run_output/_shared_parts/Terminal_Host_Operations/Terminal_Host_Operations_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052846** (BROP_TS1_TC12)<br>**Name:** *"BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Soft constraint: Device behaviour - Pause Indicator - ATL105"*<br>**Goal:** Soft constraint: Device behaviour - Pause Indicator - ATL105<br>**File:** no test data file, status `pending_sme`<br><br><br><br>**The question.** The test case quotes "Host 5 66 Pause 1 C Indicates that the device should pause Indicator approximately one second before proceeding." for p.330. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[0]` = p.330: "Host 5 66 Pause 1 C Indicates that the device should pause Indicator approximately one second before proceeding." ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 6](<../../../../30_11_11_full_run/terminal_and_host_operations/test_cases/test_cases.jsonl#L6>)) → `spec_basis[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

53

</td>
<td align="left" valign="top">

Data element

</td>
<td align="left" valign="top">

**Coverage limitation**<br>(field-level checks not available)

</td>
<td align="left" valign="top">

**Some request layouts have not been checked field by field.**<br><br>445 of the 928 test cases of this part send request types the validator has no trained ATL105 rules for: Totals with Proprietary Data Load Request (110), Proprietary Data Load Request (76), Electronic Mail Request (67), CA Public Key File Load Request (53), TransArmor Key Load Request (45), Moneris Key Load Request (27), Software Load Request (25), Table Load Request (25), Date and Time Load Request (8), Phone Load Request (8), Communications Test Request (1). For these only the test case level was checked (status, expected response, citations, identical requests); their test data must be reviewed against their Chapter 11 / 12 layouts by hand.<br><br>**Action:** manually review those request layouts or add trained validation rules. This is a validator coverage limitation, not proof that the test scenarios are missing.

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** field-level validation coverage<br><br>**Step 1: Is field-level validation available?** The technical report lists the request types and counts. ⚠️<br><br>**Step 2: What was checked.** Test-case-level checks only for these request types.<br><br>**Step 3: What is missing.** Validate their actual request fields against the Chapter 11 / 12 message layouts.<br><br>**Step 4: Action.** [Read the recorded validation scope](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

54

</td>
<td align="left" valign="top">

Terminal / host

</td>
<td align="left" valign="top">

**Coverage limitation**<br>(field-level checks not available)

</td>
<td align="left" valign="top">

**Some request layouts have not been checked field by field.**<br><br>32 of the 199 test cases of this part send request types the validator has no trained ATL105 rules for: Proprietary Data Load Request (10), Electronic Mail Request (8), Table Load Request (3), Totals with Proprietary Data Load Request (2), TransArmor Key Load Request (2), CA Public Key File Load Request (2), Communications Test Request (1), Phone Load Request (1), Date and Time Load Request (1), Software Load Request (1), Moneris Key Load Request (1). For these only the test case level was checked (status, expected response, citations, identical requests); their test data must be reviewed against their Chapter 11 / 12 layouts by hand.<br><br>**Action:** manually review those request layouts or add trained validation rules. This is a validator coverage limitation, not proof that the test scenarios are missing.

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** field-level validation coverage<br><br>**Step 1: Is field-level validation available?** The technical report lists the request types and counts. ⚠️<br><br>**Step 2: What was checked.** Test-case-level checks only for these request types.<br><br>**Step 3: What is missing.** Validate their actual request fields against the Chapter 11 / 12 message layouts.<br><br>**Step 4: Action.** [Read the recorded validation scope](<../../../../30_11_11_full_run_output/_shared_parts/Terminal_Host_Operations/Terminal_Host_Operations_Defect_Sheet.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

55

</td>
<td align="left" valign="top">

**Main**<br>`TC-008873`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 082.**<br><br>Worklist main A5 (30-11): Opened TD-TC-008873.json and its sidecar: Table 082 = 0318 is declared awaiting_client_value. A single original request with a provisional value cannot show terminal-wide uniqueness or retention across the series (same as the 27-11 decision).<br><br>**Action:** Unique TTN per open original IA; retained across its series<br><br>**Recorded review:** `3c9362a8`; **NEEDS_SME**; confidence `medium`; rules read: VARINFO-RULE-196<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/mastercard_credit/MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-008873** (BR3_TS1_TC24)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-008873.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 082`<br><br>**Step 2: What the test data sends / setup.** `0318; awaiting_client_value` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A5 (30-11): Opened TD-TC-008873.json and its sidecar: Table 082 = 0318 is declared awaiting_client_value. A single original request with a provisional value cannot show terminal-wide uniqueness or retention across the series (same as the 27-11 decision). ⚠️<br><br>**Step 4: Action.** Unique TTN per open original IA; retained across its series

</td>
</tr>
<tr>
<td align="left" valign="top">

56

</td>
<td align="left" valign="top">

**Main**<br>`TC-008893`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/18; response K-034.**<br><br>Worklist main A7 (30-11): Opened TD-TC-008893.json and its sidecar: Table 049 carries only sub-table 07. The rule is about returned response data; no Segment 112 response is in the run, so it cannot be certified from the request.<br><br>**Action:** Check returned Table 034 against its request gate<br><br>**Recorded review:** `60737bd0`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/mastercard_credit/MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-008893** (BR3_TS1_TC44)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved"*<br>**Goal:** Response / oracle check: Purchase/Capture sending Merchant Supplementary Data → Merchant Advice Code returned<br>**File:** `TD-TC-008893.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Request I-049/18; response K-034`<br><br>**Step 2: What the test data sends / setup.** `I-049=071Y; sub-table 18 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): Opened TD-TC-008893.json and its sidecar: Table 049 carries only sub-table 07. The rule is about returned response data; no Segment 112 response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Check returned Table 034 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

57

</td>
<td align="left" valign="top">

**Main**<br>`TC-008893`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/22; response K-038.**<br><br>Worklist main A8 (30-11): Opened TD-TC-008893.json and its sidecar: no I-049/22 in the request and no captured response; returned-table presence and format cannot be certified from a request.<br><br>**Action:** Check returned Table 038 against its request gate<br><br>**Recorded review:** `3b97997b`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/mastercard_credit/MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-008893** (BR3_TS1_TC44)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved"*<br>**Goal:** Response / oracle check: Purchase/Capture sending Merchant Supplementary Data → Merchant Advice Code returned<br>**File:** `TD-TC-008893.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Request I-049/22; response K-038`<br><br>**Step 2: What the test data sends / setup.** `I-049=071Y; sub-table 22 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): Opened TD-TC-008893.json and its sidecar: no I-049/22 in the request and no captured response; returned-table presence and format cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Check returned Table 038 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

58

</td>
<td align="left" valign="top">

**Main**<br>`TC-008893`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/26; response K-039.**<br><br>Worklist main A9 (30-11): Opened TD-TC-008893.json and its sidecar: no I-049/26 in the request and no captured response to check the returned table against.<br><br>**Action:** Check returned Table 039 against its request gate<br><br>**Recorded review:** `595485a3`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/mastercard_credit/MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-008893** (BR3_TS1_TC44)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved"*<br>**Goal:** Response / oracle check: Purchase/Capture sending Merchant Supplementary Data → Merchant Advice Code returned<br>**File:** `TD-TC-008893.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Request I-049/26; response K-039`<br><br>**Step 2: What the test data sends / setup.** `I-049=071Y; sub-table 26 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): Opened TD-TC-008893.json and its sidecar: no I-049/26 in the request and no captured response to check the returned table against. ⚠️<br><br>**Step 4: Action.** Check returned Table 039 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

59

</td>
<td align="left" valign="top">

**Main**<br>`TC-008893`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/27; response K-045.**<br><br>Worklist main A10 (30-11): Opened TD-TC-008893.json and its sidecar: no I-049/27 in the request and no captured response to check the returned table against.<br><br>**Action:** Check returned Table 045 against its request gate<br><br>**Recorded review:** `ddeaf5d0`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/mastercard_credit/MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-008893** (BR3_TS1_TC44)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved"*<br>**Goal:** Response / oracle check: Purchase/Capture sending Merchant Supplementary Data → Merchant Advice Code returned<br>**File:** `TD-TC-008893.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Request I-049/27; response K-045`<br><br>**Step 2: What the test data sends / setup.** `I-049=071Y; sub-table 27 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): Opened TD-TC-008893.json and its sidecar: no I-049/27 in the request and no captured response to check the returned table against. ⚠️<br><br>**Step 4: Action.** Check returned Table 045 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

60

</td>
<td align="left" valign="top">

**Main**<br>`TC-009723`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C1 (30-11): Opened TD-TC-009723.json: the intended negative is the omitted Prompt Code (PromptCode absent). Table 005 = 021 is a valid Appendix J partial-track code; the evidence does not establish that a MAGSTRIPE scenario must use 90 (same as 27-11).<br><br>**Action:** Resolve whether this scenario requires full rather than partial track data<br><br>**Recorded review:** `fbc31d79`; **NEEDS_SME**; confidence `medium`; rules read: VARINFO-RULE-013<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/mastercard_credit/MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009723** (BR3_TS175_TC1)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only Required field Prompt Code omitted → declined"*<br>**Goal:** Required field Prompt Code omitted<br>**File:** `TD-TC-009723.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 005`<br><br>**Step 2: What the test data sends / setup.** `021` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C1 (30-11): Opened TD-TC-009723.json: the intended negative is the omitted Prompt Code (PromptCode absent). Table 005 = 021 is a valid Appendix J partial-track code; the evidence does not establish that a MAGSTRIPE scenario must use 90 (same as 27-11). ⚠️<br><br>**Step 4: Action.** Resolve whether this scenario requires full rather than partial track data

</td>
</tr>
<tr>
<td align="left" valign="top">

61

</td>
<td align="left" valign="top">

**Main**<br>`TC-009723`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '='.**<br><br>Worklist main C2 (30-11): Opened the request and sidecar: entry mode 02 (partial track) with a 4-digit block. The cited rules cover track parsing and keyed expiry and do not decide the partial-track content directly.<br><br>**Action:** Resolve partial-track layout against the actual source card data<br><br>**Recorded review:** `420d2bc4`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-A-RULE-010, ELEM-A-RULE-036<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/mastercard_credit/MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009723** (BR3_TS175_TC1)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only Required field Prompt Code omitted → declined"*<br>**Goal:** Required field Prompt Code omitted<br>**File:** `TD-TC-009723.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `1030; Table 005=021` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): Opened the request and sidecar: entry mode 02 (partial track) with a 4-digit block. The cited rules cover track parsing and keyed expiry and do not decide the partial-track content directly. ⚠️<br><br>**Step 4: Action.** Resolve partial-track layout against the actual source card data

</td>
</tr>
<tr>
<td align="left" valign="top">

62

</td>
<td align="left" valign="top">

**Main**<br>`TC-009388`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C6 (30-11): Opened both legs and sidecars: step 1 is Mail/Phone Authorization Only (B), step 2 completes with Transaction Type 6; the test case's own open item says the spec does not state this completion code.<br><br>**Action:** BUYPASS-confirmed Mail/Phone completion Transaction Type<br><br>**Recorded review:** `7a7fb3b5`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/mastercard_credit/MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009388** (BR3_TS19_TC4)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Authorization Only → Mail/Phone Purchase with Sequence Number not matching the original → declined<br>**File:** `TD-TC-009388.step1.moto-auth-only.json`, `TD-TC-009388.step2.completion.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `6020` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): Opened both legs and sidecars: step 1 is Mail/Phone Authorization Only (B), step 2 completes with Transaction Type 6; the test case's own open item says the spec does not state this completion code. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed Mail/Phone completion Transaction Type

</td>
</tr>
<tr>
<td align="left" valign="top">

63

</td>
<td align="left" valign="top">

**Main**<br>`TC-008874`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): Opened the definition and both legs: the reversal step has no single asserted Response Code. Choosing one needs a verified oracle that the run does not supply.<br><br>**Action:** Resolve an operation-specific reversal response oracle<br><br>**Recorded review:** `56a238b0`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/mastercard_credit/MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-008874** (BR3_TS1_TC25)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-008874.step1.purchase.json`, `TD-TC-008874.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Step 2 expected Response Code`<br><br>**Step 2: What the test data sends / setup.** `acceptable codes 0, 2 (tier INFER)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): Opened the definition and both legs: the reversal step has no single asserted Response Code. Choosing one needs a verified oracle that the run does not supply. ⚠️<br><br>**Step 4: Action.** Resolve an operation-specific reversal response oracle

</td>
</tr>
<tr>
<td align="left" valign="top">

64

</td>
<td align="left" valign="top">

**Main**<br>`TC-009226`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C8 (30-11): Opened the EMV authorization and the completion: the completion carries the Approval Number and no Segment 130; no compendium rule in the worklist decides whether chip data is required here.<br><br>**Action:** BUYPASS-confirmed chip-data requirements for this EMV completion<br><br>**Recorded review:** `53325c33`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/mastercard_credit/MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009226** (BR3_TS11_TC23)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-009226.step1.auth-only.json`, `TD-TC-009226.step2.completion.json`, `TD-TC-009226.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Step 2 → Segment 130`<br><br>**Step 2: What the test data sends / setup.** `(absent)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): Opened the EMV authorization and the completion: the completion carries the Approval Number and no Segment 130; no compendium rule in the worklist decides whether chip data is required here. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed chip-data requirements for this EMV completion

</td>
</tr>
<tr>
<td align="left" valign="top">

65

</td>
<td align="left" valign="top">

**Main**<br>`TC-009135`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C9 (30-11): Opened TD-TC-009135.json: entry mode 10 (stored credential), not manual entry; the MMYY rule is conditional on manually keyed cards and cannot decide the COF layout.<br><br>**Action:** Clarify expiry format for MasterCard stored credentials<br><br>**Recorded review:** `f63e6337`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-A-RULE-036<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/mastercard_credit/MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009135** (BR3_TS7_TC32)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved"*<br>**Goal:** Response / oracle check: Purchase/Capture sending Merchant Supplementary Data → Merchant Advice Code returned<br>**File:** `TD-TC-009135.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0929; entry mode 10` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): Opened TD-TC-009135.json: entry mode 10 (stored credential), not manual entry; the MMYY rule is conditional on manually keyed cards and cannot decide the COF layout. ⚠️<br><br>**Step 4: Action.** Clarify expiry format for MasterCard stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

66

</td>
<td align="left" valign="top">

**Main**<br>`TC-009226`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C10 (30-11): Opened the three legs: the totals send only a CC bucket. The rule says the grand total excludes AO but does not settle whether an AO bucket remains after the authorization is completed.<br><br>**Action:** Clarify AO bucket treatment after completion<br><br>**Recorded review:** `16e59630`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-053, SEG-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/mastercard_credit/MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009226** (BR3_TS11_TC23)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-009226.step1.auth-only.json`, `TD-TC-009226.step2.completion.json`, `TD-TC-009226.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Step 3 Segment 105 → AO bucket`<br><br>**Step 2: What the test data sends / setup.** `Only CC bucket` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): Opened the three legs: the totals send only a CC bucket. The rule says the grand total excludes AO but does not settle whether an AO bucket remains after the authorization is completed. ⚠️<br><br>**Step 4: Action.** Clarify AO bucket treatment after completion

</td>
</tr>
<tr>
<td align="left" valign="top">

67

</td>
<td align="left" valign="top">

**Main**<br>`TC-009434`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C11 (30-11): Opened both legs and the sidecar: a 1500 Merchandise Return reduces the amount, but no signed representation is defined; the sidecar itself says the representation is not stated.<br><br>**Action:** BUYPASS-confirmed encoding of a negative amount after the return<br><br>**Recorded review:** `5b5f07d5`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/mastercard_credit/MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009434** (BR3_TS21_TC8)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-009434.step1.return.json`, `TD-TC-009434.step2.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 105 → totals`<br><br>**Step 2: What the test data sends / setup.** `Count 00001; amount/grand total 00000000; sidecar awaits the negative representation` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C11 (30-11): Opened both legs and the sidecar: a 1500 Merchandise Return reduces the amount, but no signed representation is defined; the sidecar itself says the representation is not stated. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed encoding of a negative amount after the return

</td>
</tr>
<tr>
<td align="left" valign="top">

68

</td>
<td align="left" valign="top">

**48 TCs** (Main)<br>TC-008868 → TD-TC-008868.step1.purchase.json, TD-TC-008868.step2.reversal.json<br>TC-008870 → TD-TC-008870.step1.purchase.json, TD-TC-008870.step2.timeout-reversal.json<br>TC-008911 → TD-TC-008911.step1.purchase.json, TD-TC-008911.step2.reversal.json<br>TC-008913 → TD-TC-008913.step1.purchase.json, TD-TC-008913.step2.timeout-reversal.json<br>TC-008954 → TD-TC-008954.step1.purchase.json, TD-TC-008954.step2.reversal.json<br>TC-008956 → TD-TC-008956.step1.purchase.json, TD-TC-008956.step2.timeout-reversal.json<br>TC-008994 → TD-TC-008994.step1.purchase.json, TD-TC-008994.step2.reversal.json<br>TC-008996 → TD-TC-008996.step1.purchase.json, TD-TC-008996.step2.timeout-reversal.json<br>TC-009033 → TD-TC-009033.step1.purchase.json, TD-TC-009033.step2.reversal.json<br>TC-009035 → TD-TC-009035.step1.purchase.json, TD-TC-009035.step2.timeout-reversal.json<br>TC-009073 → TD-TC-009073.step1.purchase.json, TD-TC-009073.step2.reversal.json<br>TC-009075 → TD-TC-009075.step1.purchase.json, TD-TC-009075.step2.timeout-reversal.json<br>TC-009113 → TD-TC-009113.step1.purchase.json, TD-TC-009113.step2.reversal.json<br>TC-009115 → TD-TC-009115.step1.purchase.json, TD-TC-009115.step2.timeout-reversal.json<br>TC-009153 → TD-TC-009153.step1.purchase.json, TD-TC-009153.step2.reversal.json<br>TC-009155 → TD-TC-009155.step1.purchase.json, TD-TC-009155.step2.timeout-reversal.json<br>TC-009181 → TD-TC-009181.step1.moto-purchase.json, TD-TC-009181.step2.moto-reversal.json<br>TC-009183 → TD-TC-009183.step1.moto-purchase.json, TD-TC-009183.step2.timeout-reversal.json<br>TC-009195 → TD-TC-009195.step1.moto-purchase.json, TD-TC-009195.step2.moto-reversal.json<br>TC-009197 → TD-TC-009197.step1.moto-purchase.json, TD-TC-009197.step2.timeout-reversal.json<br>TC-009210 → TD-TC-009210.step1.auth-only.json, TD-TC-009210.step2.cancellation.json<br>TC-009212 → TD-TC-009212.step1.auth-only.json, TD-TC-009212.step2.completion.json<br>TC-009234 → TD-TC-009234.step1.auth-only.json, TD-TC-009234.step2.cancellation.json<br>TC-009236 → TD-TC-009236.step1.auth-only.json, TD-TC-009236.step2.completion.json<br>TC-009262 → TD-TC-009262.step1.auth-only.json, TD-TC-009262.step2.cancellation.json<br>TC-009264 → TD-TC-009264.step1.auth-only.json, TD-TC-009264.step2.completion.json<br>TC-009283 → TD-TC-009283.step1.auth-only.json, TD-TC-009283.step2.cancellation.json<br>TC-009285 → TD-TC-009285.step1.auth-only.json, TD-TC-009285.step2.completion.json<br>TC-009304 → TD-TC-009304.step1.auth-only.json, TD-TC-009304.step2.cancellation.json<br>TC-009306 → TD-TC-009306.step1.auth-only.json, TD-TC-009306.step2.completion.json<br>TC-009325 → TD-TC-009325.step1.auth-only.json, TD-TC-009325.step2.cancellation.json<br>TC-009327 → TD-TC-009327.step1.auth-only.json, TD-TC-009327.step2.completion.json<br>TC-009346 → TD-TC-009346.step1.auth-only.json, TD-TC-009346.step2.cancellation.json<br>TC-009348 → TD-TC-009348.step1.auth-only.json, TD-TC-009348.step2.completion.json<br>TC-009367 → TD-TC-009367.step1.auth-only.json, TD-TC-009367.step2.cancellation.json<br>TC-009369 → TD-TC-009369.step1.auth-only.json, TD-TC-009369.step2.completion.json<br>TC-009387 → TD-TC-009387.step1.moto-auth-only.json, TD-TC-009387.step2.cancellation.json<br>TC-009389 → TD-TC-009389.step1.moto-auth-only.json, TD-TC-009389.step2.completion.json<br>TC-009416 → TD-TC-009416.step1.moto-auth-only.json, TD-TC-009416.step2.cancellation.json<br>TC-009418 → TD-TC-009418.step1.moto-auth-only.json, TD-TC-009418.step2.completion.json<br>TC-009430 → TD-TC-009430.step1.return.json, TD-TC-009430.step2.void-return.json<br>TC-009439 → TD-TC-009439.step1.return.json, TD-TC-009439.step2.void-return.json<br>TC-009448 → TD-TC-009448.step1.return.json, TD-TC-009448.step2.void-return.json<br>TC-009458 → TD-TC-009458.step1.return.json, TD-TC-009458.step2.void-return.json<br>TC-009466 → TD-TC-009466.step1.return.json, TD-TC-009466.step2.void-return.json<br>TC-009474 → TD-TC-009474.step1.return.json, TD-TC-009474.step2.void-return.json<br>TC-009482 → TD-TC-009482.step1.return.json, TD-TC-009482.step2.void-return.json<br>TC-009490 → TD-TC-009490.step1.return.json, TD-TC-009490.step2.void-return.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/mastercard_credit/MasterCard_Credit_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-008868** (BR3_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-008868.step1.purchase.json`, `TD-TC-008868.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `TD-TC-008868.step2.reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

69

</td>
<td align="left" valign="top">

**42 TCs** (Main)<br>TC-008876 → TD-TC-008876.step1.purchase.json, TD-TC-008876.step2.void.json<br>TC-008877 → TD-TC-008877.step1.purchase.json, TD-TC-008877.step2.split-tender.json<br>TC-008920 → TD-TC-008920.step1.purchase.json, TD-TC-008920.step2.void.json<br>TC-008921 → TD-TC-008921.step1.purchase.json, TD-TC-008921.step2.split-tender.json<br>TC-008963 → TD-TC-008963.step1.purchase.json, TD-TC-008963.step2.void.json<br>TC-008964 → TD-TC-008964.step1.purchase.json, TD-TC-008964.step2.split-tender.json<br>TC-009003 → TD-TC-009003.step1.purchase.json, TD-TC-009003.step2.void.json<br>TC-009004 → TD-TC-009004.step1.purchase.json, TD-TC-009004.step2.split-tender.json<br>TC-009042 → TD-TC-009042.step1.purchase.json, TD-TC-009042.step2.void.json<br>TC-009043 → TD-TC-009043.step1.purchase.json, TD-TC-009043.step2.split-tender.json<br>TC-009081 → TD-TC-009081.step1.purchase.json, TD-TC-009081.step2.void.json<br>TC-009082 → TD-TC-009082.step1.purchase.json, TD-TC-009082.step2.split-tender.json<br>TC-009121 → TD-TC-009121.step1.purchase.json, TD-TC-009121.step2.void.json<br>TC-009122 → TD-TC-009122.step1.purchase.json, TD-TC-009122.step2.split-tender.json<br>TC-009161 → TD-TC-009161.step1.purchase.json, TD-TC-009161.step2.void.json<br>TC-009162 → TD-TC-009162.step1.purchase.json, TD-TC-009162.step2.split-tender.json<br>TC-009219 → TD-TC-009219.step1.auth-only.json, TD-TC-009219.step2.cancellation.json<br>TC-009220 → TD-TC-009220.step1.auth-only.json, TD-TC-009220.step2.split-tender.json<br>TC-009243 → TD-TC-009243.step1.auth-only.json, TD-TC-009243.step2.cancellation.json<br>TC-009244 → TD-TC-009244.step1.auth-only.json, TD-TC-009244.step2.split-tender.json<br>TC-009271 → TD-TC-009271.step1.auth-only.json, TD-TC-009271.step2.cancellation.json<br>TC-009272 → TD-TC-009272.step1.auth-only.json, TD-TC-009272.step2.split-tender.json<br>TC-009292 → TD-TC-009292.step1.auth-only.json, TD-TC-009292.step2.cancellation.json<br>TC-009293 → TD-TC-009293.step1.auth-only.json, TD-TC-009293.step2.split-tender.json<br>TC-009313 → TD-TC-009313.step1.auth-only.json, TD-TC-009313.step2.cancellation.json<br>TC-009314 → TD-TC-009314.step1.auth-only.json, TD-TC-009314.step2.split-tender.json<br>TC-009334 → TD-TC-009334.step1.auth-only.json, TD-TC-009334.step2.cancellation.json<br>TC-009335 → TD-TC-009335.step1.auth-only.json, TD-TC-009335.step2.split-tender.json<br>TC-009355 → TD-TC-009355.step1.auth-only.json, TD-TC-009355.step2.cancellation.json<br>TC-009356 → TD-TC-009356.step1.auth-only.json, TD-TC-009356.step2.split-tender.json<br>TC-009376 → TD-TC-009376.step1.auth-only.json, TD-TC-009376.step2.cancellation.json<br>TC-009377 → TD-TC-009377.step1.auth-only.json, TD-TC-009377.step2.split-tender.json<br>TC-009627 → TD-TC-009627.step1.auth-only.json, TD-TC-009627.step2.cancellation.json<br>TC-009628 → TD-TC-009628.step1.auth-only.json, TD-TC-009628.step2.split-tender.json<br>TC-009639 → TD-TC-009639.step1.auth-only.json, TD-TC-009639.step2.cancellation.json<br>TC-009640 → TD-TC-009640.step1.auth-only.json, TD-TC-009640.step2.split-tender.json<br>TC-009655 → TD-TC-009655.step1.auth-only.json, TD-TC-009655.step2.cancellation.json<br>TC-009656 → TD-TC-009656.step1.auth-only.json, TD-TC-009656.step2.split-tender.json<br>TC-009665 → TD-TC-009665.step1.auth-only.json, TD-TC-009665.step2.cancellation.json<br>TC-009666 → TD-TC-009666.step1.auth-only.json, TD-TC-009666.step2.split-tender.json<br>TC-009675 → TD-TC-009675.step1.auth-only.json, TD-TC-009675.step2.cancellation.json<br>TC-009676 → TD-TC-009676.step1.auth-only.json, TD-TC-009676.step2.split-tender.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Step 1 needs a partial-approval test card (Other points to confirm).**<br><br>Step 1 expects Response Code F (partial approval). BUYPASS returns F only when Partial Approval Indicator 1 is sent and the network approves less than the $15.00 requested, so the test needs a card whose available balance is below $15.00.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Client to supply a partial-approval test card or simulator trigger (the test case is already 'needs_client_input').<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/mastercard_credit/MasterCard_Credit_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-008876** (BR3_TS1_TC27)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved"*<br>**Goal:** Valid flow: Purchase/Capture partially approved → Purchase Reversal for the approved amount<br>**File:** `TD-TC-008876.step1.purchase.json`, `TD-TC-008876.step2.void.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `test case step 1 expected Response Code`<br><br>**Step 2: What the test data sends / setup.** `F` ⚠️<br><br>**Step 3: Conclusion.** Step 1 expects Response Code F (partial approval). BUYPASS returns F only when Partial Approval Indicator 1 is sent and the network approves less than the $15.00 requested, so the test needs a card whose available balance is below $15.00. ⚠️<br><br>**Step 4: Action.** Client to supply a partial-approval test card or simulator trigger (the test case is already 'needs_client_input').

</td>
</tr>
<tr>
<td align="left" valign="top">

70

</td>
<td align="left" valign="top">

**Data element**<br>`TC-052604`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Variable Information Data Segment → Segment Type.**<br><br>Worklist DE A4 (30-11): opened TD-TC-052604; the permissive rule cannot be broken by a request, but v2026-5 makes 112 a valid segment, so whether this wrong-fixed-value negative still gets Response Code 1 needs BUYPASS confirmation.<br><br>**Action:** 111 for the Variable Information Data Segment; Segment 112 is a real v2026-5 segment<br><br>**Recorded review:** `bf92f83d`; **NEEDS_SME**; confidence `medium`; rules read: SEG-RULE-230<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052604** (BRDE_TS10_TC13)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment: Segment Type differs from its fixed value '111'"*<br>**Goal:** Segment Type differs from its fixed value '111'<br>**File:** `TD-TC-052604.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Variable Information Data Segment → Segment Type`<br><br>**Step 2: What the test data sends / setup.** `112 (deliberate wrong value for 111), content T005=911, T031=12` ⚠️<br><br>**Step 3: Conclusion.** Worklist DE A4 (30-11): opened TD-TC-052604; the permissive rule cannot be broken by a request, but v2026-5 makes 112 a valid segment, so whether this wrong-fixed-value negative still gets Response Code 1 needs BUYPASS confirmation. ⚠️<br><br>**Step 4: Action.** 111 for the Variable Information Data Segment; Segment 112 is a real v2026-5 segment

</td>
</tr>
<tr>
<td align="left" valign="top">

71

</td>
<td align="left" valign="top">

**Data element**<br>`TC-052604`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Variable Information Data Segment → Segment Type.**<br><br>Worklist DE A5 (30-11): opened TD-TC-052604; the may-carry rule does not decide the test, and with Segment 112 defined in v2026-5 the expected decline of this negative needs BUYPASS confirmation.<br><br>**Action:** 111 for the Variable Information Data Segment; Segment 112 is a real v2026-5 segment<br><br>**Recorded review:** `b8120a34`; **NEEDS_SME**; confidence `medium`; rules read: SEG-RULE-231<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052604** (BRDE_TS10_TC13)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment: Segment Type differs from its fixed value '111'"*<br>**Goal:** Segment Type differs from its fixed value '111'<br>**File:** `TD-TC-052604.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Variable Information Data Segment → Segment Type`<br><br>**Step 2: What the test data sends / setup.** `112 (deliberate wrong value for 111), content T005=911, T031=12` ⚠️<br><br>**Step 3: Conclusion.** Worklist DE A5 (30-11): opened TD-TC-052604; the may-carry rule does not decide the test, and with Segment 112 defined in v2026-5 the expected decline of this negative needs BUYPASS confirmation. ⚠️<br><br>**Step 4: Action.** 111 for the Variable Information Data Segment; Segment 112 is a real v2026-5 segment

</td>
</tr>
<tr>
<td align="left" valign="top">

72

</td>
<td align="left" valign="top">

**Data element**<br>`TC-052604`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Variable Information Data Segment → Segment Type.**<br><br>Worklist DE A6 (30-11): opened TD-TC-052604; the may-carry rule does not decide the test, and with Segment 112 defined in v2026-5 the expected decline of this negative needs BUYPASS confirmation.<br><br>**Action:** 111 for the Variable Information Data Segment; Segment 112 is a real v2026-5 segment<br><br>**Recorded review:** `9953bfa6`; **NEEDS_SME**; confidence `medium`; rules read: SEG-RULE-232<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052604** (BRDE_TS10_TC13)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment: Segment Type differs from its fixed value '111'"*<br>**Goal:** Segment Type differs from its fixed value '111'<br>**File:** `TD-TC-052604.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Variable Information Data Segment → Segment Type`<br><br>**Step 2: What the test data sends / setup.** `112 (deliberate wrong value for 111), content T005=911, T031=12` ⚠️<br><br>**Step 3: Conclusion.** Worklist DE A6 (30-11): opened TD-TC-052604; the may-carry rule does not decide the test, and with Segment 112 defined in v2026-5 the expected decline of this negative needs BUYPASS confirmation. ⚠️<br><br>**Step 4: Action.** 111 for the Variable Information Data Segment; Segment 112 is a real v2026-5 segment

</td>
</tr>
<tr>
<td align="left" valign="top">

73

</td>
<td align="left" valign="top">

**Data element**<br>`TC-052604`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Variable Information Data Segment → Segment Type.**<br><br>Worklist DE A7 (30-11): opened TD-TC-052604; the may-carry rule does not decide the test, and with Segment 112 defined in v2026-5 the expected decline of this negative needs BUYPASS confirmation.<br><br>**Action:** 111 for the Variable Information Data Segment; Segment 112 is a real v2026-5 segment<br><br>**Recorded review:** `bed1176f`; **NEEDS_SME**; confidence `medium`; rules read: SEG-RULE-233<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052604** (BRDE_TS10_TC13)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment: Segment Type differs from its fixed value '111'"*<br>**Goal:** Segment Type differs from its fixed value '111'<br>**File:** `TD-TC-052604.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Variable Information Data Segment → Segment Type`<br><br>**Step 2: What the test data sends / setup.** `112 (deliberate wrong value for 111), content T005=911, T031=12` ⚠️<br><br>**Step 3: Conclusion.** Worklist DE A7 (30-11): opened TD-TC-052604; the may-carry rule does not decide the test, and with Segment 112 defined in v2026-5 the expected decline of this negative needs BUYPASS confirmation. ⚠️<br><br>**Step 4: Action.** 111 for the Variable Information Data Segment; Segment 112 is a real v2026-5 segment

</td>
</tr>
<tr>
<td align="left" valign="top">

74

</td>
<td align="left" valign="top">

**Data element**<br>`TC-052604`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Variable Information Data Segment → Segment Type.**<br><br>Worklist DE A8 (30-11): opened TD-TC-052604; the may-carry rule does not decide the test, and with Segment 112 defined in v2026-5 the expected decline of this negative needs BUYPASS confirmation.<br><br>**Action:** 111 for the Variable Information Data Segment; Segment 112 is a real v2026-5 segment<br><br>**Recorded review:** `f5a73dff`; **NEEDS_SME**; confidence `medium`; rules read: SEG-RULE-234<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052604** (BRDE_TS10_TC13)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment: Segment Type differs from its fixed value '111'"*<br>**Goal:** Segment Type differs from its fixed value '111'<br>**File:** `TD-TC-052604.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Variable Information Data Segment → Segment Type`<br><br>**Step 2: What the test data sends / setup.** `112 (deliberate wrong value for 111), content T005=911, T031=12` ⚠️<br><br>**Step 3: Conclusion.** Worklist DE A8 (30-11): opened TD-TC-052604; the may-carry rule does not decide the test, and with Segment 112 defined in v2026-5 the expected decline of this negative needs BUYPASS confirmation. ⚠️<br><br>**Step 4: Action.** 111 for the Variable Information Data Segment; Segment 112 is a real v2026-5 segment

</td>
</tr>
<tr>
<td align="left" valign="top">

75

</td>
<td align="left" valign="top">

**Data element**<br>`TC-052624`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Table 034 (request I-049/18).**<br><br>Worklist DE A10 (30-11): opened TD-TC-052624; the rule is about data returned in the response, which cannot be certified from the request.<br><br>**Action:** Table 034 not returned when I-049/18 is absent<br><br>**Recorded review:** `0d3ca2ce`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052624** (BRDE_TS10_TC11)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment: Merchant Supplementary Data - Transaction Initiation Indicator (Sub Table 02): code 'X' outside its documented valid codes M/C"*<br>**Goal:** Table 049 Merchant Supplementary Data - Transaction Initiation Indicator (Sub Table 02): code 'X' outside its documented valid codes M/C<br>**File:** `TD-TC-052624.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Response → Table 034 (request I-049/18)`<br><br>**Step 2: What the test data sends / setup.** `Request Table 049 D=021X (sub-table 02 only); no I-049/18` ⚠️<br><br>**Step 3: Conclusion.** Worklist DE A10 (30-11): opened TD-TC-052624; the rule is about data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 034 not returned when I-049/18 is absent

</td>
</tr>
<tr>
<td align="left" valign="top">

76

</td>
<td align="left" valign="top">

**Data element**<br>`TC-052624`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Table 038 (request I-049/22).**<br><br>Worklist DE A11 (30-11): opened TD-TC-052624; response-side rule, not certifiable from the request.<br><br>**Action:** Table 038 absent unless MasterCard/Maestro with I-049/22 = Y<br><br>**Recorded review:** `4ecb3e3f`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052624** (BRDE_TS10_TC11)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment: Merchant Supplementary Data - Transaction Initiation Indicator (Sub Table 02): code 'X' outside its documented valid codes M/C"*<br>**Goal:** Table 049 Merchant Supplementary Data - Transaction Initiation Indicator (Sub Table 02): code 'X' outside its documented valid codes M/C<br>**File:** `TD-TC-052624.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Response → Table 038 (request I-049/22)`<br><br>**Step 2: What the test data sends / setup.** `Request Table 049 D=021X (sub-table 02 only); no I-049/22` ⚠️<br><br>**Step 3: Conclusion.** Worklist DE A11 (30-11): opened TD-TC-052624; response-side rule, not certifiable from the request. ⚠️<br><br>**Step 4: Action.** Table 038 absent unless MasterCard/Maestro with I-049/22 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

77

</td>
<td align="left" valign="top">

**Data element**<br>`TC-052624`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Table 039 (request I-049/26).**<br><br>Worklist DE A12 (30-11): opened TD-TC-052624; response-side rule, not certifiable from the request.<br><br>**Action:** Table 039 not returned<br><br>**Recorded review:** `dc357452`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052624** (BRDE_TS10_TC11)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment: Merchant Supplementary Data - Transaction Initiation Indicator (Sub Table 02): code 'X' outside its documented valid codes M/C"*<br>**Goal:** Table 049 Merchant Supplementary Data - Transaction Initiation Indicator (Sub Table 02): code 'X' outside its documented valid codes M/C<br>**File:** `TD-TC-052624.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Response → Table 039 (request I-049/26)`<br><br>**Step 2: What the test data sends / setup.** `Request Table 049 D=021X (sub-table 02 only); no I-049/26` ⚠️<br><br>**Step 3: Conclusion.** Worklist DE A12 (30-11): opened TD-TC-052624; response-side rule, not certifiable from the request. ⚠️<br><br>**Step 4: Action.** Table 039 not returned

</td>
</tr>
<tr>
<td align="left" valign="top">

78

</td>
<td align="left" valign="top">

**Data element**<br>`TC-052624`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Table 044 (request I-049/25).**<br><br>Worklist DE A13 (30-11): opened TD-TC-052624; response-side rule, not certifiable from the request.<br><br>**Action:** Table 044 not echoed<br><br>**Recorded review:** `ad886329`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052624** (BRDE_TS10_TC11)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment: Merchant Supplementary Data - Transaction Initiation Indicator (Sub Table 02): code 'X' outside its documented valid codes M/C"*<br>**Goal:** Table 049 Merchant Supplementary Data - Transaction Initiation Indicator (Sub Table 02): code 'X' outside its documented valid codes M/C<br>**File:** `TD-TC-052624.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Response → Table 044 (request I-049/25)`<br><br>**Step 2: What the test data sends / setup.** `Request Table 049 D=021X (sub-table 02 only); no I-049/25` ⚠️<br><br>**Step 3: Conclusion.** Worklist DE A13 (30-11): opened TD-TC-052624; response-side rule, not certifiable from the request. ⚠️<br><br>**Step 4: Action.** Table 044 not echoed

</td>
</tr>
<tr>
<td align="left" valign="top">

79

</td>
<td align="left" valign="top">

**Data element**<br>`TC-052624`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Table 045 (request I-049/27).**<br><br>Worklist DE A14 (30-11): opened TD-TC-052624; response-side rule, not certifiable from the request.<br><br>**Action:** Table 045 not returned<br><br>**Recorded review:** `a77d6476`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052624** (BRDE_TS10_TC11)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment: Merchant Supplementary Data - Transaction Initiation Indicator (Sub Table 02): code 'X' outside its documented valid codes M/C"*<br>**Goal:** Table 049 Merchant Supplementary Data - Transaction Initiation Indicator (Sub Table 02): code 'X' outside its documented valid codes M/C<br>**File:** `TD-TC-052624.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Response → Table 045 (request I-049/27)`<br><br>**Step 2: What the test data sends / setup.** `Request Table 049 D=021X (sub-table 02 only); no I-049/27` ⚠️<br><br>**Step 3: Conclusion.** Worklist DE A14 (30-11): opened TD-TC-052624; response-side rule, not certifiable from the request. ⚠️<br><br>**Step 4: Action.** Table 045 not returned

</td>
</tr>
<tr>
<td align="left" valign="top">

80

</td>
<td align="left" valign="top">

**Data element**<br>`TC-052624`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Table 046 (request I-049/28).**<br><br>Worklist DE A15 (30-11): opened TD-TC-052624; response-side rule, not certifiable from the request.<br><br>**Action:** Table 046 not returned<br><br>**Recorded review:** `e5272e59`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052624** (BRDE_TS10_TC11)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment: Merchant Supplementary Data - Transaction Initiation Indicator (Sub Table 02): code 'X' outside its documented valid codes M/C"*<br>**Goal:** Table 049 Merchant Supplementary Data - Transaction Initiation Indicator (Sub Table 02): code 'X' outside its documented valid codes M/C<br>**File:** `TD-TC-052624.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Response → Table 046 (request I-049/28)`<br><br>**Step 2: What the test data sends / setup.** `Request Table 049 D=021X (sub-table 02 only); no I-049/28` ⚠️<br><br>**Step 3: Conclusion.** Worklist DE A15 (30-11): opened TD-TC-052624; response-side rule, not certifiable from the request. ⚠️<br><br>**Step 4: Action.** Table 046 not returned

</td>
</tr>
<tr>
<td align="left" valign="top">

81

</td>
<td align="left" valign="top">

**Data element**<br>`TC-052624`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Table 047 (request I-049/30).**<br><br>Worklist DE A16 (30-11): opened TD-TC-052624; response-side rule, not certifiable from the request.<br><br>**Action:** Table 047 not returned<br><br>**Recorded review:** `13b15d4a`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052624** (BRDE_TS10_TC11)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment: Merchant Supplementary Data - Transaction Initiation Indicator (Sub Table 02): code 'X' outside its documented valid codes M/C"*<br>**Goal:** Table 049 Merchant Supplementary Data - Transaction Initiation Indicator (Sub Table 02): code 'X' outside its documented valid codes M/C<br>**File:** `TD-TC-052624.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Response → Table 047 (request I-049/30)`<br><br>**Step 2: What the test data sends / setup.** `Request Table 049 D=021X (sub-table 02 only); no I-049/30` ⚠️<br><br>**Step 3: Conclusion.** Worklist DE A16 (30-11): opened TD-TC-052624; response-side rule, not certifiable from the request. ⚠️<br><br>**Step 4: Action.** Table 047 not returned

</td>
</tr>
<tr>
<td align="left" valign="top">

82

</td>
<td align="left" valign="top">

**Data element**<br>`TC-052753`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment length: ATL105 Field Separator rule of the segment is unclear.**<br><br>Worklist DE B S-03 (30-11): opened TD-TC-052753 and rules --segment 108; the S-03 findings are on Segment 108, which SEG-RULE-235 (Segment 153) and SEG-RULE-247 (Segment 154) do not cover, so v2026-5 does not answer the point.<br><br>**Action:** Length per the Field Separator rule of Segment 108<br><br>**Recorded review:** `348b7a6f`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052753** (BRDE_TS31_TC4)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Loyalty Card Transaction Request – Message structure: Required field Information Byte omitted"*<br>**Goal:** Required field Information Byte omitted<br>**File:** `TD-TC-052753.json`, status `blocked_verification`<br><br>**Step 1: What the TC carries.** `Loyalty Card Data Segment (108) → Segment Length`<br><br>**Step 2: What the test data sends / setup.** `120 (Segment 108 of a Loyalty request; findings shown are on Segment 108, not 153)` ⚠️<br><br>**Step 3: Conclusion.** Worklist DE B S-03 (30-11): opened TD-TC-052753 and rules --segment 108; the S-03 findings are on Segment 108, which SEG-RULE-235 (Segment 153) and SEG-RULE-247 (Segment 154) do not cover, so v2026-5 does not answer the point. ⚠️<br><br>**Step 4: Action.** Length per the Field Separator rule of Segment 108

</td>
</tr>
<tr>
<td align="left" valign="top">

83

</td>
<td align="left" valign="top">

**Data element**<br>`TC-052707`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '='.**<br><br>Worklist DE C2 (30-11): opened TD-TC-052707 (Prompt Code omitted negative); per precedent, expiry-only card data on chip/stripe tests is left to the SME.<br><br>**Action:** Track 2 data after = or a keyed entry mode<br><br>**Recorded review:** `b4fc6621`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-A-RULE-010<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052707** (BRDE_TS30_TC26)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Message structure: Required field Prompt Code omitted"*<br>**Goal:** Required field Prompt Code omitted<br>**File:** `TD-TC-052707.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Standard Message Data Segment → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0327 with Table 005 = 911` ⚠️<br><br>**Step 3: Conclusion.** Worklist DE C2 (30-11): opened TD-TC-052707 (Prompt Code omitted negative); per precedent, expiry-only card data on chip/stripe tests is left to the SME. ⚠️<br><br>**Step 4: Action.** Track 2 data after = or a keyed entry mode

</td>
</tr>
<tr>
<td align="left" valign="top">

84

</td>
<td align="left" valign="top">

**Data element**<br>`TC-052471`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Optional Segment 100 fields filled with invalid values or with values whose conditions do not apply.**<br><br>Worklist DE C7 (30-11): opened TD-TC-052471; the listed basis rules are about Approval Number, Local Date/Time and PIN block, and ELEM-A-RULE-087 only requires the field on fuel, so whether it is wrong on a non-fuel request needs the SME.<br><br>**Action:** Pump/Lane Number required on fuel transactions; use outside fuel not stated<br><br>**Recorded review:** `f4d66d79`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-A-RULE-087<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052471** (BRDE_TS1_TC59)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Pump/Lane Number exactly at its documented range minimum (1-99) is accepted"*<br>**Goal:** Pump/Lane Number exactly at its documented range minimum (1-99) is accepted<br>**File:** `TD-TC-052471.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Standard Message Data Segment → PumpLaneNumber`<br><br>**Step 2: What the test data sends / setup.** `01 on an ECA/TeleCheck request` ⚠️<br><br>**Step 3: Conclusion.** Worklist DE C7 (30-11): opened TD-TC-052471; the listed basis rules are about Approval Number, Local Date/Time and PIN block, and ELEM-A-RULE-087 only requires the field on fuel, so whether it is wrong on a non-fuel request needs the SME. ⚠️<br><br>**Step 4: Action.** Pump/Lane Number required on fuel transactions; use outside fuel not stated

</td>
</tr>
<tr>
<td align="left" valign="top">

85

</td>
<td align="left" valign="top">

**Data element**<br>`TC-052759`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment length: ATL105 Field Separator rule of the segment is unclear.**<br><br>Worklist DE C11 (30-11): opened TD-TC-052759 and rules --segment 108; no v2026-5 rule states the separator rule for Segment 108, so the length reading stays an SME point.<br><br>**Action:** Length per the Field Separator rule of Segment 108<br><br>**Recorded review:** `a11a3d43`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052759** (BRDE_TS31_TC2)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Loyalty Card Transaction Request – Message structure: Minimal field-inclusion profile request is accepted"*<br>**Goal:** Minimal field-inclusion profile request is accepted<br>**File:** `TD-TC-052759.json`, status `blocked_verification`<br><br>**Step 1: What the TC carries.** `Loyalty Card Data Segment → Segment Length`<br><br>**Step 2: What the test data sends / setup.** `029` ⚠️<br><br>**Step 3: Conclusion.** Worklist DE C11 (30-11): opened TD-TC-052759 and rules --segment 108; no v2026-5 rule states the separator rule for Segment 108, so the length reading stays an SME point. ⚠️<br><br>**Step 4: Action.** Length per the Field Separator rule of Segment 108

</td>
</tr>
<tr>
<td align="left" valign="top">

86

</td>
<td align="left" valign="top">

**Data element**<br>`TC-009828`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist DE C12 (30-11): opened test case TC-009828; several acceptable codes without a stated host setup (precedent C-04).<br><br>**Action:** One expected Response Code<br><br>**Recorded review:** `c70b3044`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009828** (BRDE_TS6_TC9)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Information Byte exactly at its documented maximum length (1 bytes) is accepted"*<br>**Goal:** Information Byte exactly at its documented maximum length (1 bytes) is accepted<br>**File:** `TD-TC-009828.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `null; acceptable 5, 6, B, D, N, W` ⚠️<br><br>**Step 3: Conclusion.** Worklist DE C12 (30-11): opened test case TC-009828; several acceptable codes without a stated host setup (precedent C-04). ⚠️<br><br>**Step 4: Action.** One expected Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

87

</td>
<td align="left" valign="top">

**Data element**<br>`TC-009895`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist DE C13 (30-11): opened TD-TC-009895; 00000 is the intended below-range value of this negative, and how BUYPASS treats a zero-count bucket is an S-xx point no rule decides.<br><br>**Action:** Range 00001-99999 (ELEM-A-RULE-041); deliberate below-range negative<br><br>**Recorded review:** `ebaf7f6b`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009895** (BRDE_TS6_TC77)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Card Type Total Count one below its documented range (00001-99999)"*<br>**Goal:** Card Type Total Count one below its documented range (00001-99999)<br>**File:** `TD-TC-009895.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Totals Data Segment → CardTypeTotalCount`<br><br>**Step 2: What the test data sends / setup.** `00000` ⚠️<br><br>**Step 3: Conclusion.** Worklist DE C13 (30-11): opened TD-TC-009895; 00000 is the intended below-range value of this negative, and how BUYPASS treats a zero-count bucket is an S-xx point no rule decides. ⚠️<br><br>**Step 4: Action.** Range 00001-99999 (ELEM-A-RULE-041); deliberate below-range negative

</td>
</tr>
<tr>
<td align="left" valign="top">

88

</td>
<td align="left" valign="top">

**Data element**<br>`TC-052623`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist DE C15 (30-11): opened TD-TC-052623; ELEM-A-RULE-036 covers manually keyed cards only, so the expiry format for stored credentials stays an SME point.<br><br>**Action:** Expiry format for stored credentials not stated<br><br>**Recorded review:** `70bc8329`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052623** (BRDE_TS10_TC10)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment: POS Additional Information Indicator - Initial/Credential on File Indicator (Sub Table 08): code 'X' outside its documented valid codes I/C"*<br>**Goal:** Table 032 POS Additional Information Indicator - Initial/Credential on File Indicator (Sub Table 08): code 'X' outside its documented valid codes I/C<br>**File:** `TD-TC-052623.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Standard Message Data Segment → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0529 with Table 005 = 101 (entry mode 10)` ⚠️<br><br>**Step 3: Conclusion.** Worklist DE C15 (30-11): opened TD-TC-052623; ELEM-A-RULE-036 covers manually keyed cards only, so the expiry format for stored credentials stays an SME point. ⚠️<br><br>**Step 4: Action.** Expiry format for stored credentials not stated

</td>
</tr>
<tr>
<td align="left" valign="top">

89

</td>
<td align="left" valign="top">

**18 TCs** (Data element)<br>TC-052451 → TD-TC-052451.json<br>TC-052453 → TD-TC-052453.json<br>TC-052454 → TD-TC-052454.json<br>TC-052718 → TD-TC-052718.json<br>TC-052728 → TD-TC-052728.json<br>TC-052729 → TD-TC-052729.json<br>TC-052730 → TD-TC-052730.json<br>TC-052731 → TD-TC-052731.json<br>TC-052732 → TD-TC-052732.json<br>TC-052754 → TD-TC-052754.json<br>TC-052761 → TD-TC-052761.json<br>TC-052767 → TD-TC-052767.json<br>TC-052780 → TD-TC-052780.json<br>TC-052788 → TD-TC-052788.json<br>TC-052804 → TD-TC-052804.json<br>TC-052811 → TD-TC-052811.json<br>TC-052812 → TD-TC-052812.json<br>TC-052813 → TD-TC-052813.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 1 uses the generated Terminal Identifier 'AAAAAAAAAAAAAAAAAAAAAAA' (method deliberate_violation_length). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052451** (BRDE_TS1_TC29)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Terminal Identifier one byte over its documented maximum length (22)"*<br>**Goal:** Terminal Identifier one byte over its documented maximum length (22)<br>**File:** `TD-TC-052451.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-052451.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `AAAAAAAAAAAAAAAAAAAAAAA` ⚠️<br><br>**Step 3: Conclusion.** Step 1 uses the generated Terminal Identifier 'AAAAAAAAAAAAAAAAAAAAAAA' (method deliberate_violation_length). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

90

</td>
<td align="left" valign="top">

**88 TCs** (Data element)<br>TC-009912 → TD-TC-009912.json<br>TC-009921 → TD-TC-009921.json<br>TC-009938 → TD-TC-009938.json<br>TC-009939 → TD-TC-009939.json<br>TC-009957 → TD-TC-009957.json<br>TC-010004 → TD-TC-010004.json<br>TC-010008 → TD-TC-010008.json<br>TC-010038 → TD-TC-010038.json<br>TC-010045 → TD-TC-010045.json<br>TC-010047 → TD-TC-010047.json<br>TC-010057 → TD-TC-010057.json<br>TC-010073 → TD-TC-010073.json<br>TC-010097 → TD-TC-010097.json<br>TC-010114 → TD-TC-010114.json<br>TC-010136 → TD-TC-010136.json<br>TC-010137 → TD-TC-010137.json<br>TC-010154 → TD-TC-010154.json<br>TC-010158 → TD-TC-010158.json<br>TC-010164 → TD-TC-010164.json<br>TC-010169 → TD-TC-010169.json<br>TC-010172 → TD-TC-010172.json<br>TC-010175 → TD-TC-010175.json<br>TC-010179 → TD-TC-010179.json<br>TC-010244 → TD-TC-010244.json<br>TC-010248 → TD-TC-010248.json<br>TC-010272 → TD-TC-010272.json<br>TC-010455 → TD-TC-010455.json<br>TC-010458 → TD-TC-010458.json<br>TC-010461 → TD-TC-010461.json<br>TC-010463 → TD-TC-010463.json<br>TC-010464 → TD-TC-010464.json<br>TC-010465 → TD-TC-010465.json<br>TC-010466 → TD-TC-010466.json<br>TC-010472 → TD-TC-010472.json<br>TC-010473 → TD-TC-010473.json<br>TC-010474 → TD-TC-010474.json<br>TC-010475 → TD-TC-010475.json<br>TC-010476 → TD-TC-010476.json<br>TC-010477 → TD-TC-010477.json<br>TC-010478 → TD-TC-010478.json<br>TC-010479 → TD-TC-010479.json<br>TC-010480 → TD-TC-010480.json<br>TC-010481 → TD-TC-010481.json<br>TC-010482 → TD-TC-010482.json<br>TC-010483 → TD-TC-010483.json<br>TC-010488 → TD-TC-010488.json<br>TC-010489 → TD-TC-010489.json<br>TC-010490 → TD-TC-010490.json<br>TC-010491 → TD-TC-010491.json<br>TC-010492 → TD-TC-010492.json<br>TC-010493 → TD-TC-010493.json<br>TC-010494 → TD-TC-010494.json<br>TC-010495 → TD-TC-010495.json<br>TC-010496 → TD-TC-010496.json<br>TC-010497 → TD-TC-010497.json<br>TC-010498 → TD-TC-010498.json<br>TC-010499 → TD-TC-010499.json<br>TC-010500 → TD-TC-010500.json<br>TC-010507 → TD-TC-010507.json<br>TC-010508 → TD-TC-010508.json<br>TC-010509 → TD-TC-010509.json<br>TC-010510 → TD-TC-010510.json<br>TC-010511 → TD-TC-010511.json<br>TC-010512 → TD-TC-010512.json<br>TC-010513 → TD-TC-010513.json<br>TC-010514 → TD-TC-010514.json<br>TC-010519 → TD-TC-010519.json<br>TC-010522 → TD-TC-010522.json<br>TC-010523 → TD-TC-010523.json<br>TC-010524 → TD-TC-010524.json<br>TC-010525 → TD-TC-010525.json<br>TC-010526 → TD-TC-010526.json<br>TC-010528 → TD-TC-010528.json<br>TC-010529 → TD-TC-010529.json<br>TC-010531 → TD-TC-010531.json<br>TC-010532 → TD-TC-010532.json<br>TC-010534 → TD-TC-010534.json<br>TC-010535 → TD-TC-010535.json<br>TC-010536 → TD-TC-010536.json<br>TC-010537 → TD-TC-010537.json<br>TC-010538 → TD-TC-010538.json<br>TC-010540 → TD-TC-010540.json<br>TC-010541 → TD-TC-010541.json<br>TC-010542 → TD-TC-010542.json<br>TC-010543 → TD-TC-010543.json<br>TC-010544 → TD-TC-010544.json<br>TC-052616 → TD-TC-052616.json<br>TC-052769 → TD-TC-052769.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Same request as another test case (difference only on the device / response side).**<br><br>Apart from the Sequence Number the message is identical to TC-009909 (all segments compared). TC-009909 expects 8/9/G/J; this test expects 1. What makes the two tests different is not in the message sent to BUYPASS.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Check the difference on the device / in the response; optionally use another card.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009912** (BRDE_TS8_TC42)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Information Byte value not in its documented valid values"*<br>**Goal:** Information Byte value not in its documented valid values<br>**File:** `TD-TC-009912.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `TD-TC-009912.json vs TD-TC-009909.json`<br><br>**Step 2: What the test data sends / setup.** `expected 1 vs 8/9/G/J` ⚠️<br><br>**Step 3: Conclusion.** Apart from the Sequence Number the message is identical to TC-009909 (all segments compared). TC-009909 expects 8/9/G/J; this test expects 1. What makes the two tests different is not in the message sent to BUYPASS. ⚠️<br><br>**Step 4: Action.** Check the difference on the device / in the response; optionally use another card.

</td>
</tr>
<tr>
<td align="left" valign="top">

91

</td>
<td align="left" valign="top">

**Terminal / host**<br>`TC-053003`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals Request: card bucket count/amount does not match the transactions of the flow.**<br><br>Worklist TH C2 (30-11): opened both steps of TC-053003; both are Totals Requests with no financial leg, so the opening balance is unknown (precedent: totals with no financial leg → NEEDS_SME).<br><br>**Action:** Totals of the device after the flow<br><br>**Recorded review:** `000b783f`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/_shared_parts/Terminal_Host_Operations/Terminal_Host_Operations_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-053003** (BROP_TS2_TC7)<br>**Name:** *"BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Totals Request: Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response"*<br>**Goal:** Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response<br>**File:** `TD-TC-053003.step1.totals.json`, `TD-TC-053003.step2.totals.json`, status `blocked_verification`<br><br>**Step 1: What the TC carries.** `Totals Data Segment → CardTypeTotalCount / Amount / GrandTotal`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000 (sidecar: awaiting device totals)` ⚠️<br><br>**Step 3: Conclusion.** Worklist TH C2 (30-11): opened both steps of TC-053003; both are Totals Requests with no financial leg, so the opening balance is unknown (precedent: totals with no financial leg → NEEDS_SME). ⚠️<br><br>**Step 4: Action.** Totals of the device after the flow

</td>
</tr>
<tr>
<td align="left" valign="top">

92

</td>
<td align="left" valign="top">

**Terminal / host**<br>`TC-053003`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist TH C4 (30-11): opened test case line 163; several acceptable approval codes without a stated host setup (precedent C-04).<br><br>**Action:** One expected Response Code<br><br>**Recorded review:** `b02636b3`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/_shared_parts/Terminal_Host_Operations/Terminal_Host_Operations_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-053003** (BROP_TS2_TC7)<br>**Name:** *"BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Totals Request: Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response"*<br>**Goal:** Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response<br>**File:** `TD-TC-053003.step1.totals.json`, `TD-TC-053003.step2.totals.json`, status `blocked_verification`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `null; acceptable 5, 6, B, D, N, W` ⚠️<br><br>**Step 3: Conclusion.** Worklist TH C4 (30-11): opened test case line 163; several acceptable approval codes without a stated host setup (precedent C-04). ⚠️<br><br>**Step 4: Action.** One expected Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

93

</td>
<td align="left" valign="top">

**12 TCs** (Terminal / host)<br>TC-053014 → TD-TC-053014.json<br>TC-053015 → TD-TC-053015.json<br>TC-053016 → TD-TC-053016.json<br>TC-053017 → TD-TC-053017.json<br>TC-053023 → TD-TC-053023.json<br>TC-053024 → TD-TC-053024.json<br>TC-053025 → TD-TC-053025.json<br>TC-053026 → TD-TC-053026.json<br>TC-053027 → TD-TC-053027.json<br>TC-053029 → TD-TC-053029.json<br>TC-053031 → TD-TC-053031.json<br>TC-053038 → TD-TC-053038.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Same request as another test case (difference only on the device / response side).**<br><br>Apart from the Sequence Number the message is identical to TC-053010 (all segments compared). TC-053010 expects 8/9/G/J; this test expects 1. What makes the two tests different is not in the message sent to BUYPASS.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Check the difference on the device / in the response; optionally use another card.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/_shared_parts/Terminal_Host_Operations/Terminal_Host_Operations_Defect_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-053014** (BROP_TS4_TC5)<br>**Name:** *"BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Electronic Mail Request: Retrieve nonproprietary electronic mail declined"*<br>**Goal:** Retrieve nonproprietary electronic mail (981) declined<br>**File:** `TD-TC-053014.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `TD-TC-053014.json vs TD-TC-053010.json`<br><br>**Step 2: What the test data sends / setup.** `expected 1 vs 8/9/G/J` ⚠️<br><br>**Step 3: Conclusion.** Apart from the Sequence Number the message is identical to TC-053010 (all segments compared). TC-053010 expects 8/9/G/J; this test expects 1. What makes the two tests different is not in the message sent to BUYPASS. ⚠️<br><br>**Step 4: Action.** Check the difference on the device / in the response; optionally use another card.

</td>
</tr>
<tr>
<td align="left" valign="top">

94

</td>
<td align="left" valign="top">

**Main**<br>`TC-009719`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C5 (30-11): Opened TD-TC-009719.json: the negative objective is the omitted Segment 100 (only Segment 111 is sent). The missing Terminal Identifier follows from that intended omission, not from a different-terminal flow; the C-07 environment filter also applies.<br><br>**Conclusion:** Do not infer a different generated terminal from an omitted segment<br><br>**Recorded review:** `6165f8ad`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/mastercard_credit/MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009719** (BR3_TS29_TC1)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry required Standard Message Data Segment omitted → declined"*<br>**Goal:** required segment 100 Standard Message Data Segment omitted<br>**File:** `TD-TC-009719.json`, status `ready`<br><br>**Step 1: What the TC carries.** `Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `Segment 100 deliberately omitted; no TerminalIdentifier` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): Opened TD-TC-009719.json: the negative objective is the omitted Segment 100 (only Segment 111 is sent). The missing Terminal Identifier follows from that intended omission, not from a different-terminal flow; the C-07 environment filter also applies.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Do not infer a different generated terminal from an omitted segment

</td>
</tr>
<tr>
<td align="left" valign="top">

95

</td>
<td align="left" valign="top">

**Data element**<br>`TC-009832`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Test case marked 'ready' although its Terminal Identifier is a placeholder.**<br><br>Worklist DE C3 (30-11): opened TD-TC-009832; the test deliberately sends an over-length Terminal Identifier, so it does not depend on a real terminal (precedent C-03 on malformed Terminal Identifier).<br><br>**Conclusion:** ready is correct for a deliberately malformed Terminal Identifier<br><br>**Recorded review:** `99a3d29b`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009832** (BRDE_TS6_TC27)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Terminal Identifier one byte over its documented maximum length (22)"*<br>**Goal:** Terminal Identifier one byte over its documented maximum length (22)<br>**File:** `TD-TC-009832.json`, status `ready`<br><br>**Step 1: What the TC carries.** `Test case status`<br><br>**Step 2: What the test data sends / setup.** `ready; Terminal Identifier AAAAAAAAAAAAAAAAAAAAAAA (23 chars)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist DE C3 (30-11): opened TD-TC-009832; the test deliberately sends an over-length Terminal Identifier, so it does not depend on a real terminal (precedent C-03 on malformed Terminal Identifier).<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** ready is correct for a deliberately malformed Terminal Identifier

</td>
</tr>
<tr>
<td align="left" valign="top">

96

</td>
<td align="left" valign="top">

**Data element**<br>`TC-052447`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist DE C5 (30-11): opened TD-TC-052447 and test case line 535 (transaction_type ECA/TeleCheck Service Transaction Request); ATL105 defines this request (ELEM-A-RULE-075), so requiring a Financial Transaction Request root in the shared data element part is wrong.<br><br>**Conclusion:** The message type the test case names (ECA/TeleCheck Service Transaction Request)<br><br>**Recorded review:** `cb2b6242`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052447** (BRDE_TS1_TC7)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Information Byte exactly at its documented maximum length (1 bytes) is accepted"*<br>**Goal:** Information Byte exactly at its documented maximum length (1 bytes) is accepted<br>**File:** `TD-TC-052447.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Test data root message`<br><br>**Step 2: What the test data sends / setup.** `ECA/TeleCheck Service Transaction Request` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist DE C5 (30-11): opened TD-TC-052447 and test case line 535 (transaction_type ECA/TeleCheck Service Transaction Request); ATL105 defines this request (ELEM-A-RULE-075), so requiring a Financial Transaction Request root in the shared data element part is wrong.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** The message type the test case names (ECA/TeleCheck Service Transaction Request)

</td>
</tr>
<tr>
<td align="left" valign="top">

97

</td>
<td align="left" valign="top">

**Data element**<br>`TC-052706`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist DE C10 (30-11): opened TD-TC-052706; the test objective is omission of the required Terminal Identifier, not a different terminal (precedent C-07).<br><br>**Conclusion:** No different terminal is involved<br><br>**Recorded review:** `3470557d`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052706** (BRDE_TS30_TC38)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Message structure: Required field Terminal Identifier omitted"*<br>**Goal:** Required field Terminal Identifier omitted<br>**File:** `TD-TC-052706.json`, status `ready`<br><br>**Step 1: What the TC carries.** `Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `Terminal Identifier omitted (test objective)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist DE C10 (30-11): opened TD-TC-052706; the test objective is omission of the required Terminal Identifier, not a different terminal (precedent C-07).<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** No different terminal is involved

</td>
</tr>
<tr>
<td align="left" valign="top">

98

</td>
<td align="left" valign="top">

**Data element**<br>`TC-052707`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist DE E3 (30-11): opened TD-TC-052707 and Result_MD TC-052707; the finding requires a MasterCard BIN, but this shared-part negative omits Prompt Code (no card type) and the format-valid declared stand-in meets the up-to-24 length, so it is not a second violation.<br><br>**Conclusion:** Up to 24 characters; no MasterCard range applies in the shared data element part<br><br>**Recorded review:** `b317e8c1`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/_shared_parts/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052707** (BRDE_TS30_TC26)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Message structure: Required field Prompt Code omitted"*<br>**Goal:** Required field Prompt Code omitted<br>**File:** `TD-TC-052707.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Standard Message Data Segment → AccountNumber`<br><br>**Step 2: What the test data sends / setup.** `349569035441231 (15 digits)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist DE E3 (30-11): opened TD-TC-052707 and Result_MD TC-052707; the finding requires a MasterCard BIN, but this shared-part negative omits Prompt Code (no card type) and the format-valid declared stand-in meets the up-to-24 length, so it is not a second violation.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Up to 24 characters; no MasterCard range applies in the shared data element part

</td>
</tr>
<tr>
<td align="left" valign="top">

99

</td>
<td align="left" valign="top">

**Terminal / host**<br>`TC-053007`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist TH C1 (30-11): opened TD-TC-053007.step2 and element 13; TE is a listed Card Label and the totals-only flow has no MasterCard transaction, so the CC-bucket premise does not hold.<br><br>**Conclusion:** A valid Card Label (TE is valid)<br><br>**Recorded review:** `222e1482`; **REJECTED**; confidence `medium`; rules read: ELEM-A-RULE-039<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/_shared_parts/Terminal_Host_Operations/Terminal_Host_Operations_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-053007** (BROP_TS2_TC11)<br>**Name:** *"BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Totals Request: Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response declined"*<br>**Goal:** Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response declined<br>**File:** `TD-TC-053007.step1.totals.json`, `TD-TC-053007.step2.totals.json`, status `blocked_verification`<br><br>**Step 1: What the TC carries.** `Totals Data Segment → CardLabel`<br><br>**Step 2: What the test data sends / setup.** `TE  ` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist TH C1 (30-11): opened TD-TC-053007.step2 and element 13; TE is a listed Card Label and the totals-only flow has no MasterCard transaction, so the CC-bucket premise does not hold.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** A valid Card Label (TE is valid)

</td>
</tr>
<tr>
<td align="left" valign="top">

100

</td>
<td align="left" valign="top">

**Terminal / host**<br>`TC-053003`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist TH C3 (30-11): opened TD-TC-053003.step2 and element 13; TE is a listed, correctly space-filled Card Label and no MasterCard transaction is in the flow, so the finding is wrong.<br><br>**Conclusion:** A valid Card Label (TE is valid)<br><br>**Recorded review:** `f355c739`; **REJECTED**; confidence `medium`; rules read: ELEM-A-RULE-039<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/_shared_parts/Terminal_Host_Operations/Terminal_Host_Operations_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-053003** (BROP_TS2_TC7)<br>**Name:** *"BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Totals Request: Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response"*<br>**Goal:** Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response<br>**File:** `TD-TC-053003.step1.totals.json`, `TD-TC-053003.step2.totals.json`, status `blocked_verification`<br><br>**Step 1: What the TC carries.** `Totals Data Segment → CardLabel`<br><br>**Step 2: What the test data sends / setup.** `TE  ` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist TH C3 (30-11): opened TD-TC-053003.step2 and element 13; TE is a listed, correctly space-filled Card Label and no MasterCard transaction is in the flow, so the finding is wrong.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** A valid Card Label (TE is valid)

</td>
</tr>
<tr>
<td align="left" valign="top">

101

</td>
<td align="left" valign="top">

**Terminal / host**<br>`TC-053009`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Same request as another test case (difference only on the device / response side).**<br><br>Worklist TH C5 (30-11): opened TD-TC-053009, TD-TC-053008 and test case line 169; the decline test relies on a host/simulator decline trigger, so identical requests are expected (precedent C-08).<br><br>**Conclusion:** Decline driven by host/simulator setup<br><br>**Recorded review:** `8f1ebb32`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/_shared_parts/Terminal_Host_Operations/Terminal_Host_Operations_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-053009** (BROP_TS3_TC2)<br>**Name:** *"BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Totals with Proprietary Data Load Request: Totals with the device's card table version and host discount data declined"*<br>**Goal:** Totals with the device's card table version and host discount data (333333) declined<br>**File:** `TD-TC-053009.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Totals with Proprietary Data Load Data Segment (whole request)`<br><br>**Step 2: What the test data sends / setup.** `Identical to TC-053008; TC-053009 expects decline 1 via a host/simulator decline trigger (open item)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist TH C5 (30-11): opened TD-TC-053009, TD-TC-053008 and test case line 169; the decline test relies on a host/simulator decline trigger, so identical requests are expected (precedent C-08).<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Decline driven by host/simulator setup

</td>
</tr>
</tbody>
</table>
