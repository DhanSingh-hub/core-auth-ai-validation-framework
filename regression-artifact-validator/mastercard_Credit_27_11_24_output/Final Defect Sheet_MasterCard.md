# Run Set 27-11-2026: Defect Sheet (Mastercard Credit, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl>) (839 TCs)<br>**Data element:** [test_cases.jsonl](<../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl>) (805 TCs)<br>**Terminal / host:** [test_cases.jsonl](<../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl>) (213 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../mastercard_Credit_27_11_24/test_data>) (1,440 files)<br>**Data element:** [test_data](<../mastercard_Credit_27_11_24/data_element_validation/test_data>) (804 files)<br>**Terminal / host:** [test_data](<../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data>) (46 files)

</td>
</tr>
<tr>
<td align="left" valign="top">

Specification

</td>
<td align="left" valign="top">

BUYPASS Platform ATL105 Message Format Specifications **2026-4**

</td>
</tr>
<tr>
<td align="left" valign="top">

Build

</td>
<td align="left" valign="top">

**Main:** `mastercard-credit-generated-942cca839b`<br>**Data element:** `mastercard-credit-generated-5040fa4fe6`<br>**Terminal / host:** `mastercard-credit-generated-0cdd09bc67`

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [MasterCard_Credit_Defect_Demo_Sheet.md](<../mc2711_review2/MasterCard_Credit_Defect_Demo_Sheet.md>)<br>**Data element:** [Data_Element_Validation_Defect_Sheet.md](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md>)<br>**Terminal / host:** [Terminal_Host_Operations_Defect_Sheet.md](<../mc2711_review2/Terminal_Host_Operations/Terminal_Host_Operations_Defect_Sheet.md>)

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

1-29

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

30-47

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

48-49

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

50-77

</td>
<td align="left" valign="top">

**Open items**: cannot be decided from the available evidence, or waiting for client values

</td>
<td align="left" valign="top">

SME / client

</td>
</tr>
<tr>
<td align="left" valign="top">

78-82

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

§ Main: TC ↔ TD findings (all 11 finalized easy-read cards)

</td>
<td align="left" valign="top">

1-6, 30-34

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Data element: all 33 finalized easy-read cards

</td>
<td align="left" valign="top">

7-29, 35-44

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Terminal / host: all 3 finalized easy-read cards

</td>
<td align="left" valign="top">

45-47

</td>
</tr>
<tr>
<td align="left" valign="top">

Field-level validation limitations

</td>
<td align="left" valign="top">

48-49

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded NEEDS_SME reviews (28 results)

</td>
<td align="left" valign="top">

50-77

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (5 results)

</td>
<td align="left" valign="top">

78-82

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

7 COMPLIANT results and 4 confirmed awaiting-value reviews remain in the linked technical reports; they are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (3 × report parts)

</td>
<td align="left" valign="top">

The current finalized batch is `mastercard_Credit_27_11_24@20261127-171107-62a3bc`. This additional human-readable sheet uses its reports; it does not overwrite the earlier deterministic reports in this folder. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The 24-11 sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its source group. Negative-test target violations and declared awaiting values are not automatically defects.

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

**Test data defect**<br>(The final totals say $0.00 after an approved $15.00 purchase)<br>`D-01`

</td>
<td align="left" valign="top">

**The final totals say $0.00 after an approved $15.00 purchase.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Review:** ❌ confirmed for this example.<br><br>**Fix:** For the reviewed purchase/completion example, set the Credit amount and Grand Total to 00001500; keep the separate AO-bucket question open.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**CODE-RULE-052** (compendium p.292) [AI review]: "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8" - [open compendium](<../ATL105_Reference_Compendium.pdf#page=292>)<br><br>
**Detailed report:** [Main defect 1](<../mc2711_review2/MasterCard_Credit_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009226** (BR1_TS11_TC23)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-009226.step1.auth-only.json`, `TD-TC-009226.step2.completion.json`, `TD-TC-009226.step3.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-009226.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`083`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `3` + `020`<br>• **Account Number** = **`5196663933849620`**<br>• **Card Discretionary Block Data** = **`320220148087727`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **POS Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **Terminal Capability**: Length = **`002`**, Data = **`12`**<br>• Table `030` **Terminal Information**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-009226.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5196663933849620`**<br>• **Card Discretionary Block Data** = **`3202`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`UYQ1F2`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **POS Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **Terminal Capability**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-009226.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Card Label** = **`CC  `**<br>• **Card Type Total Count** = **`00001`** ✅ (matches the reviewed expected count)<br>• **Card Type Total Amount** = **`00000000`** ❌<br>• **Grand Total** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** For the reviewed purchase/completion example, set the Credit amount and Grand Total to 00001500; keep the separate AO-bucket question open.<br><br>**Check by hand:** step 3, [TD-TC-009226.step3.totals.json line 5](<../mastercard_Credit_27_11_24/test_data/TD-TC-009226.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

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

**Test data defect**<br>(A stored-card purchase is missing its transaction-initiation indicator)<br>`D-11`

</td>
<td align="left" valign="top">

**A stored-card purchase is missing its transaction-initiation indicator.**<br><br>Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M').<br><br>**Review:** ❌ confirmed for this example.<br><br>**Fix:** Add Table 049 sub-table 02 with the applicable C or M value, then recalculate the affected lengths.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.568** (printed Appendix I-26), Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08: "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=568>)<br>
**ATL105 2026-3, PDF p.583** (printed Appendix I-41), Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02: "This field is required for all subsequent Credential on File transactions." - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=583>)<br>
**VARINFO-RULE-098** (compendium p.260) [AI review]: "All subsequent COF txns → 049/02 present (M or C) pI-40" - [open compendium](<../ATL105_Reference_Compendium.pdf#page=260>)<br><br>
**Detailed report:** [Main defect 2](<../mc2711_review2/MasterCard_Credit_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009135** (BR1_TS7_TC32)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved"*<br>**Goal:** Response / oracle check: Purchase/Capture sending Merchant Supplementary Data → Merchant Advice Code returned<br>**File:** `TD-TC-009135.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5161527891760486`**<br>• **Card Discretionary Block Data** = **`0929`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `078`.**<br>• Table `005` **POS Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **Terminal Capability**: Length = **`002`**, Data = **`12`**<br>• Table `030` **Terminal Information**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`071Y`** ❌ (required sub-table 02 is missing)<br>• Table `056` **Stored Credential Additional Data**: Length = **`008`**, Data = **`0904C101`**<br><br>**What is wrong.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'). ❌<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049, 056` ❌<br>• **Expected** = Add Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M').<br><br>**Corrected version.** Add Table 049 sub-table 02 with the applicable C or M value, then recalculate the affected lengths.<br><br>**Check by hand:** step 1, [TD-TC-009135.json line 27](<../mastercard_Credit_27_11_24/test_data/TD-TC-009135.json#L27>) → Variable Information Data Segment (Segment 111)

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

**Reported test data finding**<br>(The oversized table data has no declared table length)<br>`D-09`

</td>
<td align="left" valign="top">

**The oversized table data has no declared table length.**<br><br>**What the checker reports:** '' is declared, but the table data 'A repeated 983 times' is 983 characters long.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Keep the intended oversized data; declare its actual table length as 983 so the test does not also omit the length.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.243** (printed 12-29), Section 12.10 Variable Information Data Segment: "Identifies the length of Variable Information (Element No. 113)." - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243>)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243>)<br>**Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](<../ATL105_Reference_Compendium.pdf#page=228>)<br><br>
**Detailed report:** [Main defect 3](<../mc2711_review2/MasterCard_Credit_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009729** (BR1_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Variable Information one byte over its documented maximum length → declined"*<br>**Goal:** Variable Information one byte over its documented maximum length (982)<br>**File:** `TD-TC-009729.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5194112665756134`**<br>• **Card Discretionary Block Data** = **`300520194983167`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `1019`.**<br>• Table `005` **POS Entry Mode**: Length = **empty**, Data = **`AAAA…A`** (983 characters)<br>• Table `031` **Terminal Capability**: Length = **`002`**, Data = **`12`**<br>• Table `030` **Terminal Information**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '' is declared, but the table data 'A repeated 983 times' is 983 characters long. ⚠️<br>• **Actual** = (empty) ⚠️<br>• **Expected** = 983<br><br>**Corrected version.** Keep the intended oversized data; declare its actual table length as 983 so the test does not also omit the length.<br><br>**Check by hand:** step 1, [TD-TC-009729.json line 27](<../mastercard_Credit_27_11_24/test_data/TD-TC-009729.json#L27>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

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

**Reported test data finding**<br>(The entry-mode capability digit and the terminal capability disagree)<br>`D-09`

</td>
<td align="left" valign="top">

**The entry-mode capability digit and the terminal capability disagree.**<br><br>**What the checker reports:** Table 005 '328' says: 32 entry on a terminal with code 8 (contactless magnetic stripe read capability), which Appendix J note 1 reserves for a terminal with a contactless magstripe reader and no chip. Table 031 '12' says: hybrid reader: contact chip and contactless chip, so the terminal has a chip reader. Both cannot be true for the same terminal: a chip-capable terminal must send 1 (not 8), and a terminal without a chip cannot be 12.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Keep the intended invalid indicator test separate from the capability mismatch; make Tables 005 and 031 describe the same certified terminal.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.562** (printed Appendix I-20), Appendix I. Variable Information Data Layouts - Point-of-Service Terminal Capability Codes (Table 031): "12 = Hybrid Integrated Circuit Card Reader (Contact Chip & Contactless Chip) Capabilities" - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=562>)<br>
**ATL105 2026-3, PDF p.562** (printed Appendix I-20), Appendix I. Variable Information Data Layouts - Point-of-Service Terminal Capability Codes (Table 031): "07 = Contactless magnetic stripe read capability (no contact or contactless chip capability)" - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=562>)<br>**Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](<../ATL105_Reference_Compendium.pdf#page=228>)<br><br>
**Detailed report:** [Main defect 4](<../mc2711_review2/MasterCard_Credit_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009730** (BR1_TS11_TC3)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only Variable Information Indicator value not in its documented valid values → declined"*<br>**Goal:** Variable Information Indicator value not in its documented valid values<br>**File:** `TD-TC-009730.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `3` + `020`<br>• **Account Number** = **`5174901109543833`**<br>• **Card Discretionary Block Data** = **`0928`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `051`.**<br>• Table `AAA` **Variable Information**: Length = **`003`**, Data = **`000`**<br>• Table `031` **Terminal Capability**: Length = **`002`**, Data = **`12`**<br>• Table `030` **Terminal Information**: Length = **`010`**, Data = **`0100000004`**<br>• Table `005` **POS Entry Mode**: Length = **`003`**, Data = **`328`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** Table 005 '328' says: 32 entry on a terminal with code 8 (contactless magnetic stripe read capability), which Appendix J note 1 reserves for a terminal with a contactless magstripe reader and no chip. Table 031 '12' says: hybrid reader: contact chip and contactless chip, so the terminal has a chip reader. Both cannot be true for the same terminal: a chip-capable terminal must send 1 (not 8), and a terminal without a chip cannot be 12. ⚠️<br>• **Actual** = `Table 005 = 328, Table 031 = 12` ⚠️<br>• **Expected** = Keep Table 005 = 328 and change Table 031 to 07, which means contactless magnetic stripe read (no contact or contactless chip). Use a separate RFID terminal, not the hybrid chip terminal used by the other test cases.<br><br>**Corrected version.** Keep the intended invalid indicator test separate from the capability mismatch; make Tables 005 and 031 describe the same certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-009730.json line 27](<../mastercard_Credit_27_11_24/test_data/TD-TC-009730.json#L27>) → Variable Information Data Segment (Segment 111) → `Table 005 and Table 031`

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

**Reported test data finding**<br>(The checker flags a four-character expiry on a chip transaction)<br>`D-13`

</td>
<td align="left" valign="top">

**The checker flags a four-character expiry on a chip transaction.**<br><br>**What the checker reports:** '0527' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. **Do not apply a blanket data correction; confirm the scenario/intent first.**<br><br>**Fix:** Confirm the chip-card content requirement with the source card before changing the expiry-only value.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](<../ATL105_Reference_Compendium.pdf#page=79>)<br><br>
**Detailed report:** [Main defect 5](<../mc2711_review2/MasterCard_Credit_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009724** (BR1_TS174_TC1)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only Required field Prompt Code sent empty → declined"*<br>**Goal:** Required field Prompt Code sent empty<br>**File:** `TD-TC-009724.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `070`.**<br>• **Information Byte** = **`0`**<br>• **Account Number** = **`5125756154372003`**<br>• **Card Discretionary Block Data** = **`0527`**<br>• **Pump/Lane Number** = **`01`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`VZ15598162001`**<br><br>**Step 3: Segment 102 (Product Code), Length `029`.**<br>• **ServiceLevel** = **`F`**<br>• **NumberofProducts** = **`01`**<br>• **ProductCode** = **`400`**<br>• **UnitofMeasure** = **`U`**<br>• **Quantity** = **`01`**<br>• **UnitPrice** = **`21500`**<br>• **ProductAmount** = **`1500`**<br><br>**Step 4: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **POS Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **Terminal Capability**: Length = **`002`**, Data = **`00`**<br>• Table `030` **Terminal Information**: Length = **`010`**, Data = **`1000000007`**<br><br>**Step 5: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0527' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. ⚠️<br>• **Actual** = `0527` ⚠️<br>• **Expected** = `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.<br><br>**Corrected version.** Confirm the chip-card content requirement with the source card before changing the expiry-only value.<br><br>**Check by hand:** step 1, [TD-TC-009724.json line 12](<../mastercard_Credit_27_11_24/test_data/TD-TC-009724.json#L12>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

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

**Reported test data finding**<br>(The checker flags an Authorization Only (AO) totals bucket as not Credit (CC))<br>`D-11`

</td>
<td align="left" valign="top">

**The checker flags an Authorization Only (AO) totals bucket as not Credit (CC).**<br><br>**What the checker reports:** 'AO  ' is not the CC bucket of a MasterCard Credit card.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. **Do not apply a blanket data correction; confirm the scenario/intent first.**<br><br>**Fix:** Review AO versus CC against the authorization-only flow; do not replace a valid AO bucket merely because the card is Mastercard Credit.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.365** (printed 13-32), Element 13 Card Label (Chapter 13): "Fixed length of four alphanumeric characters; left-aligned and space-filled" - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>**Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](<../ATL105_Reference_Compendium.pdf#page=60>)<br><br>
**Detailed report:** [Main defect 6](<../mc2711_review2/MasterCard_Credit_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009227** (BR1_TS11_TC24)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only approved → Totals Request<br>**File:** `TD-TC-009227.step1.auth-only.json`, `TD-TC-009227.step2.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-009227.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`083`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `3` + `020`<br>• **Account Number** = **`5184181462205852`**<br>• **Card Discretionary Block Data** = **`310720115388681`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **POS Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **Terminal Capability**: Length = **`002`**, Data = **`12`**<br>• Table `030` **Terminal Information**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-009227.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Card Label** = **`AO  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br>• **Grand Total** = **`00000000`**<br><br>**The question.** 'AO  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `AO  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** Review AO versus CC against the authorization-only flow; do not replace a valid AO bucket merely because the card is Mastercard Credit.<br><br>**Check by hand:** step 2, [TD-TC-009227.step2.totals.json line 20](<../mastercard_Credit_27_11_24/test_data/TD-TC-009227.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**3 TCs** (Data element)<br>TC-009749 → TD-TC-009749.json<br>TC-009751 → TD-TC-009751.json<br>TC-009807 → TD-TC-009807.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(A card-data length negative also changes the Account Number)<br>`D-09`

</td>
<td align="left" valign="top">

**A card-data length negative also changes the Account Number.**<br><br>'TOTALS REQUEST' fails the card-number check digit (Luhn).<br><br>**Review:** ❌ confirmed for this example.<br><br>**Fix:** Restore the financial request's test-card Account Number; change only the Card Discretionary Block Data length under test.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357>)<br>
**ATL105 2026-3, PDF p.356** (printed 13-23): definition of Element 2 Account Number (format, length and values) - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=356>)<br>**Compendium p.56**: Element 2 Account Number, the field in the compendium - [open compendium](<../ATL105_Reference_Compendium.pdf#page=56>)<br><br>
**Detailed report:** [Data element defect 1](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009749** (BRDE_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Card Discretionary Block Data one byte over its documented maximum length (51)"*<br>**Goal:** Card Discretionary Block Data one byte over its documented maximum length (51)<br>**File:** `TD-TC-009749.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `118`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`TOTALS REQUEST`** ❌<br>• **Card Discretionary Block Data** = **`AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **POS Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **Terminal Capability**: Length = **`002`**, Data = **`12`**<br>• Table `030` **Terminal Information**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** 'TOTALS REQUEST' fails the card-number check digit (Luhn). ❌<br>• **Actual** = `TOTALS REQUEST` ❌<br>• **Expected** = A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).<br><br>**Corrected version.** Restore the financial request's test-card Account Number; change only the Card Discretionary Block Data length under test.<br><br>**Check by hand:** step 1, [TD-TC-009749.json line 14](<../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009749.json#L14>) → Standard Message Data Segment (Segment 100) → `AccountNumber` - this is Element 2 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**1 TC** (Data element)<br>TC-009735 → TD-TC-009735.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(A positive Information Byte boundary test sends an invalid code)<br>`D-15`

</td>
<td align="left" valign="top">

**A positive Information Byte boundary test sends an invalid code.**<br><br>'A' is not a valid Information Byte (?, 0 or 1).<br><br>**Review:** ❌ confirmed for this example.<br><br>**Fix:** Use a documented one-character Information Byte (?, 0 or 1), not A.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.379** (printed 13-46), Element 44 Information Byte (Chapter 13): "0 Single-message transmission" - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=379>)<br>
**ATL105 2026-3, PDF p.379** (printed 13-46): definition of Element 44 Information Byte (format, length and values) - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=379>)<br>
**ELEM-A-RULE-063** (compendium p.80) [AI review]: "Information Byte (44) ∈ {? download, 0 single-message, 1 multimessage (line remains open)}. p13-46" - [open compendium](<../ATL105_Reference_Compendium.pdf#page=80>)<br><br>
**Detailed report:** [Data element defect 2](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009735** (BRDE_TS1_TC7)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Information Byte exactly at its documented maximum length (1 bytes) is accepted"*<br>**Goal:** Information Byte exactly at its documented maximum length (1 bytes) is accepted<br>**File:** `TD-TC-009735.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `083`.**<br>• **Information Byte** = **`A`** ❌<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5191233100426753`**<br>• **Card Discretionary Block Data** = **`290320120264017`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **POS Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **Terminal Capability**: Length = **`002`**, Data = **`12`**<br>• Table `030` **Terminal Information**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** 'A' is not a valid Information Byte (?, 0 or 1). ❌<br>• **Actual** = `A` ❌<br>• **Expected** = One documented character: `?`, `0` or `1`.<br><br>**Corrected version.** Use a documented one-character Information Byte (?, 0 or 1), not A.<br><br>**Check by hand:** step 1, [TD-TC-009735.json line 8](<../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009735.json#L8>) → Standard Message Data Segment (Segment 100) → `InformationByte` - this is Element 44 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**8 TCs** (Data element)<br>TC-009884 → TD-TC-009884.json<br>TC-009886 → TD-TC-009886.json<br>TC-009888 → TD-TC-009888.json<br>TC-009889 → TD-TC-009889.json<br>TC-009890 → TD-TC-009890.json<br>TC-009892 → TD-TC-009892.json<br>TC-009894 → TD-TC-009894.json<br>TC-009895 → TD-TC-009895.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(A Card Label length negative also leaves the total amount blank)<br>`D-09`

</td>
<td align="left" valign="top">

**A Card Label length negative also leaves the total amount blank.**<br><br>**What the checker reports:** '' Card Type Total Amount is required.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Keep the intended overlong Card Label; fill the unrelated required Card Type Total Amount.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.367** (printed 13-34), Element 15 Card Type Total Amount (Chapter 13): "Fixed length of eight digits with two assumed decimal places" - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=367>)<br>
**ATL105 2026-3, PDF p.367** (printed 13-34): definition of Element 15 Card Type Total Amount (format, length and values) - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=367>)<br>**Compendium p.61**: Element 15 Card Type Total Amount, the field in the compendium - [open compendium](<../ATL105_Reference_Compendium.pdf#page=61>)<br><br>
**Detailed report:** [Data element defect 3](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009884** (BRDE_TS6_TC15)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Card Label one byte over its documented maximum length (4)"*<br>**Goal:** Card Label one byte over its documented maximum length (4)<br>**File:** `TD-TC-009884.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 105 (Totals), Length `089`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Card Label** = **`AAAAA`**<br>• **Grand Total** = **`00000000`**<br><br>**The question.** '' Card Type Total Amount is required. ⚠️<br>• **Actual** = (empty) ⚠️<br>• **Expected** = A value that meets: Required.<br><br>**Corrected version.** Keep the intended overlong Card Label; fill the unrelated required Card Type Total Amount.<br><br>**Check by hand:** step 1, [TD-TC-009884.json line 5](<../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009884.json#L5>) → Totals Data Segment (Segment 105) → `CardTypeTotalAmount` - this is Element 15 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**7 TCs** (Data element)<br>TC-009884 → TD-TC-009884.json<br>TC-009886 → TD-TC-009886.json<br>TC-009888 → TD-TC-009888.json<br>TC-009889 → TD-TC-009889.json<br>TC-009898 → TD-TC-009898.json<br>TC-009900 → TD-TC-009900.json<br>TC-009902 → TD-TC-009902.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(A Card Label length negative also leaves the total count blank)<br>`D-09`

</td>
<td align="left" valign="top">

**A Card Label length negative also leaves the total count blank.**<br><br>**What the checker reports:** '' Card Type Total Count is required.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Keep the intended overlong Card Label; fill the unrelated required Card Type Total Count.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.368** (printed 13-35), Element 16 Card Type Total Count (Chapter 13): "Fixed length of five digits" - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=368>)<br>
**ATL105 2026-3, PDF p.368** (printed 13-35), Element 16 Card Type Total Count (Chapter 13): "Valid Codes/Values: 00001–99999" - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=368>)<br>**Compendium p.61**: Element 16 Card Type Total Count, the field in the compendium - [open compendium](<../ATL105_Reference_Compendium.pdf#page=61>)<br><br>
**Detailed report:** [Data element defect 4](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009884** (BRDE_TS6_TC15)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Card Label one byte over its documented maximum length (4)"*<br>**Goal:** Card Label one byte over its documented maximum length (4)<br>**File:** `TD-TC-009884.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 105 (Totals), Length `089`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Card Label** = **`AAAAA`**<br>• **Grand Total** = **`00000000`**<br><br>**The question.** '' Card Type Total Count is required. ⚠️<br>• **Actual** = (empty) ⚠️<br>• **Expected** = A value that meets: Required.<br><br>**Corrected version.** Keep the intended overlong Card Label; fill the unrelated required Card Type Total Count.<br><br>**Check by hand:** step 1, [TD-TC-009884.json line 5](<../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009884.json#L5>) → Totals Data Segment (Segment 105) → `CardTypeTotalCount` - this is Element 16 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**7 TCs** (Data element)<br>TC-009890 → TD-TC-009890.json<br>TC-009892 → TD-TC-009892.json<br>TC-009894 → TD-TC-009894.json<br>TC-009895 → TD-TC-009895.json<br>TC-009898 → TD-TC-009898.json<br>TC-009900 → TD-TC-009900.json<br>TC-009902 → TD-TC-009902.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(A total-count length negative also leaves the Card Label blank)<br>`D-09`

</td>
<td align="left" valign="top">

**A total-count length negative also leaves the Card Label blank.**<br><br>**What the checker reports:** '' Card Label is required.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Keep the intended overlong count; fill the unrelated required Card Label.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.365** (printed 13-32), Element 13 Card Label (Chapter 13): "Fixed length of four alphanumeric characters; left-aligned and space-filled" - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>**Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](<../ATL105_Reference_Compendium.pdf#page=60>)<br><br>
**Detailed report:** [Data element defect 5](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009890** (BRDE_TS6_TC17)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Card Type Total Count one byte over its documented maximum length (5)"*<br>**Goal:** Card Type Total Count one byte over its documented maximum length (5)<br>**File:** `TD-TC-009890.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 105 (Totals), Length `090`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Card Type Total Count** = **`000000`**<br>• **Grand Total** = **`00000000`**<br><br>**The question.** '' Card Label is required. ⚠️<br>• **Actual** = (empty) ⚠️<br>• **Expected** = A value that meets: Required.<br><br>**Corrected version.** Keep the intended overlong count; fill the unrelated required Card Label.<br><br>**Check by hand:** step 1, [TD-TC-009890.json line 5](<../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009890.json#L5>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**6 TCs** (Data element)<br>TC-010368 → TD-TC-010368.json<br>TC-010373 → TD-TC-010373.json<br>TC-010378 → TD-TC-010378.json<br>TC-010383 → TD-TC-010383.json<br>TC-010388 → TD-TC-010388.json<br>TC-010393 → TD-TC-010393.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The checker expects full-track entry mode instead of partial-track entry mode)<br>`D-09`

</td>
<td align="left" valign="top">

**The checker expects full-track entry mode instead of partial-track entry mode.**<br><br>**What the checker reports:** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. **Do not apply a blanket data correction; confirm the scenario/intent first.**<br><br>**Fix:** Confirm whether this scenario requires full or partial track data; do not assume that valid entry mode 02 must always be replaced by 90.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.548** (printed Appendix I-6), Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005): "Point-of-Service Entry Mode Information" - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548>)<br>
**ATL105 2026-3, PDF p.631** (printed Appendix J-1), Appendix J. Valid Point-of-Service Entry Mode Codes: "02 Magnetic stripe read with partial track data" - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=631>)<br>**Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](<../ATL105_Reference_Compendium.pdf#page=228>)<br><br>
**Detailed report:** [Data element defect 6](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010368** (BRDE_TS30_TC11)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Message structure: Required field Information Byte omitted (Authorization Only)"*<br>**Goal:** Required field Information Byte omitted (Authorization Only)<br>**File:** `TD-TC-010368.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `082`.**<br>• **Information Byte** = **empty**<br>• **Prompt Code** = `3` + `020`<br>• **Account Number** = **`5130936528499657`**<br>• **Card Discretionary Block Data** = **`300310190983146`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `026`.**<br>• Table `005` **POS Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **Terminal Capability**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = Resolve whether this particular scenario needs full track (`90`) or partial track (`02`).<br><br>**Corrected version.** Confirm whether this scenario requires full or partial track data; do not assume that valid entry mode 02 must always be replaced by 90.<br><br>**Check by hand:** step 1, [TD-TC-010368.json line 27](<../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-010368.json#L27>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**3 TCs** (Data element)<br>TC-009981 → TD-TC-009981.json<br>TC-009982 → TD-TC-009982.json<br>TC-009983 → TD-TC-009983.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The oversized table data has no declared table length)<br>`D-09`

</td>
<td align="left" valign="top">

**The oversized table data has no declared table length.**<br><br>**What the checker reports:** '' is declared, but the table data 'A repeated 983 times' is 983 characters long.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Keep the intended oversized data; declare its actual table length as 983.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.243** (printed 12-29), Section 12.10 Variable Information Data Segment: "Identifies the length of Variable Information (Element No. 113)." - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243>)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243>)<br>**Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](<../ATL105_Reference_Compendium.pdf#page=228>)<br><br>
**Detailed report:** [Data element defect 7](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009981** (BRDE_TS10_TC3)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment: Variable Information one byte over its documented maximum length"*<br>**Goal:** Variable Information one byte over its documented maximum length (982)<br>**File:** `TD-TC-009981.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5194112665756134`**<br>• **Card Discretionary Block Data** = **`300520194983167`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `1019`.**<br>• Table `005` **POS Entry Mode**: Length = **empty**, Data = **`AAAA…A`** (983 characters)<br>• Table `031` **Terminal Capability**: Length = **`002`**, Data = **`12`**<br>• Table `030` **Terminal Information**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '' is declared, but the table data 'A repeated 983 times' is 983 characters long. ⚠️<br>• **Actual** = (empty) ⚠️<br>• **Expected** = 983<br><br>**Corrected version.** Keep the intended oversized data; declare its actual table length as 983.<br><br>**Check by hand:** step 1, [TD-TC-009981.json line 27](<../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009981.json#L27>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**3 TCs** (Data element)<br>TC-009987 → TD-TC-009987.json<br>TC-009988 → TD-TC-009988.json<br>TC-010364 → TD-TC-010364.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(A stored-card indicator negative also omits Table 030)<br>`D-09`

</td>
<td align="left" valign="top">

**A stored-card indicator negative also omits Table 030.**<br><br>**What the checker reports:** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Restore Table 030 for the certified terminal while preserving the one indicator deliberately under test.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.561** (printed Appendix I-19), Appendix I. Variable Information Data Layouts - POS Condition Code (Table 030): "Required for all EMV transactions, all internet based transactions (Ex: Mobile Commerce, ecommerce and In App), and all Credential on File transactions." - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=561>)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243>)<br>**Compendium p.232**: Table 030 POS Condition Code, the table in the compendium - [open compendium](<../ATL105_Reference_Compendium.pdf#page=232>)<br><br>
**Detailed report:** [Data element defect 8](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009987** (BRDE_TS10_TC19)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment: POS Additional Information Indicator - Initial/Credential on File Indicator (Sub Table 08): code 'X' outside its documented valid codes I/C"*<br>**Goal:** Table 032 POS Additional Information Indicator - Initial/Credential on File Indicator (Sub Table 08): code 'X' outside its documented valid codes I/C<br>**File:** `TD-TC-009987.json`, status `requires_review`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5111617801756095`**<br>• **Card Discretionary Block Data** = **`1229`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `038`.**<br>• Table `005` **POS Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `032` **POS Additional Information**: Length = **`006`**, Data = **`08001X`**<br>• Table `031` **Terminal Capability**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 032, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Restore Table 030 for the certified terminal while preserving the one indicator deliberately under test.<br><br>**Check by hand:** step 1, [TD-TC-009987.json line 27](<../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009987.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**2 TCs** (Data element)<br>TC-009805 → TD-TC-009805.json<br>TC-009806 → TD-TC-009806.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(A segment-length negative also sends an Approval Number on a purchase)<br>`D-09`

</td>
<td align="left" valign="top">

**A segment-length negative also sends an Approval Number on a purchase.**<br><br>**What the checker reports:** '0CI2N6' is sent on a purchase, which makes it preauthorized, so BUYPASS does not go out for authorization.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Remove the unrelated Approval Number from the purchase; preserve the intended segment-length violation.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.361** (printed 13-28), Element 5 Approval Number (Chapter 13): "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=361>)<br>
**ATL105 2026-3, PDF p.361** (printed 13-28): definition of Element 5 Approval Number (format, length and values) - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=361>)<br>**Compendium p.58**: Element 5 Approval Number, the field in the compendium - [open compendium](<../ATL105_Reference_Compendium.pdf#page=58>)<br><br>
**Detailed report:** [Data element defect 9](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009805** (BRDE_TS1_TC93)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Segment Length one more than its rendered bytes"*<br>**Goal:** Segment 100 Segment Length one more than its rendered bytes<br>**File:** `TD-TC-009805.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `140`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5147295465216009`**<br>• **Card Discretionary Block Data** = **`310920107515544`**<br>• **EncryptedPINBlockData** = **`159B7473F748D976BBDA563A04B1182C240B`**<br>• **Pump/Lane Number** = **`1`**<br>• **Fuel Purchase Amount** = **`1`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Tax Amount** = **`1`**<br>• **Approval Number** = **`0CI2N6`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **POS Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **Terminal Capability**: Length = **`002`**, Data = **`12`**<br>• Table `030` **Terminal Information**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0CI2N6' is sent on a purchase, which makes it preauthorized, so BUYPASS does not go out for authorization. ⚠️<br>• **Actual** = `0CI2N6` ⚠️<br>• **Expected** = A value that meets: Not sent on a purchase.<br><br>**Corrected version.** Remove the unrelated Approval Number from the purchase; preserve the intended segment-length violation.<br><br>**Check by hand:** step 1, [TD-TC-009805.json line 23](<../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009805.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**2 TCs** (Data element)<br>TC-009987 → TD-TC-009987.json<br>TC-009988 → TD-TC-009988.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(A stored-card negative has additional missing credential indicators)<br>`D-09`

</td>
<td align="left" valign="top">

**A stored-card negative has additional missing credential indicators.**<br><br>**What the checker reports:** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Restore the unrelated required credential indicators without correcting the one indicator deliberately under test.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.568** (printed Appendix I-26), Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08: "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=568>)<br>
**ATL105 2026-3, PDF p.583** (printed Appendix I-41), Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02: "This field is required for all subsequent Credential on File transactions." - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=583>)<br><br>
**Detailed report:** [Data element defect 10](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009987** (BRDE_TS10_TC19)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment: POS Additional Information Indicator - Initial/Credential on File Indicator (Sub Table 08): code 'X' outside its documented valid codes I/C"*<br>**Goal:** Table 032 POS Additional Information Indicator - Initial/Credential on File Indicator (Sub Table 08): code 'X' outside its documented valid codes I/C<br>**File:** `TD-TC-009987.json`, status `requires_review`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5111617801756095`**<br>• **Card Discretionary Block Data** = **`1229`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `038`.**<br>• Table `005` **POS Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `032` **POS Additional Information**: Length = **`006`**, Data = **`08001X`**<br>• Table `031` **Terminal Capability**: Length = **`002`**, Data = **`12`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 032, 031` ⚠️<br>• **Expected** = Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Restore the unrelated required credential indicators without correcting the one indicator deliberately under test.<br><br>**Check by hand:** step 1, [TD-TC-009987.json line 27](<../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009987.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**1 TC** (Data element)<br>TC-010451 → TD-TC-010451.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The checker flags the contents of a Totals Request)<br>`D-09`

</td>
<td align="left" valign="top">

**The checker flags the contents of a Totals Request.**<br><br>**What the checker reports:** A Totals Request contains Data Section 1 and the Totals Data Segment (105) only.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. **Do not apply a blanket data correction; confirm the scenario/intent first.**<br><br>**Fix:** Check the deliberate missing-Segment-105 objective first; do not repair the segment omission that the negative test is meant to exercise.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.175** (printed 11-15), Section 11.4.1.1 Totals Request: "Note: Totals Request messages do not contain Data Section No. 2 [Standard Message Data Segment (Data Segment No. 100)]." - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=175>)<br><br>
**Detailed report:** [Data element defect 11](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010451** (BRDE_TS32_TC6)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Totals Request – Message structure: required Totals Data Segment omitted"*<br>**Goal:** required segment 105 Totals Data Segment omitted<br>**File:** `TD-TC-010451.json`, status `ready`<br><br>**Step 1: Message type.** `Totals Request`, version **`ATL105`**, **Number of Segments** = **`(not supplied)`** (Segments none). ⚠️ (count needs review)<br><br>**The question.** A Totals Request contains Data Section 1 and the Totals Data Segment (105) only. ⚠️<br>• **Actual** = `(none)` ⚠️<br>• **Expected** = Send only the Totals Data Segment.<br><br>**Corrected version.** Check the deliberate missing-Segment-105 objective first; do not repair the segment omission that the negative test is meant to exercise.<br><br>**Check by hand:** TD-TC-010451.json

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**31 TC** (Data element)<br>TC-009744 → TD-TC-009744.json<br>TC-009745 → TD-TC-009745.json<br>TC-009746 → TD-TC-009746.json<br>TC-009748 → TD-TC-009748.json<br>TC-009814 → TD-TC-009814.json<br>TC-009815 → TD-TC-009815.json<br>TC-009816 → TD-TC-009816.json<br>TC-009817 → TD-TC-009817.json<br>TC-009818 → TD-TC-009818.json<br>TC-009819 → TD-TC-009819.json<br>TC-009969 → TD-TC-009969.json<br>TC-009970 → TD-TC-009970.json<br>TC-009971 → TD-TC-009971.json<br>TC-009972 → TD-TC-009972.json<br>TC-009983 → TD-TC-009983.json<br>TC-010356 → TD-TC-010356.json<br>TC-010357 → TD-TC-010357.json<br>TC-010378 → TD-TC-010378.json<br>TC-010379 → TD-TC-010379.json<br>TC-010380 → TD-TC-010380.json<br>TC-010383 → TD-TC-010383.json<br>TC-010384 → TD-TC-010384.json<br>TC-010385 → TD-TC-010385.json<br>TC-010400 → TD-TC-010400.json<br>TC-010401 → TD-TC-010401.json<br>TC-010422 → TD-TC-010422.json<br>TC-010423 → TD-TC-010423.json<br>TC-010424 → TD-TC-010424.json<br>TC-010425 → TD-TC-010425.json<br>TC-010426 → TD-TC-010426.json<br>TC-010427 → TD-TC-010427.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The checker flags expiry-only card data in an EMV negative test)<br>`D-13`

</td>
<td align="left" valign="top">

**The checker flags expiry-only card data in an EMV negative test.**<br><br>**What the checker reports:** '1029' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. **Do not apply a blanket data correction; confirm the scenario/intent first.**<br><br>**Fix:** Obtain a direct EMV/source-card basis before changing this value; the reviewed example remains an SME question.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](<../ATL105_Reference_Compendium.pdf#page=79>)<br><br>
**Detailed report:** [Data element defect 12](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009744** (BRDE_TS1_TC39)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Prompt Code contains a character outside its character type (AN)"*<br>**Goal:** Prompt Code contains a character outside its character type (AN)<br>**File:** `TD-TC-009744.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `A` + `AA#`<br>• **Account Number** = **`5107604243899952`**<br>• **Card Discretionary Block Data** = **`1029`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **POS Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **Terminal Capability**: Length = **`002`**, Data = **`12`**<br>• Table `030` **Terminal Information**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '1029' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. ⚠️<br>• **Actual** = `1029` ⚠️<br>• **Expected** = `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.<br><br>**Corrected version.** Obtain a direct EMV/source-card basis before changing this value; the reviewed example remains an SME question.<br><br>**Check by hand:** step 1, [TD-TC-009744.json line 15](<../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009744.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**21 TC** (Data element)<br>TC-009740 → TD-TC-009740.json<br>TC-009747 → TD-TC-009747.json<br>TC-009750 → TD-TC-009750.json<br>TC-009756 → TD-TC-009756.json<br>TC-009762 → TD-TC-009762.json<br>TC-009768 → TD-TC-009768.json<br>TC-009773 → TD-TC-009773.json<br>TC-009780 → TD-TC-009780.json<br>TC-009833 → TD-TC-009833.json<br>TC-009914 → TD-TC-009914.json<br>TC-009957 → TD-TC-009957.json<br>TC-010008 → TD-TC-010008.json<br>TC-010047 → TD-TC-010047.json<br>TC-010099 → TD-TC-010099.json<br>TC-010167 → TD-TC-010167.json<br>TC-010248 → TD-TC-010248.json<br>TC-010282 → TD-TC-010282.json<br>TC-010288 → TD-TC-010288.json<br>TC-010310 → TD-TC-010310.json<br>TC-010316 → TD-TC-010316.json<br>TC-010336 → TD-TC-010336.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The maximum-length Terminal Identifier test does not reach 22 characters)<br>`D-15`

</td>
<td align="left" valign="top">

**The maximum-length Terminal Identifier test does not reach 22 characters.**<br><br>**What the checker reports:** The test is meant to send Terminal Identifier at exactly 22 characters, but 'JX41894821001' has 13, so the boundary is not tested.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Supply an approved 22-character test value, or drop this exact-maximum boundary if no such value can be approved.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.410** (printed 13-77): definition of Element 102 Terminal Identifier (format, length and values) - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br>**Compendium p.75**: Element 102 Terminal Identifier, the field in the compendium - [open compendium](<../ATL105_Reference_Compendium.pdf#page=75>)<br><br>
**Detailed report:** [Data element defect 14](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p14>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009740** (BRDE_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted"*<br>**Goal:** Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted<br>**File:** `TD-TC-009740.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5146671598291674`**<br>• **Card Discretionary Block Data** = **`300120126202517`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **POS Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **Terminal Capability**: Length = **`002`**, Data = **`12`**<br>• Table `030` **Terminal Information**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test is meant to send Terminal Identifier at exactly 22 characters, but 'JX41894821001' has 13, so the boundary is not tested. ⚠️<br>• **Actual** = `JX41894821001` ⚠️<br>• **Expected** = A valid Terminal Identifier of exactly 22 characters, or drop the test if no such value can be approved.<br><br>**Corrected version.** Supply an approved 22-character test value, or drop this exact-maximum boundary if no such value can be approved.<br><br>**Check by hand:** step 1, [TD-TC-009740.json line 9](<../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009740.json#L9>) → Standard Message Data Segment (Segment 100) → `TerminalIdentifier` - this is Element 102 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**2 TCs** (Data element)<br>TC-009765 → TD-TC-009765.json<br>TC-009766 → TD-TC-009766.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The minimum Fuel Amount is padded to more characters than allowed)<br>`D-15`

</td>
<td align="left" valign="top">

**The minimum Fuel Amount is padded to more characters than allowed.**<br><br>**What the checker reports:** '00000001' is 8 characters long; the field allows at most 7.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Represent the minimum amount within the field's seven-character limit rather than padding it to eight characters.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.378** (printed 13-45), Element 41 Fuel Purchase Amount (Chapter 13): "Representation: Variable length of up to eight digits with two assumed decimal places" - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=378>)<br>
**ATL105 2026-3, PDF p.378** (printed 13-45), Element 41 Fuel Purchase Amount (Chapter 13): "Included on any transactions with fuel sales." - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=378>)<br>**Compendium p.64**: Element 41 Fuel Purchase Amount, the field in the compendium - [open compendium](<../ATL105_Reference_Compendium.pdf#page=64>)<br><br>
**Detailed report:** [Data element defect 15](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p15>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009765** (BRDE_TS1_TC74)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Fuel Purchase Amount exactly at its documented range minimum (1-99999999) is accepted"*<br>**Goal:** Fuel Purchase Amount exactly at its documented range minimum (1-99999999) is accepted<br>**File:** `TD-TC-009765.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `091`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5134170024635947`**<br>• **Card Discretionary Block Data** = **`280420179414247`**<br>• **Fuel Purchase Amount** = **`00000001`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **POS Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **Terminal Capability**: Length = **`002`**, Data = **`12`**<br>• Table `030` **Terminal Information**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '00000001' is 8 characters long; the field allows at most 7. ⚠️<br>• **Actual** = `00000001` ⚠️<br>• **Expected** = A value that meets: N, variable length 7 with two assumed decimals: '00000001' = $0.01.<br><br>**Corrected version.** Represent the minimum amount within the field's seven-character limit rather than padding it to eight characters.<br><br>**Check by hand:** step 1, [TD-TC-009765.json line 18](<../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009765.json#L18>) → Standard Message Data Segment (Segment 100) → `FuelPurchaseAmount` - this is Element 41 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**2 TCs** (Data element)<br>TC-009777 → TD-TC-009777.json<br>TC-009778 → TD-TC-009778.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The minimum Tax Amount is padded to more characters than allowed)<br>`D-15`

</td>
<td align="left" valign="top">

**The minimum Tax Amount is padded to more characters than allowed.**<br><br>**What the checker reports:** '00000001' is 8 characters long; the field allows at most 7.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Represent the minimum amount within the field's seven-character limit rather than padding it to eight characters.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.408** (printed 13-75), Element 99 Tax Amount (Chapter 13): "Identifies the transaction tax amount in Data Segment No. 100, Standard Message Data Segment." - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=408>)<br>
**ATL105 2026-3, PDF p.408** (printed 13-75): definition of Element 99 Tax Amount (format, length and values) - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=408>)<br>**Compendium p.75**: Element 99 Tax Amount, the field in the compendium - [open compendium](<../ATL105_Reference_Compendium.pdf#page=75>)<br><br>
**Detailed report:** [Data element defect 16](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p16>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009777** (BRDE_TS1_TC81)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Tax Amount exactly at its documented range minimum (1-9999999) is accepted"*<br>**Goal:** Tax Amount exactly at its documented range minimum (1-9999999) is accepted<br>**File:** `TD-TC-009777.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `091`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5129087167350943`**<br>• **Card Discretionary Block Data** = **`300520102985107`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Tax Amount** = **`00000001`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **POS Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **Terminal Capability**: Length = **`002`**, Data = **`12`**<br>• Table `030` **Terminal Information**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '00000001' is 8 characters long; the field allows at most 7. ⚠️<br>• **Actual** = `00000001` ⚠️<br>• **Expected** = A value that meets: N, variable length 7 with two assumed decimals: '00000001' = $0.01.<br><br>**Corrected version.** Represent the minimum amount within the field's seven-character limit rather than padding it to eight characters.<br><br>**Check by hand:** step 1, [TD-TC-009777.json line 20](<../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009777.json#L20>) → Standard Message Data Segment (Segment 100) → `TaxAmount` - this is Element 99 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**2 TCs** (Data element)<br>TC-009979 → TD-TC-009979.json<br>TC-009980 → TD-TC-009980.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(A positive table-length test changes the chip entry mode to 00)<br>`D-15`

</td>
<td align="left" valign="top">

**A positive table-length test changes the chip entry mode to 00.**<br><br>**What the checker reports:** '000' has entry mode '00', which does not fit the EMV_CONTACT scenario (expected 05).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Restore the valid chip-entry context while leaving the table-length boundary under test intact.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.548** (printed Appendix I-6), Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005): "Point-of-Service Entry Mode Information" - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548>)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243>)<br>**Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](<../ATL105_Reference_Compendium.pdf#page=228>)<br><br>
**Detailed report:** [Data element defect 17](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p17>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009979** (BRDE_TS10_TC24)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment: Variable Information Length exactly at its documented range minimum (001-999) is accepted"*<br>**Goal:** Variable Information Length exactly at its documented range minimum (001-999) is accepted<br>**File:** `TD-TC-009979.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5197823070602153`**<br>• **Card Discretionary Block Data** = **`320820155385810`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **POS Entry Mode**: Length = **`003`**, Data = **`000`**<br>• Table `031` **Terminal Capability**: Length = **`002`**, Data = **`12`**<br>• Table `030` **Terminal Information**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '000' has entry mode '00', which does not fit the EMV_CONTACT scenario (expected 05). ⚠️<br>• **Actual** = `000` ⚠️<br>• **Expected** = A valid chip-entry context (the checker expects `05`); preserve the table-length boundary.<br><br>**Corrected version.** Restore the valid chip-entry context while leaving the table-length boundary under test intact.<br><br>**Check by hand:** step 1, [TD-TC-009979.json line 27](<../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009979.json#L27>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**1 TC** (Data element)<br>TC-009771 → TD-TC-009771.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The minimum Nonfuel Amount is padded to more characters than allowed)<br>`D-15`

</td>
<td align="left" valign="top">

**The minimum Nonfuel Amount is padded to more characters than allowed.**<br><br>**What the checker reports:** '00000001' is 8 characters long; the field allows at most 7.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Represent the minimum Mastercard Nonfuel Amount within seven characters.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.386** (printed 13-53), Element 58 Nonfuel Amount (Chapter 13): "A maximum length of 7 bytes is allowed for all other card types." - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=386>)<br>
**ATL105 2026-3, PDF p.386** (printed 13-53): definition of Element 58 Nonfuel Amount (format, length and values) - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=386>)<br>**Compendium p.67**: Element 58 Nonfuel Amount, the field in the compendium - [open compendium](<../ATL105_Reference_Compendium.pdf#page=67>)<br><br>
**Detailed report:** [Data element defect 18](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p18>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009771** (BRDE_TS1_TC75)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Nonfuel Amount exactly at its documented range minimum (1-99999999) is accepted"*<br>**Goal:** Nonfuel Amount exactly at its documented range minimum (1-99999999) is accepted<br>**File:** `TD-TC-009771.json`, status `blocked_verification`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `087`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5114711194843284`**<br>• **Card Discretionary Block Data** = **`290520187355603`**<br>• **Nonfuel Amount** = **`00000001`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **POS Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **Terminal Capability**: Length = **`002`**, Data = **`12`**<br>• Table `030` **Terminal Information**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '00000001' is 8 characters long; the field allows at most 7. ⚠️<br>• **Actual** = `00000001` ⚠️<br>• **Expected** = A value that meets: Digits only, at most 7 for MasterCard (8 only for Amex): '00000001' = $0.01.<br><br>**Corrected version.** Represent the minimum Mastercard Nonfuel Amount within seven characters.<br><br>**Check by hand:** step 1, [TD-TC-009771.json line 19](<../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009771.json#L19>) → Standard Message Data Segment (Segment 100) → `NonfuelAmount` - this is Element 58 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**1 TC** (Data element)<br>TC-009771 → TD-TC-009771.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The Nonfuel Amount breaks the test case's own maximum-length assertion)<br>`D-15`

</td>
<td align="left" valign="top">

**The Nonfuel Amount breaks the test case's own maximum-length assertion.**<br><br>**What the checker reports:** The test case asserts 'Nonfuel Amount maximum length 7 for this network (p.393: A maximum length of 7 bytes is allowed for all other card types.)' (value_length_max, expect hold), but in the test data: Nonfuel Amount '00000001' has 8 characters, maximum 7.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Make the data satisfy the seven-character assertion, or correct an incorrect assertion using its specification basis.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Data element defect 19](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p19>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009771** (BRDE_TS1_TC75)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Nonfuel Amount exactly at its documented range minimum (1-99999999) is accepted"*<br>**Goal:** Nonfuel Amount exactly at its documented range minimum (1-99999999) is accepted<br>**File:** `TD-TC-009771.json`, status `blocked_verification`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `087`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5114711194843284`**<br>• **Card Discretionary Block Data** = **`290520187355603`**<br>• **Nonfuel Amount** = **`00000001`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **POS Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **Terminal Capability**: Length = **`002`**, Data = **`12`**<br>• Table `030` **Terminal Information**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case asserts 'Nonfuel Amount maximum length 7 for this network (p.393: A maximum length of 7 bytes is allowed for all other card types.)' (value_length_max, expect hold), but in the test data: Nonfuel Amount '00000001' has 8 characters, maximum 7. ⚠️<br>• **Actual** = `rule_checks LEG-NONFUEL-AMOUNT-MAX-LENGTH (step 1)` = `null` ⚠️<br>• **Expected** = Correct the test data (or the rule check) so that the assertion holds.<br><br>**Corrected version.** Make the data satisfy the seven-character assertion, or correct an incorrect assertion using its specification basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 39](<../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L39>)) → `rule_checks LEG-NONFUEL-AMOUNT-MAX-LENGTH (step 1)`

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**1 TC** (Data element)<br>TC-009828 → TD-TC-009828.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(A positive Totals Information Byte test sends an invalid code)<br>`D-15`

</td>
<td align="left" valign="top">

**A positive Totals Information Byte test sends an invalid code.**<br><br>**What the checker reports:** 'A' is not a valid Information Byte (?, 0 or 1).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Use a documented Information Byte (?, 0 or 1) for this positive test.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.379** (printed 13-46), Element 44 Information Byte (Chapter 13): "0 Single-message transmission" - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=379>)<br>
**ATL105 2026-3, PDF p.379** (printed 13-46): definition of Element 44 Information Byte (format, length and values) - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=379>)<br>**Compendium p.65**: Element 44 Information Byte, the field in the compendium - [open compendium](<../ATL105_Reference_Compendium.pdf#page=65>)<br><br>
**Detailed report:** [Data element defect 20](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p20>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009828** (BRDE_TS6_TC9)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Information Byte exactly at its documented maximum length (1 bytes) is accepted"*<br>**Goal:** Information Byte exactly at its documented maximum length (1 bytes) is accepted<br>**File:** `TD-TC-009828.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 105 (Totals), Length `084`.**<br>• **Information Byte** = **`A`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br><br>**The question.** 'A' is not a valid Information Byte (?, 0 or 1). ⚠️<br>• **Actual** = `A` ⚠️<br>• **Expected** = One documented character: `?`, `0` or `1`.<br><br>**Corrected version.** Use a documented Information Byte (?, 0 or 1) for this positive test.<br><br>**Check by hand:** step 1, [TD-TC-009828.json line 8](<../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009828.json#L8>) → Totals Data Segment (Segment 105) → `InformationByte` - this is Element 44 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**1 TC** (Data element)<br>TC-009845 → TD-TC-009845.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(A positive Totals Date test sends neither a date nor a documented date code)<br>`D-15`

</td>
<td align="left" valign="top">

**A positive Totals Date test sends neither a date nor a documented date code.**<br><br>**What the checker reports:** '000000' is neither a valid MMDDYY date nor a Totals Date code (111111-555555, 999999).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Use a documented valid date or Totals Date code; six characters alone do not make 000000 valid.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.412** (printed 13-79), Element 105 Totals Date (Chapter 13): "Fixed length of six digits" - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=412>)<br>
**ATL105 2026-3, PDF p.412** (printed 13-79): definition of Element 105 Totals Date (format, length and values) - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=412>)<br>**Compendium p.76**: Element 105 Totals Date, the field in the compendium - [open compendium](<../ATL105_Reference_Compendium.pdf#page=76>)<br><br>
**Detailed report:** [Data element defect 21](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p21>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009845** (BRDE_TS6_TC14)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Totals Date exactly at its documented maximum length (6 bytes) is accepted"*<br>**Goal:** Totals Date exactly at its documented maximum length (6 bytes) is accepted<br>**File:** `TD-TC-009845.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 105 (Totals), Length `084`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`000000`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br><br>**The question.** '000000' is neither a valid MMDDYY date nor a Totals Date code (111111-555555, 999999). ⚠️<br>• **Actual** = `000000` ⚠️<br>• **Expected** = A valid MMDDYY date or a documented Totals Date code, not `000000`.<br><br>**Corrected version.** Use a documented valid date or Totals Date code; six characters alone do not make 000000 valid.<br><br>**Check by hand:** step 1, [TD-TC-009845.json line 13](<../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009845.json#L13>) → Totals Data Segment (Segment 105) → `TotalsDate` - this is Element 105 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**1 TC** (Data element)<br>TC-010203 → TD-TC-010203.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(A positive EMV indicator test sends 000 instead of 001)<br>`D-15`

</td>
<td align="left" valign="top">

**A positive EMV indicator test sends 000 instead of 001.**<br><br>**What the checker reports:** '000' is not a listed code (001 = EMV table data).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Send the listed EMV table-data indicator 001 for this positive test.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.472** (printed 13-139), Element 191 EMV Additional Information Indicator (Chapter 13): "001 EMV table data" - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=472>)<br>
**ATL105 2026-3, PDF p.472** (printed 13-139): definition of Element 191 EMV Additional Information Indicator (format, length and values) - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=472>)<br>**Compendium p.168**: Element 191 EMV Additional Information Indicator, the field in the compendium - [open compendium](<../ATL105_Reference_Compendium.pdf#page=168>)<br><br>
**Detailed report:** [Data element defect 22](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p22>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010203** (BRDE_TS17_TC3)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: EMV Additional Information Indicator exactly at its documented maximum length (3 bytes) is accepted"*<br>**Goal:** EMV Additional Information Indicator exactly at its documented maximum length (3 bytes) is accepted<br>**File:** `TD-TC-010203.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5153847412323972`**<br>• **Card Discretionary Block Data** = **`271120170473892`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **POS Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **Terminal Capability**: Length = **`002`**, Data = **`12`**<br>• Table `030` **Terminal Information**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `1182`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`000`**<br>• **EMV Additional Information** = `XPXZRQBX814S3CAQ0ZNJ63H6…C5K8MMTF` (984 characters; full value in the linked file)<br><br>**The question.** '000' is not a listed code (001 = EMV table data). ⚠️<br>• **Actual** = `000` ⚠️<br>• **Expected** = 001<br><br>**Corrected version.** Send the listed EMV table-data indicator 001 for this positive test.<br><br>**Check by hand:** step 1, [TD-TC-010203.json line 55](<../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-010203.json#L55>) → EMV Request Data Segment (Segment 130) → `EMVAdditionalInformationIndicator` - this is Element 191 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**6 TCs** (Data element)<br>TC-009759 → TD-TC-009759.json<br>TC-009760 → TD-TC-009760.json<br>TC-009766 → TD-TC-009766.json<br>TC-009798 → TD-TC-009798.json<br>TC-010361 → TD-TC-010361.json<br>TC-010410 → TD-TC-010410.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The checker flags a Pump/Lane Number on a non-petroleum merchant)<br>`D-02`

</td>
<td align="left" valign="top">

**The checker flags a Pump/Lane Number on a non-petroleum merchant.**<br><br>**What the checker reports:** Pump/Lane Number '01' at a general (non-petroleum) merchant.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. **Do not apply a blanket data correction; confirm the scenario/intent first.**<br><br>**Fix:** Verify the conditional Pump/Lane requirement for this merchant before changing the data.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.222** (printed 12-8), Section 12.1 Standard Message Data Segment: "Identifies the local date and local time of the preauthorized transaction." - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=222>)<br>
**ATL105 2026-3, PDF p.220** (printed 12-6): definition of Segment 100 12.1 Standard Message Data Segment (format, length and values) - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=220>)<br>
**ELEM-A-RULE-026** (compendium p.79): "Approval Number present in a Purchase Request → treated as preauthorized; BUYPASS does not seek authorization. p13-28" - [open compendium](<../ATL105_Reference_Compendium.pdf#page=79>)<br><br>
**Detailed report:** [Data element defect 23](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p23>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009759** (BRDE_TS1_TC77)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Pump/Lane Number exactly at its documented range minimum (1-99) is accepted"*<br>**Goal:** Pump/Lane Number exactly at its documented range minimum (1-99) is accepted<br>**File:** `TD-TC-009759.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `085`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5109524844424299`**<br>• **Card Discretionary Block Data** = **`290320197128619`**<br>• **Pump/Lane Number** = **`01`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **POS Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **Terminal Capability**: Length = **`002`**, Data = **`12`**<br>• Table `030` **Terminal Information**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** Pump/Lane Number '01' at a general (non-petroleum) merchant. ⚠️<br>• **Actual** = Pump/Lane Number '01' at a general (non-petroleum) merchant ⚠️<br>• **Expected** = Send conditional fields only when their condition holds.<br><br>**Corrected version.** Verify the conditional Pump/Lane requirement for this merchant before changing the data.<br><br>**Check by hand:** step 1, [TD-TC-009759.json line 17](<../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009759.json#L17>) → Standard Message Data Segment (Segment 100) → `PumpLaneNumber`

</td>
</tr>
<tr>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

**1 TC** (Data element)<br>TC-009794 → TD-TC-009794.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(An Approval Number boundary test changes the meaning of the purchase)<br>`D-02`

</td>
<td align="left" valign="top">

**An Approval Number boundary test changes the meaning of the purchase.**<br><br>**What the checker reports:** 'AAAAAA' is sent on a purchase, which makes it preauthorized, so BUYPASS does not go out for authorization.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Use a flow in which an Approval Number belongs, or remove the field from the ordinary purchase; do not change authorization behaviour accidentally.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.361** (printed 13-28), Element 5 Approval Number (Chapter 13): "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=361>)<br>
**ATL105 2026-3, PDF p.361** (printed 13-28): definition of Element 5 Approval Number (format, length and values) - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=361>)<br>
**ELEM-A-RULE-026** (compendium p.79): "Approval Number present in a Purchase Request → treated as preauthorized; BUYPASS does not seek authorization. p13-28" - [open compendium](<../ATL105_Reference_Compendium.pdf#page=79>)<br><br>
**Detailed report:** [Data element defect 24](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p24>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009794** (BRDE_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Approval Number exactly at its documented maximum length (6 bytes) is accepted"*<br>**Goal:** Approval Number exactly at its documented maximum length (6 bytes) is accepted<br>**File:** `TD-TC-009794.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `089`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5191044175110564`**<br>• **Card Discretionary Block Data** = **`280520106825664`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`AAAAAA`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **POS Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **Terminal Capability**: Length = **`002`**, Data = **`12`**<br>• Table `030` **Terminal Information**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** 'AAAAAA' is sent on a purchase, which makes it preauthorized, so BUYPASS does not go out for authorization. ⚠️<br>• **Actual** = `AAAAAA` ⚠️<br>• **Expected** = A value that meets: Not sent on a purchase.<br><br>**Corrected version.** Use a flow in which an Approval Number belongs, or remove the field from the ordinary purchase; do not change authorization behaviour accidentally.<br><br>**Check by hand:** step 1, [TD-TC-009794.json line 23](<../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009794.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

30

</td>
<td align="left" valign="top">

**298 TCs** (Main)<br>TC-008875 → TD-TC-008875.step1.purchase.json, TD-TC-008875.step2.timeout-reversal.json<br>TC-008876 → TD-TC-008876.step1.purchase.json, TD-TC-008876.step2.void.json<br>TC-008878 → TD-TC-008878.step1.purchase.json, TD-TC-008878.step2.timeout-reversal.json, TD-TC-008878.step3.timeout-reversal.json<br>TC-008880 → TD-TC-008880.step1.purchase.json, TD-TC-008880.step2.timeout-reversal.json<br>TC-008881 → TD-TC-008881.step1.purchase.json, TD-TC-008881.step2.timeout-reversal.json<br>TC-008882 → TD-TC-008882.step1.purchase.json, TD-TC-008882.step2.timeout-reversal.json<br>TC-008883 → TD-TC-008883.step1.purchase.json, TD-TC-008883.step2.timeout-reversal.json, TD-TC-008883.step3.timeout-reversal.json, TD-TC-008883.step4.timeout-reversal.json<br>TC-008884 → TD-TC-008884.step1.purchase.json, TD-TC-008884.step2.reversal.json, TD-TC-008884.step3.totals.json<br>TC-008918 → TD-TC-008918.step1.purchase.json, TD-TC-008918.step2.reversal.json<br>TC-008919 → TD-TC-008919.step1.purchase.json, TD-TC-008919.step2.timeout-reversal.json<br>TC-008920 → TD-TC-008920.step1.purchase.json, TD-TC-008920.step2.void.json<br>TC-008922 → TD-TC-008922.step1.purchase.json, TD-TC-008922.step2.timeout-reversal.json, TD-TC-008922.step3.timeout-reversal.json<br>TC-008924 → TD-TC-008924.step1.purchase.json, TD-TC-008924.step2.timeout-reversal.json<br>TC-008925 → TD-TC-008925.step1.purchase.json, TD-TC-008925.step2.timeout-reversal.json<br>TC-008926 → TD-TC-008926.step1.purchase.json, TD-TC-008926.step2.timeout-reversal.json<br>TC-008927 → TD-TC-008927.step1.purchase.json, TD-TC-008927.step2.timeout-reversal.json, TD-TC-008927.step3.timeout-reversal.json, TD-TC-008927.step4.timeout-reversal.json<br>TC-008928 → TD-TC-008928.step1.purchase.json, TD-TC-008928.step2.reversal.json, TD-TC-008928.step3.totals.json<br>TC-008938 → TD-TC-008938.step1.purchase.json, TD-TC-008938.step2.reversal.json<br>TC-008939 → TD-TC-008939.step1.purchase.json, TD-TC-008939.step2.reversal.json<br>TC-008961 → TD-TC-008961.step1.purchase.json, TD-TC-008961.step2.reversal.json<br>TC-008962 → TD-TC-008962.step1.purchase.json, TD-TC-008962.step2.timeout-reversal.json<br>TC-008963 → TD-TC-008963.step1.purchase.json, TD-TC-008963.step2.void.json<br>TC-008965 → TD-TC-008965.step1.purchase.json, TD-TC-008965.step2.timeout-reversal.json, TD-TC-008965.step3.timeout-reversal.json<br>TC-008967 → TD-TC-008967.step1.purchase.json, TD-TC-008967.step2.timeout-reversal.json<br>TC-008968 → TD-TC-008968.step1.purchase.json, TD-TC-008968.step2.timeout-reversal.json<br>TC-008969 → TD-TC-008969.step1.purchase.json, TD-TC-008969.step2.timeout-reversal.json<br>TC-008970 → TD-TC-008970.step1.purchase.json, TD-TC-008970.step2.timeout-reversal.json, TD-TC-008970.step3.timeout-reversal.json, TD-TC-008970.step4.timeout-reversal.json<br>TC-008971 → TD-TC-008971.step1.purchase.json, TD-TC-008971.step2.reversal.json, TD-TC-008971.step3.totals.json<br>TC-008979 → TD-TC-008979.json<br>TC-009001 → TD-TC-009001.step1.purchase.json, TD-TC-009001.step2.reversal.json<br>TC-009002 → TD-TC-009002.step1.purchase.json, TD-TC-009002.step2.timeout-reversal.json<br>TC-009003 → TD-TC-009003.step1.purchase.json, TD-TC-009003.step2.void.json<br>TC-009005 → TD-TC-009005.step1.purchase.json, TD-TC-009005.step2.timeout-reversal.json, TD-TC-009005.step3.timeout-reversal.json<br>TC-009007 → TD-TC-009007.step1.purchase.json, TD-TC-009007.step2.timeout-reversal.json<br>TC-009008 → TD-TC-009008.step1.purchase.json, TD-TC-009008.step2.timeout-reversal.json<br>TC-009009 → TD-TC-009009.step1.purchase.json, TD-TC-009009.step2.timeout-reversal.json<br>TC-009010 → TD-TC-009010.step1.purchase.json, TD-TC-009010.step2.timeout-reversal.json, TD-TC-009010.step3.timeout-reversal.json, TD-TC-009010.step4.timeout-reversal.json<br>TC-009011 → TD-TC-009011.step1.purchase.json, TD-TC-009011.step2.reversal.json, TD-TC-009011.step3.totals.json<br>TC-009040 → TD-TC-009040.step1.purchase.json, TD-TC-009040.step2.reversal.json<br>TC-009041 → TD-TC-009041.step1.purchase.json, TD-TC-009041.step2.timeout-reversal.json<br>TC-009042 → TD-TC-009042.step1.purchase.json, TD-TC-009042.step2.void.json<br>TC-009044 → TD-TC-009044.step1.purchase.json, TD-TC-009044.step2.timeout-reversal.json, TD-TC-009044.step3.timeout-reversal.json<br>TC-009046 → TD-TC-009046.step1.purchase.json, TD-TC-009046.step2.timeout-reversal.json<br>TC-009047 → TD-TC-009047.step1.purchase.json, TD-TC-009047.step2.timeout-reversal.json<br>TC-009048 → TD-TC-009048.step1.purchase.json, TD-TC-009048.step2.timeout-reversal.json<br>TC-009049 → TD-TC-009049.step1.purchase.json, TD-TC-009049.step2.timeout-reversal.json, TD-TC-009049.step3.timeout-reversal.json, TD-TC-009049.step4.timeout-reversal.json<br>TC-009050 → TD-TC-009050.step1.purchase.json, TD-TC-009050.step2.reversal.json, TD-TC-009050.step3.totals.json<br>TC-009079 → TD-TC-009079.step1.purchase.json, TD-TC-009079.step2.reversal.json<br>TC-009080 → TD-TC-009080.step1.purchase.json, TD-TC-009080.step2.timeout-reversal.json<br>TC-009081 → TD-TC-009081.step1.purchase.json, TD-TC-009081.step2.void.json<br>TC-009083 → TD-TC-009083.step1.purchase.json, TD-TC-009083.step2.timeout-reversal.json, TD-TC-009083.step3.timeout-reversal.json<br>TC-009085 → TD-TC-009085.step1.purchase.json, TD-TC-009085.step2.timeout-reversal.json<br>TC-009086 → TD-TC-009086.step1.purchase.json, TD-TC-009086.step2.timeout-reversal.json<br>TC-009087 → TD-TC-009087.step1.purchase.json, TD-TC-009087.step2.timeout-reversal.json<br>TC-009088 → TD-TC-009088.step1.purchase.json, TD-TC-009088.step2.timeout-reversal.json, TD-TC-009088.step3.timeout-reversal.json, TD-TC-009088.step4.timeout-reversal.json<br>TC-009089 → TD-TC-009089.step1.purchase.json, TD-TC-009089.step2.reversal.json, TD-TC-009089.step3.totals.json<br>TC-009098 → TD-TC-009098.step1.purchase.json, TD-TC-009098.step2.reversal.json<br>TC-009119 → TD-TC-009119.step1.purchase.json, TD-TC-009119.step2.reversal.json<br>TC-009120 → TD-TC-009120.step1.purchase.json, TD-TC-009120.step2.timeout-reversal.json<br>TC-009121 → TD-TC-009121.step1.purchase.json, TD-TC-009121.step2.void.json<br>TC-009123 → TD-TC-009123.step1.purchase.json, TD-TC-009123.step2.timeout-reversal.json, TD-TC-009123.step3.timeout-reversal.json<br>TC-009125 → TD-TC-009125.step1.purchase.json, TD-TC-009125.step2.timeout-reversal.json<br>TC-009126 → TD-TC-009126.step1.purchase.json, TD-TC-009126.step2.timeout-reversal.json<br>TC-009127 → TD-TC-009127.step1.purchase.json, TD-TC-009127.step2.timeout-reversal.json<br>TC-009128 → TD-TC-009128.step1.purchase.json, TD-TC-009128.step2.timeout-reversal.json, TD-TC-009128.step3.timeout-reversal.json, TD-TC-009128.step4.timeout-reversal.json<br>TC-009129 → TD-TC-009129.step1.purchase.json, TD-TC-009129.step2.reversal.json, TD-TC-009129.step3.totals.json<br>TC-009159 → TD-TC-009159.step1.purchase.json, TD-TC-009159.step2.reversal.json<br>TC-009160 → TD-TC-009160.step1.purchase.json, TD-TC-009160.step2.timeout-reversal.json<br>TC-009161 → TD-TC-009161.step1.purchase.json, TD-TC-009161.step2.void.json<br>TC-009163 → TD-TC-009163.step1.purchase.json, TD-TC-009163.step2.timeout-reversal.json, TD-TC-009163.step3.timeout-reversal.json<br>TC-009165 → TD-TC-009165.step1.purchase.json, TD-TC-009165.step2.timeout-reversal.json<br>TC-009166 → TD-TC-009166.step1.purchase.json, TD-TC-009166.step2.timeout-reversal.json<br>TC-009167 → TD-TC-009167.step1.purchase.json, TD-TC-009167.step2.timeout-reversal.json<br>TC-009168 → TD-TC-009168.step1.purchase.json, TD-TC-009168.step2.timeout-reversal.json, TD-TC-009168.step3.timeout-reversal.json, TD-TC-009168.step4.timeout-reversal.json<br>TC-009169 → TD-TC-009169.step1.purchase.json, TD-TC-009169.step2.reversal.json, TD-TC-009169.step3.totals.json<br>TC-009177 → TD-TC-009177.step1.moto-purchase.json, TD-TC-009177.step2.moto-reversal.json<br>TC-009178 → TD-TC-009178.step1.moto-purchase.json, TD-TC-009178.step2.moto-reversal.json<br>TC-009185 → TD-TC-009185.step1.moto-purchase.json, TD-TC-009185.step2.moto-reversal.json<br>TC-009186 → TD-TC-009186.step1.moto-purchase.json, TD-TC-009186.step2.timeout-reversal.json<br>TC-009187 → TD-TC-009187.step1.moto-purchase.json, TD-TC-009187.step2.moto-reversal.json, TD-TC-009187.step3.moto-reversal.json<br>TC-009188 → TD-TC-009188.step1.moto-purchase.json, TD-TC-009188.step2.timeout-reversal.json, TD-TC-009188.step3.timeout-reversal.json<br>TC-009189 → TD-TC-009189.step1.moto-purchase.json, TD-TC-009189.step2.timeout-reversal.json<br>TC-009190 → TD-TC-009190.step1.moto-purchase.json, TD-TC-009190.step2.moto-reversal.json, TD-TC-009190.step3.totals.json<br>TC-009199 → TD-TC-009199.step1.moto-purchase.json, TD-TC-009199.step2.moto-reversal.json<br>TC-009200 → TD-TC-009200.step1.moto-purchase.json, TD-TC-009200.step2.timeout-reversal.json<br>TC-009201 → TD-TC-009201.step1.moto-purchase.json, TD-TC-009201.step2.moto-reversal.json, TD-TC-009201.step3.moto-reversal.json<br>TC-009202 → TD-TC-009202.step1.moto-purchase.json, TD-TC-009202.step2.timeout-reversal.json, TD-TC-009202.step3.timeout-reversal.json<br>TC-009203 → TD-TC-009203.step1.moto-purchase.json, TD-TC-009203.step2.timeout-reversal.json<br>TC-009204 → TD-TC-009204.step1.moto-purchase.json, TD-TC-009204.step2.moto-reversal.json, TD-TC-009204.step3.totals.json<br>TC-009213 → TD-TC-009213.step1.auth-only.json, TD-TC-009213.step2.cancellation.json<br>TC-009215 → TD-TC-009215.step1.auth-only.json, TD-TC-009215.step2.completion.json, TD-TC-009215.step3.reversal.json<br>TC-009216 → TD-TC-009216.step1.auth-only.json, TD-TC-009216.step2.completion.json, TD-TC-009216.step3.timeout-reversal.json<br>TC-009219 → TD-TC-009219.step1.auth-only.json, TD-TC-009219.step2.cancellation.json<br>TC-009223 → TD-TC-009223.step1.auth-only.json, TD-TC-009223.step2.cancellation.json, TD-TC-009223.step3.cancellation.json<br>TC-009224 → TD-TC-009224.step1.auth-only.json, TD-TC-009224.step2.cancellation.json<br>TC-009225 → TD-TC-009225.step1.auth-only.json, TD-TC-009225.step2.cancellation.json, TD-TC-009225.step3.totals.json<br>TC-009237 → TD-TC-009237.step1.auth-only.json, TD-TC-009237.step2.cancellation.json<br>TC-009239 → TD-TC-009239.step1.auth-only.json, TD-TC-009239.step2.completion.json, TD-TC-009239.step3.reversal.json<br>TC-009240 → TD-TC-009240.step1.auth-only.json, TD-TC-009240.step2.completion.json, TD-TC-009240.step3.timeout-reversal.json<br>TC-009243 → TD-TC-009243.step1.auth-only.json, TD-TC-009243.step2.cancellation.json<br>TC-009247 → TD-TC-009247.step1.auth-only.json, TD-TC-009247.step2.cancellation.json, TD-TC-009247.step3.cancellation.json<br>TC-009248 → TD-TC-009248.step1.auth-only.json, TD-TC-009248.step2.cancellation.json<br>TC-009249 → TD-TC-009249.step1.auth-only.json, TD-TC-009249.step2.cancellation.json, TD-TC-009249.step3.totals.json<br>TC-009255 → TD-TC-009255.step1.auth-only.json, TD-TC-009255.step2.cancellation.json<br>TC-009257 → TD-TC-009257.step1.auth-only.json, TD-TC-009257.step2.cancellation.json<br>TC-009265 → TD-TC-009265.step1.auth-only.json, TD-TC-009265.step2.cancellation.json<br>TC-009267 → TD-TC-009267.step1.auth-only.json, TD-TC-009267.step2.completion.json, TD-TC-009267.step3.reversal.json<br>TC-009268 → TD-TC-009268.step1.auth-only.json, TD-TC-009268.step2.completion.json, TD-TC-009268.step3.timeout-reversal.json<br>TC-009271 → TD-TC-009271.step1.auth-only.json, TD-TC-009271.step2.cancellation.json<br>TC-009273 → TD-TC-009273.step1.auth-only.json, TD-TC-009273.step2.cancellation.json, TD-TC-009273.step3.cancellation.json<br>TC-009274 → TD-TC-009274.step1.auth-only.json, TD-TC-009274.step2.cancellation.json<br>TC-009275 → TD-TC-009275.step1.auth-only.json, TD-TC-009275.step2.cancellation.json, TD-TC-009275.step3.totals.json<br>TC-009286 → TD-TC-009286.step1.auth-only.json, TD-TC-009286.step2.cancellation.json<br>TC-009288 → TD-TC-009288.step1.auth-only.json, TD-TC-009288.step2.completion.json, TD-TC-009288.step3.reversal.json<br>TC-009289 → TD-TC-009289.step1.auth-only.json, TD-TC-009289.step2.completion.json, TD-TC-009289.step3.timeout-reversal.json<br>TC-009292 → TD-TC-009292.step1.auth-only.json, TD-TC-009292.step2.cancellation.json<br>TC-009294 → TD-TC-009294.step1.auth-only.json, TD-TC-009294.step2.cancellation.json, TD-TC-009294.step3.cancellation.json<br>TC-009295 → TD-TC-009295.step1.auth-only.json, TD-TC-009295.step2.cancellation.json<br>TC-009296 → TD-TC-009296.step1.auth-only.json, TD-TC-009296.step2.cancellation.json, TD-TC-009296.step3.totals.json<br>TC-009307 → TD-TC-009307.step1.auth-only.json, TD-TC-009307.step2.cancellation.json<br>TC-009309 → TD-TC-009309.step1.auth-only.json, TD-TC-009309.step2.completion.json, TD-TC-009309.step3.reversal.json<br>TC-009310 → TD-TC-009310.step1.auth-only.json, TD-TC-009310.step2.completion.json, TD-TC-009310.step3.timeout-reversal.json<br>TC-009313 → TD-TC-009313.step1.auth-only.json, TD-TC-009313.step2.cancellation.json<br>TC-009315 → TD-TC-009315.step1.auth-only.json, TD-TC-009315.step2.cancellation.json, TD-TC-009315.step3.cancellation.json<br>TC-009316 → TD-TC-009316.step1.auth-only.json, TD-TC-009316.step2.cancellation.json<br>TC-009317 → TD-TC-009317.step1.auth-only.json, TD-TC-009317.step2.cancellation.json, TD-TC-009317.step3.totals.json<br>TC-009328 → TD-TC-009328.step1.auth-only.json, TD-TC-009328.step2.cancellation.json<br>TC-009330 → TD-TC-009330.step1.auth-only.json, TD-TC-009330.step2.completion.json, TD-TC-009330.step3.reversal.json<br>TC-009331 → TD-TC-009331.step1.auth-only.json, TD-TC-009331.step2.completion.json, TD-TC-009331.step3.timeout-reversal.json<br>TC-009334 → TD-TC-009334.step1.auth-only.json, TD-TC-009334.step2.cancellation.json<br>TC-009336 → TD-TC-009336.step1.auth-only.json, TD-TC-009336.step2.cancellation.json, TD-TC-009336.step3.cancellation.json<br>TC-009337 → TD-TC-009337.step1.auth-only.json, TD-TC-009337.step2.cancellation.json<br>TC-009338 → TD-TC-009338.step1.auth-only.json, TD-TC-009338.step2.cancellation.json, TD-TC-009338.step3.totals.json<br>TC-009349 → TD-TC-009349.step1.auth-only.json, TD-TC-009349.step2.cancellation.json<br>TC-009351 → TD-TC-009351.step1.auth-only.json, TD-TC-009351.step2.completion.json, TD-TC-009351.step3.reversal.json<br>TC-009352 → TD-TC-009352.step1.auth-only.json, TD-TC-009352.step2.completion.json, TD-TC-009352.step3.timeout-reversal.json<br>TC-009355 → TD-TC-009355.step1.auth-only.json, TD-TC-009355.step2.cancellation.json<br>TC-009357 → TD-TC-009357.step1.auth-only.json, TD-TC-009357.step2.cancellation.json, TD-TC-009357.step3.cancellation.json<br>TC-009358 → TD-TC-009358.step1.auth-only.json, TD-TC-009358.step2.cancellation.json<br>TC-009359 → TD-TC-009359.step1.auth-only.json, TD-TC-009359.step2.cancellation.json, TD-TC-009359.step3.totals.json<br>TC-009370 → TD-TC-009370.step1.auth-only.json, TD-TC-009370.step2.cancellation.json<br>TC-009372 → TD-TC-009372.step1.auth-only.json, TD-TC-009372.step2.completion.json, TD-TC-009372.step3.reversal.json<br>TC-009373 → TD-TC-009373.step1.auth-only.json, TD-TC-009373.step2.completion.json, TD-TC-009373.step3.timeout-reversal.json<br>TC-009376 → TD-TC-009376.step1.auth-only.json, TD-TC-009376.step2.cancellation.json<br>TC-009378 → TD-TC-009378.step1.auth-only.json, TD-TC-009378.step2.cancellation.json, TD-TC-009378.step3.cancellation.json<br>TC-009379 → TD-TC-009379.step1.auth-only.json, TD-TC-009379.step2.cancellation.json<br>TC-009380 → TD-TC-009380.step1.auth-only.json, TD-TC-009380.step2.cancellation.json, TD-TC-009380.step3.totals.json<br>TC-009390 → TD-TC-009390.step1.moto-auth-only.json, TD-TC-009390.step2.cancellation.json<br>TC-009392 → TD-TC-009392.step1.moto-auth-only.json, TD-TC-009392.step2.cancellation.json, TD-TC-009392.step3.cancellation.json<br>TC-009393 → TD-TC-009393.step1.moto-auth-only.json, TD-TC-009393.step2.cancellation.json<br>TC-009394 → TD-TC-009394.step1.moto-auth-only.json, TD-TC-009394.step2.cancellation.json, TD-TC-009394.step3.totals.json<br>TC-009399 → TD-TC-009399.json<br>TC-009400 → TD-TC-009400.json<br>TC-009401 → TD-TC-009401.json<br>TC-009402 → TD-TC-009402.json<br>TC-009403 → TD-TC-009403.json<br>TC-009404 → TD-TC-009404.json<br>TC-009405 → TD-TC-009405.json<br>TC-009406 → TD-TC-009406.json<br>TC-009407 → TD-TC-009407.json<br>TC-009419 → TD-TC-009419.step1.moto-auth-only.json, TD-TC-009419.step2.cancellation.json<br>TC-009421 → TD-TC-009421.step1.moto-auth-only.json, TD-TC-009421.step2.cancellation.json, TD-TC-009421.step3.cancellation.json<br>TC-009422 → TD-TC-009422.step1.moto-auth-only.json, TD-TC-009422.step2.cancellation.json<br>TC-009423 → TD-TC-009423.step1.moto-auth-only.json, TD-TC-009423.step2.cancellation.json, TD-TC-009423.step3.totals.json<br>TC-009428 → TD-TC-009428.json<br>TC-009429 → TD-TC-009429.step1.return.json, TD-TC-009429.step2.void-return.json<br>TC-009430 → TD-TC-009430.step1.return.json, TD-TC-009430.step2.void-return.json<br>TC-009431 → TD-TC-009431.step1.return.json, TD-TC-009431.step2.void-return.json<br>TC-009432 → TD-TC-009432.step1.return.json, TD-TC-009432.step2.void-return.json, TD-TC-009432.step3.void-return.json<br>TC-009433 → TD-TC-009433.step1.return.json, TD-TC-009433.step2.void-return.json, TD-TC-009433.step3.totals.json<br>TC-009434 → TD-TC-009434.step1.return.json, TD-TC-009434.step2.totals.json<br>TC-009435 → TD-TC-009435.json<br>TC-009437 → TD-TC-009437.json<br>TC-009438 → TD-TC-009438.step1.return.json, TD-TC-009438.step2.void-return.json<br>TC-009439 → TD-TC-009439.step1.return.json, TD-TC-009439.step2.void-return.json<br>TC-009440 → TD-TC-009440.step1.return.json, TD-TC-009440.step2.void-return.json<br>TC-009441 → TD-TC-009441.step1.return.json, TD-TC-009441.step2.void-return.json, TD-TC-009441.step3.void-return.json<br>TC-009442 → TD-TC-009442.step1.return.json, TD-TC-009442.step2.void-return.json, TD-TC-009442.step3.totals.json<br>TC-009443 → TD-TC-009443.step1.return.json, TD-TC-009443.step2.totals.json<br>TC-009444 → TD-TC-009444.json<br>TC-009446 → TD-TC-009446.json<br>TC-009447 → TD-TC-009447.step1.return.json, TD-TC-009447.step2.void-return.json<br>TC-009448 → TD-TC-009448.step1.return.json, TD-TC-009448.step2.void-return.json<br>TC-009449 → TD-TC-009449.step1.return.json, TD-TC-009449.step2.void-return.json<br>TC-009450 → TD-TC-009450.step1.return.json, TD-TC-009450.step2.void-return.json, TD-TC-009450.step3.void-return.json<br>TC-009451 → TD-TC-009451.step1.return.json, TD-TC-009451.step2.void-return.json, TD-TC-009451.step3.totals.json<br>TC-009452 → TD-TC-009452.step1.return.json, TD-TC-009452.step2.totals.json<br>TC-009454 → TD-TC-009454.step1.return.json, TD-TC-009454.step2.void-return.json<br>TC-009455 → TD-TC-009455.step1.return.json, TD-TC-009455.step2.void-return.json<br>TC-009456 → TD-TC-009456.json<br>TC-009457 → TD-TC-009457.step1.return.json, TD-TC-009457.step2.void-return.json<br>TC-009458 → TD-TC-009458.step1.return.json, TD-TC-009458.step2.void-return.json<br>TC-009459 → TD-TC-009459.step1.return.json, TD-TC-009459.step2.void-return.json<br>TC-009460 → TD-TC-009460.step1.return.json, TD-TC-009460.step2.void-return.json, TD-TC-009460.step3.void-return.json<br>TC-009461 → TD-TC-009461.step1.return.json, TD-TC-009461.step2.void-return.json, TD-TC-009461.step3.totals.json<br>TC-009462 → TD-TC-009462.step1.return.json, TD-TC-009462.step2.totals.json<br>TC-009464 → TD-TC-009464.json<br>TC-009465 → TD-TC-009465.step1.return.json, TD-TC-009465.step2.void-return.json<br>TC-009466 → TD-TC-009466.step1.return.json, TD-TC-009466.step2.void-return.json<br>TC-009467 → TD-TC-009467.step1.return.json, TD-TC-009467.step2.void-return.json<br>TC-009468 → TD-TC-009468.step1.return.json, TD-TC-009468.step2.void-return.json, TD-TC-009468.step3.void-return.json<br>TC-009469 → TD-TC-009469.step1.return.json, TD-TC-009469.step2.void-return.json, TD-TC-009469.step3.totals.json<br>TC-009470 → TD-TC-009470.step1.return.json, TD-TC-009470.step2.totals.json<br>TC-009472 → TD-TC-009472.json<br>TC-009473 → TD-TC-009473.step1.return.json, TD-TC-009473.step2.void-return.json<br>TC-009474 → TD-TC-009474.step1.return.json, TD-TC-009474.step2.void-return.json<br>TC-009475 → TD-TC-009475.step1.return.json, TD-TC-009475.step2.void-return.json<br>TC-009476 → TD-TC-009476.step1.return.json, TD-TC-009476.step2.void-return.json, TD-TC-009476.step3.void-return.json<br>TC-009477 → TD-TC-009477.step1.return.json, TD-TC-009477.step2.void-return.json, TD-TC-009477.step3.totals.json<br>TC-009478 → TD-TC-009478.step1.return.json, TD-TC-009478.step2.totals.json<br>TC-009480 → TD-TC-009480.json<br>TC-009481 → TD-TC-009481.step1.return.json, TD-TC-009481.step2.void-return.json<br>TC-009482 → TD-TC-009482.step1.return.json, TD-TC-009482.step2.void-return.json<br>TC-009483 → TD-TC-009483.step1.return.json, TD-TC-009483.step2.void-return.json<br>TC-009484 → TD-TC-009484.step1.return.json, TD-TC-009484.step2.void-return.json, TD-TC-009484.step3.void-return.json<br>TC-009485 → TD-TC-009485.step1.return.json, TD-TC-009485.step2.void-return.json, TD-TC-009485.step3.totals.json<br>TC-009486 → TD-TC-009486.step1.return.json, TD-TC-009486.step2.totals.json<br>TC-009488 → TD-TC-009488.json<br>TC-009489 → TD-TC-009489.step1.return.json, TD-TC-009489.step2.void-return.json<br>TC-009490 → TD-TC-009490.step1.return.json, TD-TC-009490.step2.void-return.json<br>TC-009491 → TD-TC-009491.step1.return.json, TD-TC-009491.step2.void-return.json<br>TC-009492 → TD-TC-009492.step1.return.json, TD-TC-009492.step2.void-return.json, TD-TC-009492.step3.void-return.json<br>TC-009493 → TD-TC-009493.step1.return.json, TD-TC-009493.step2.void-return.json, TD-TC-009493.step3.totals.json<br>TC-009494 → TD-TC-009494.step1.return.json, TD-TC-009494.step2.totals.json<br>TC-009496 → TD-TC-009496.json<br>TC-009497 → TD-TC-009497.step1.balance-inquiry.json, TD-TC-009497.step2.totals.json<br>TC-009498 → TD-TC-009498.json<br>TC-009500 → TD-TC-009500.json<br>TC-009501 → TD-TC-009501.step1.balance-inquiry.json, TD-TC-009501.step2.totals.json<br>TC-009502 → TD-TC-009502.json<br>TC-009504 → TD-TC-009504.json<br>TC-009505 → TD-TC-009505.step1.balance-inquiry.json, TD-TC-009505.step2.totals.json<br>TC-009507 → TD-TC-009507.json<br>TC-009508 → TD-TC-009508.step1.balance-inquiry.json, TD-TC-009508.step2.totals.json<br>TC-009510 → TD-TC-009510.json<br>TC-009511 → TD-TC-009511.step1.balance-inquiry.json, TD-TC-009511.step2.totals.json<br>TC-009513 → TD-TC-009513.json<br>TC-009514 → TD-TC-009514.step1.balance-inquiry.json, TD-TC-009514.step2.totals.json<br>TC-009516 → TD-TC-009516.json<br>TC-009517 → TD-TC-009517.step1.balance-inquiry.json, TD-TC-009517.step2.totals.json<br>TC-009519 → TD-TC-009519.json<br>TC-009520 → TD-TC-009520.step1.balance-inquiry.json, TD-TC-009520.step2.totals.json<br>TC-009551 → TD-TC-009551.step1.purchase.json, TD-TC-009551.step2.reversal.json, TD-TC-009551.step3.reversal.json<br>TC-009555 → TD-TC-009555.step1.purchase.json, TD-TC-009555.step2.reversal.json, TD-TC-009555.step3.reversal.json<br>TC-009559 → TD-TC-009559.step1.purchase.json, TD-TC-009559.step2.reversal.json, TD-TC-009559.step3.reversal.json<br>TC-009562 → TD-TC-009562.step1.purchase.json, TD-TC-009562.step2.reversal.json, TD-TC-009562.step3.reversal.json<br>TC-009565 → TD-TC-009565.step1.purchase.json, TD-TC-009565.step2.reversal.json, TD-TC-009565.step3.reversal.json<br>TC-009568 → TD-TC-009568.step1.purchase.json, TD-TC-009568.step2.reversal.json, TD-TC-009568.step3.reversal.json<br>TC-009571 → TD-TC-009571.step1.purchase.json, TD-TC-009571.step2.reversal.json, TD-TC-009571.step3.reversal.json<br>TC-009587 → TD-TC-009587.json<br>TC-009588 → TD-TC-009588.json<br>TC-009589 → TD-TC-009589.json<br>TC-009590 → TD-TC-009590.json<br>TC-009591 → TD-TC-009591.json<br>TC-009592 → TD-TC-009592.json<br>TC-009593 → TD-TC-009593.json<br>TC-009595 → TD-TC-009595.step1.purchase.json, TD-TC-009595.step2.timeout-reversal.json<br>TC-009596 → TD-TC-009596.step1.purchase.json, TD-TC-009596.step2.timeout-reversal.json, TD-TC-009596.step3.timeout-reversal.json<br>TC-009601 → TD-TC-009601.step1.purchase.json, TD-TC-009601.step2.timeout-reversal.json<br>TC-009602 → TD-TC-009602.step1.purchase.json, TD-TC-009602.step2.timeout-reversal.json, TD-TC-009602.step3.timeout-reversal.json<br>TC-009607 → TD-TC-009607.step1.purchase.json, TD-TC-009607.step2.timeout-reversal.json<br>TC-009608 → TD-TC-009608.step1.purchase.json, TD-TC-009608.step2.timeout-reversal.json, TD-TC-009608.step3.timeout-reversal.json<br>TC-009612 → TD-TC-009612.step1.purchase.json, TD-TC-009612.step2.timeout-reversal.json<br>TC-009613 → TD-TC-009613.step1.purchase.json, TD-TC-009613.step2.timeout-reversal.json, TD-TC-009613.step3.timeout-reversal.json<br>TC-009617 → TD-TC-009617.step1.purchase.json, TD-TC-009617.step2.timeout-reversal.json<br>TC-009618 → TD-TC-009618.step1.purchase.json, TD-TC-009618.step2.timeout-reversal.json, TD-TC-009618.step3.timeout-reversal.json<br>TC-009622 → TD-TC-009622.step1.auth-only.json, TD-TC-009622.step2.cancellation.json<br>TC-009624 → TD-TC-009624.step1.auth-only.json, TD-TC-009624.step2.completion.json, TD-TC-009624.step3.timeout-reversal.json<br>TC-009627 → TD-TC-009627.step1.auth-only.json, TD-TC-009627.step2.cancellation.json<br>TC-009631 → TD-TC-009631.step1.auth-only.json, TD-TC-009631.step2.cancellation.json, TD-TC-009631.step3.cancellation.json<br>TC-009634 → TD-TC-009634.step1.auth-only.json, TD-TC-009634.step2.cancellation.json<br>TC-009636 → TD-TC-009636.step1.auth-only.json, TD-TC-009636.step2.completion.json, TD-TC-009636.step3.timeout-reversal.json<br>TC-009639 → TD-TC-009639.step1.auth-only.json, TD-TC-009639.step2.cancellation.json<br>TC-009643 → TD-TC-009643.step1.auth-only.json, TD-TC-009643.step2.cancellation.json, TD-TC-009643.step3.cancellation.json<br>TC-009645 → TD-TC-009645.step1.auth-only.json, TD-TC-009645.step2.cancellation.json<br>TC-009647 → TD-TC-009647.step1.auth-only.json, TD-TC-009647.step2.cancellation.json<br>TC-009650 → TD-TC-009650.step1.auth-only.json, TD-TC-009650.step2.cancellation.json<br>TC-009652 → TD-TC-009652.step1.auth-only.json, TD-TC-009652.step2.completion.json, TD-TC-009652.step3.timeout-reversal.json<br>TC-009655 → TD-TC-009655.step1.auth-only.json, TD-TC-009655.step2.cancellation.json<br>TC-009657 → TD-TC-009657.step1.auth-only.json, TD-TC-009657.step2.cancellation.json, TD-TC-009657.step3.cancellation.json<br>TC-009660 → TD-TC-009660.step1.auth-only.json, TD-TC-009660.step2.cancellation.json<br>TC-009662 → TD-TC-009662.step1.auth-only.json, TD-TC-009662.step2.completion.json, TD-TC-009662.step3.timeout-reversal.json<br>TC-009665 → TD-TC-009665.step1.auth-only.json, TD-TC-009665.step2.cancellation.json<br>TC-009667 → TD-TC-009667.step1.auth-only.json, TD-TC-009667.step2.cancellation.json, TD-TC-009667.step3.cancellation.json<br>TC-009670 → TD-TC-009670.step1.auth-only.json, TD-TC-009670.step2.cancellation.json<br>TC-009672 → TD-TC-009672.step1.auth-only.json, TD-TC-009672.step2.completion.json, TD-TC-009672.step3.timeout-reversal.json<br>TC-009675 → TD-TC-009675.step1.auth-only.json, TD-TC-009675.step2.cancellation.json<br>TC-009677 → TD-TC-009677.step1.auth-only.json, TD-TC-009677.step2.cancellation.json, TD-TC-009677.step3.cancellation.json<br>TC-009681 → TD-TC-009681.step1.purchase.json, TD-TC-009681.step2.timeout-reversal.json<br>TC-009682 → TD-TC-009682.step1.purchase.json, TD-TC-009682.step2.timeout-reversal.json, TD-TC-009682.step3.timeout-reversal.json<br>TC-009687 → TD-TC-009687.step1.purchase.json, TD-TC-009687.step2.timeout-reversal.json<br>TC-009688 → TD-TC-009688.step1.purchase.json, TD-TC-009688.step2.timeout-reversal.json, TD-TC-009688.step3.timeout-reversal.json<br>TC-009692 → TD-TC-009692.step1.purchase.json, TD-TC-009692.step2.timeout-reversal.json<br>TC-009693 → TD-TC-009693.step1.purchase.json, TD-TC-009693.step2.timeout-reversal.json, TD-TC-009693.step3.timeout-reversal.json<br>TC-009696 → TD-TC-009696.step1.purchase.json, TD-TC-009696.step2.timeout-reversal.json<br>TC-009697 → TD-TC-009697.step1.purchase.json, TD-TC-009697.step2.timeout-reversal.json, TD-TC-009697.step3.timeout-reversal.json<br>TC-009700 → TD-TC-009700.step1.purchase.json, TD-TC-009700.step2.timeout-reversal.json<br>TC-009701 → TD-TC-009701.step1.purchase.json, TD-TC-009701.step2.timeout-reversal.json, TD-TC-009701.step3.timeout-reversal.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The reversal test does not settle on one expected response code)<br>`C-04`

</td>
<td align="left" valign="top">

**The reversal test does not settle on one expected response code.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Obtain the operation-specific reversal response from BUYPASS or a reference run.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 7](<../mc2711_review2/MasterCard_Credit_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-008875** (BR1_TS1_TC26)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]"*<br>**Goal:** Valid flow: Purchase/Capture → Time-out Reversal<br>**File:** `TD-TC-008875.step1.purchase.json`, `TD-TC-008875.step2.timeout-reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-008875.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`083`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5168088349533432`**<br>• **Card Discretionary Block Data** = **`300420110620052`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **POS Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **Terminal Capability**: Length = **`002`**, Data = **`12`**<br>• Table `030` **Terminal Information**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-008875.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5168088349533432`**<br>• **Card Discretionary Block Data** = **`3004`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **POS Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **Terminal Capability**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** Obtain the operation-specific reversal response from BUYPASS or a reference run.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 23](<../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L23>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

31

</td>
<td align="left" valign="top">

**50 TCs** (Main)<br>TC-008876 → TD-TC-008876.step1.purchase.json, TD-TC-008876.step2.void.json<br>TC-008877 → TD-TC-008877.step1.purchase.json, TD-TC-008877.step2.split-tender.json<br>TC-008881 → TD-TC-008881.step1.purchase.json, TD-TC-008881.step2.timeout-reversal.json<br>TC-008920 → TD-TC-008920.step1.purchase.json, TD-TC-008920.step2.void.json<br>TC-008921 → TD-TC-008921.step1.purchase.json, TD-TC-008921.step2.split-tender.json<br>TC-008925 → TD-TC-008925.step1.purchase.json, TD-TC-008925.step2.timeout-reversal.json<br>TC-008963 → TD-TC-008963.step1.purchase.json, TD-TC-008963.step2.void.json<br>TC-008964 → TD-TC-008964.step1.purchase.json, TD-TC-008964.step2.split-tender.json<br>TC-008968 → TD-TC-008968.step1.purchase.json, TD-TC-008968.step2.timeout-reversal.json<br>TC-009003 → TD-TC-009003.step1.purchase.json, TD-TC-009003.step2.void.json<br>TC-009004 → TD-TC-009004.step1.purchase.json, TD-TC-009004.step2.split-tender.json<br>TC-009008 → TD-TC-009008.step1.purchase.json, TD-TC-009008.step2.timeout-reversal.json<br>TC-009042 → TD-TC-009042.step1.purchase.json, TD-TC-009042.step2.void.json<br>TC-009043 → TD-TC-009043.step1.purchase.json, TD-TC-009043.step2.split-tender.json<br>TC-009047 → TD-TC-009047.step1.purchase.json, TD-TC-009047.step2.timeout-reversal.json<br>TC-009081 → TD-TC-009081.step1.purchase.json, TD-TC-009081.step2.void.json<br>TC-009082 → TD-TC-009082.step1.purchase.json, TD-TC-009082.step2.split-tender.json<br>TC-009086 → TD-TC-009086.step1.purchase.json, TD-TC-009086.step2.timeout-reversal.json<br>TC-009121 → TD-TC-009121.step1.purchase.json, TD-TC-009121.step2.void.json<br>TC-009122 → TD-TC-009122.step1.purchase.json, TD-TC-009122.step2.split-tender.json<br>TC-009126 → TD-TC-009126.step1.purchase.json, TD-TC-009126.step2.timeout-reversal.json<br>TC-009161 → TD-TC-009161.step1.purchase.json, TD-TC-009161.step2.void.json<br>TC-009162 → TD-TC-009162.step1.purchase.json, TD-TC-009162.step2.split-tender.json<br>TC-009166 → TD-TC-009166.step1.purchase.json, TD-TC-009166.step2.timeout-reversal.json<br>TC-009219 → TD-TC-009219.step1.auth-only.json, TD-TC-009219.step2.cancellation.json<br>TC-009220 → TD-TC-009220.step1.auth-only.json, TD-TC-009220.step2.split-tender.json<br>TC-009243 → TD-TC-009243.step1.auth-only.json, TD-TC-009243.step2.cancellation.json<br>TC-009244 → TD-TC-009244.step1.auth-only.json, TD-TC-009244.step2.split-tender.json<br>TC-009271 → TD-TC-009271.step1.auth-only.json, TD-TC-009271.step2.cancellation.json<br>TC-009272 → TD-TC-009272.step1.auth-only.json, TD-TC-009272.step2.split-tender.json<br>TC-009292 → TD-TC-009292.step1.auth-only.json, TD-TC-009292.step2.cancellation.json<br>TC-009293 → TD-TC-009293.step1.auth-only.json, TD-TC-009293.step2.split-tender.json<br>TC-009313 → TD-TC-009313.step1.auth-only.json, TD-TC-009313.step2.cancellation.json<br>TC-009314 → TD-TC-009314.step1.auth-only.json, TD-TC-009314.step2.split-tender.json<br>TC-009334 → TD-TC-009334.step1.auth-only.json, TD-TC-009334.step2.cancellation.json<br>TC-009335 → TD-TC-009335.step1.auth-only.json, TD-TC-009335.step2.split-tender.json<br>TC-009355 → TD-TC-009355.step1.auth-only.json, TD-TC-009355.step2.cancellation.json<br>TC-009356 → TD-TC-009356.step1.auth-only.json, TD-TC-009356.step2.split-tender.json<br>TC-009376 → TD-TC-009376.step1.auth-only.json, TD-TC-009376.step2.cancellation.json<br>TC-009377 → TD-TC-009377.step1.auth-only.json, TD-TC-009377.step2.split-tender.json<br>TC-009627 → TD-TC-009627.step1.auth-only.json, TD-TC-009627.step2.cancellation.json<br>TC-009628 → TD-TC-009628.step1.auth-only.json, TD-TC-009628.step2.split-tender.json<br>TC-009639 → TD-TC-009639.step1.auth-only.json, TD-TC-009639.step2.cancellation.json<br>TC-009640 → TD-TC-009640.step1.auth-only.json, TD-TC-009640.step2.split-tender.json<br>TC-009655 → TD-TC-009655.step1.auth-only.json, TD-TC-009655.step2.cancellation.json<br>TC-009656 → TD-TC-009656.step1.auth-only.json, TD-TC-009656.step2.split-tender.json<br>TC-009665 → TD-TC-009665.step1.auth-only.json, TD-TC-009665.step2.cancellation.json<br>TC-009666 → TD-TC-009666.step1.auth-only.json, TD-TC-009666.step2.split-tender.json<br>TC-009675 → TD-TC-009675.step1.auth-only.json, TD-TC-009675.step2.cancellation.json<br>TC-009676 → TD-TC-009676.step1.auth-only.json, TD-TC-009676.step2.split-tender.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The partial-approval reference comes from the healthcare split-tender section)<br>`Q-04`

</td>
<td align="left" valign="top">

**The partial-approval reference comes from the healthcare split-tender section.**<br><br>**What the checker reports:** The quote is word-for-word, but it comes from Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service), 2026-4 PDF p.87 (printed 10-8); that section is about FSA/HRA healthcare benefit cards.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite the ordinary credit partial-approval section rather than the healthcare benefit-card section.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.85** (printed 10-8), Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service): "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=85>)<br>
**ATL105 2026-3, PDF p.82** (printed 10-5), Section 10.1.2.1 Partial Approval Transaction: "Approved Amount (Element No. 6) contains the approved partial amount, and the POS device must prompt for payment of the remaining balance due on the sale." - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=82>)<br><br>
**Detailed report:** [Main defect 8](<../mc2711_review2/MasterCard_Credit_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-008876** (BR1_TS1_TC27)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved"*<br>**Goal:** Valid flow: Purchase/Capture partially approved → Purchase Reversal for the approved amount<br>**File:** `TD-TC-008876.step1.purchase.json`, `TD-TC-008876.step2.void.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-008876.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`083`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5108116058904727`**<br>• **Card Discretionary Block Data** = **`300520108635138`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **POS Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **Terminal Capability**: Length = **`002`**, Data = **`12`**<br>• Table `030` **Terminal Information**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-008876.step2.void.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`077`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `020`<br>• **Account Number** = **`5108116058904727`**<br>• **Card Discretionary Block Data** = **`3005`**<br>• **Nonfuel Amount** = **`750`**<br>• **Approval Number** = **`Z8SPSX`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **POS Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **Terminal Capability**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The quote is word-for-word, but it comes from Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service), 2026-4 PDF p.87 (printed 10-8); that section is about FSA/HRA healthcare benefit cards. ⚠️<br>• **Actual** = `spec_basis[1]` = p.87: "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." ⚠️<br>• **Expected** = Cite Section 10.1.2.1 Partial Approval Transaction, 2026-4 PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card.<br><br>**Corrected version.** Cite the ordinary credit partial-approval section rather than the healthcare benefit-card section.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 24](<../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L24>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

32

</td>
<td align="left" valign="top">

**44 TCs** (Main)<br>TC-008854 → TD-TC-008854.json<br>TC-008860 → TD-TC-008860.json<br>TC-008861 → TD-TC-008861.json<br>TC-008866 → TD-TC-008866.json<br>TC-008897 → TD-TC-008897.json<br>TC-008903 → TD-TC-008903.json<br>TC-008904 → TD-TC-008904.json<br>TC-008909 → TD-TC-008909.json<br>TC-008940 → TD-TC-008940.json<br>TC-008947 → TD-TC-008947.json<br>TC-008980 → TD-TC-008980.json<br>TC-008987 → TD-TC-008987.json<br>TC-009019 → TD-TC-009019.json<br>TC-009026 → TD-TC-009026.json<br>TC-009059 → TD-TC-009059.json<br>TC-009066 → TD-TC-009066.json<br>TC-009098 → TD-TC-009098.step1.purchase.json, TD-TC-009098.step2.reversal.json<br>TC-009099 → TD-TC-009099.json<br>TC-009106 → TD-TC-009106.json<br>TC-009139 → TD-TC-009139.json<br>TC-009146 → TD-TC-009146.json<br>TC-009399 → TD-TC-009399.json<br>TC-009400 → TD-TC-009400.json<br>TC-009401 → TD-TC-009401.json<br>TC-009402 → TD-TC-009402.json<br>TC-009403 → TD-TC-009403.json<br>TC-009404 → TD-TC-009404.json<br>TC-009405 → TD-TC-009405.json<br>TC-009406 → TD-TC-009406.json<br>TC-009407 → TD-TC-009407.json<br>TC-009680 → TD-TC-009680.json<br>TC-009686 → TD-TC-009686.json<br>TC-009717 → TD-TC-009717.json<br>TC-009718 → TD-TC-009718.json<br>TC-009720 → TD-TC-009720.json<br>TC-009722 → TD-TC-009722.json<br>TC-009723 → TD-TC-009723.json<br>TC-009724 → TD-TC-009724.json<br>TC-009726 → TD-TC-009726.json<br>TC-009728 → TD-TC-009728.json<br>TC-009729 → TD-TC-009729.json<br>TC-009730 → TD-TC-009730.json<br>TC-009731 → TD-TC-009731.json<br>TC-009732 → TD-TC-009732.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(A specification summary is presented as an exact quotation)<br>`Q-03`

</td>
<td align="left" valign="top">

**A specification summary is presented as an exact quotation.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Copy the actual sentence word for word, or clearly mark the text as a summary rather than a quotation.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 9](<../mc2711_review2/MasterCard_Credit_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-008854** (BR1_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-008854.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5158644613167836`**<br>• **Card Discretionary Block Data** = **`311020127370826`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **POS Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **Terminal Capability**: Length = **`002`**, Data = **`12`**<br>• Table `030` **Terminal Information**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Copy the actual sentence word for word, or clearly mark the text as a summary rather than a quotation.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

33

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-009727 → TD-TC-009727.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The missing-chip-segment negative cites the wrong specification page)<br>`Q-04`

</td>
<td align="left" valign="top">

**The missing-chip-segment negative cites the wrong specification page.**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.77 (printed 9-13) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Correct the basis to the EMV-message requirement; keep the deliberate Segment 130 omission.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 10](<../mc2711_review2/MasterCard_Credit_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009727** (BR1_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-009727.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5180544778622934`**<br>• **Card Discretionary Block Data** = **`300420162852830`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **POS Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **Terminal Capability**: Length = **`002`**, Data = **`12`**<br>• Table `030` **Terminal Information**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Correct the basis to the EMV-message requirement; keep the deliberate Segment 130 omission.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 834](<../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L834>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

34

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-009729 → TD-TC-009729.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The POS Entry Mode table cites a segment page instead of its table layout)<br>`Q-02`

</td>
<td align="left" valign="top">

**The POS Entry Mode table cites a segment page instead of its table layout.**<br><br>**What the checker reports:** The test case cites p.246 for the POS Entry Mode table (Table 005). In ATL105 2026-4, 2026-4 PDF p.246 (printed 12-29) does not contain it; it is on 2026-4 PDF p.555 (printed Appendix I-6).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Correct the Table 005 citation from 2026-4 PDF page 246 to page 555; do not change the request values.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.548** (printed Appendix I-6), Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005): "Point-of-Service Entry Mode Information" - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548>)<br>
**ATL105 2026-3, PDF p.419** (printed 13-86): definition of Element 113 Variable Information (format, length and values) - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=419>)<br>**Compendium p.92**: Element 113 Variable Information, the field in the compendium - [open compendium](<../ATL105_Reference_Compendium.pdf#page=92>)<br><br>
**Detailed report:** [Main defect 11](<../mc2711_review2/MasterCard_Credit_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009729** (BR1_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Variable Information one byte over its documented maximum length → declined"*<br>**Goal:** Variable Information one byte over its documented maximum length (982)<br>**File:** `TD-TC-009729.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5194112665756134`**<br>• **Card Discretionary Block Data** = **`300520194983167`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `1019`.**<br>• Table `005` **POS Entry Mode**: Length = **empty**, Data = **`AAAA…A`** (983 characters)<br>• Table `031` **Terminal Capability**: Length = **`002`**, Data = **`12`**<br>• Table `030` **Terminal Information**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case cites p.246 for the POS Entry Mode table (Table 005). In ATL105 2026-4, 2026-4 PDF p.246 (printed 12-29) does not contain it; it is on 2026-4 PDF p.555 (printed Appendix I-6). ⚠️<br>• **Actual** = `request -> Variable Information Data Segment -> Variable Information (source_page), every step` = `null` ⚠️<br>• **Expected** = Change the cited page from 246 to 555. The data values are not affected.<br><br>**Corrected version.** Correct the Table 005 citation from 2026-4 PDF page 246 to page 555; do not change the request values.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 836](<../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L836>)) → `request -> Variable Information Data Segment -> Variable Information (source_page), every step`

</td>
</tr>
<tr>
<td align="left" valign="top">

35

</td>
<td align="left" valign="top">

**3 TCs** (Data element)<br>TC-009741 → TD-TC-009741.json<br>TC-009832 → TD-TC-009832.json<br>TC-009834 → TD-TC-009834.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The checker flags a ready test whose Terminal Identifier is a placeholder)<br>`C-03`

</td>
<td align="left" valign="top">

**The checker flags a ready test whose Terminal Identifier is a placeholder.**<br><br>**What the checker reports:** The test case status is 'ready', but its Terminal Identifier is still a placeholder.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. **Do not apply a blanket data correction; confirm the scenario/intent first.**<br><br>**Fix:** Check the intended invalid-terminal negative and its sidecar before treating an environment placeholder as a readiness defect.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "The Terminal Identifier must be assigned by and set up at BUYPASS." - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br><br>
**Detailed report:** [Data element defect 13](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009741** (BRDE_TS1_TC43)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Terminal Identifier contains a character outside its character type (AN)"*<br>**Goal:** Terminal Identifier contains a character outside its character type (AN)<br>**File:** `TD-TC-009741.json`, status `ready`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `092`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5166930238679663`**<br>• **Card Discretionary Block Data** = **`270920152396555`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`AAAAAAAAAAAAAAAAAAAAA#`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **POS Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **Terminal Capability**: Length = **`002`**, Data = **`12`**<br>• Table `030` **Terminal Information**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case status is 'ready', but its Terminal Identifier is still a placeholder. ⚠️<br>• **Actual** = `status` = `ready` ⚠️<br>• **Expected** = `status` = `requires_review` (not `ready`) until the real Terminal Identifier is supplied.<br><br>**Corrected version.** Check the intended invalid-terminal negative and its sidecar before treating an environment placeholder as a readiness defect.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 9](<../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L9>)) → `status`

</td>
</tr>
<tr>
<td align="left" valign="top">

36

</td>
<td align="left" valign="top">

**1 TC** (Data element)<br>TC-010462 → TD-TC-010462.json

</td>
<td align="left" valign="top">

**Test design / labelling defect**<br>(The omitted and empty Terminal Identifier tests send the same empty value)<br>`C-08`

</td>
<td align="left" valign="top">

**The omitted and empty Terminal Identifier tests send the same empty value.**<br><br>Apart from the Sequence Number the message is identical to TC-010010 (all segments compared). TC-010010 expects 1; this test expects 1. What makes the two tests different is not in the message sent to BUYPASS.<br><br>**Review:** ❌ confirmed for this example.<br><br>**Fix:** Make 'omitted' genuinely omit the field and 'empty' explicitly send an empty field, or remove the duplicate objective.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Data element defect 25](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p25>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010462** (BRDE_TS34_TC7)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS TransArmor Key Load Request – Message structure: Required field Terminal Identifier omitted"*<br>**Goal:** Required field Terminal Identifier omitted<br>**File:** `TD-TC-010462.json`, status `ready`<br><br>**Step 1: Message type.** `TransArmor Key Load Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 116). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 116 (TransArmor Load), Length `046`.**<br>• **SequenceNumber** = **`000001`**<br>• **Terminal Identifier** = **empty**<br>• **LoadType** = **`K`**<br>• **HardwareVersion** = **`G7S0Q4B2`**<br>• **SoftwareVersion** = **`X06F44JP`**<br>• **FirmwareVersion** = **`IL34ZCZ7`**<br>• **KeyID** = **empty**<br><br>**What is wrong.** Apart from the Sequence Number the message is identical to TC-010010 (all segments compared). TC-010010 expects 1; this test expects 1. What makes the two tests different is not in the message sent to BUYPASS. ❌<br>• **Actual** = `expected 1 vs 1` ❌<br>• **Expected** = Check the difference on the device / in the response; optionally use another card.<br><br>**Corrected version.** Make 'omitted' genuinely omit the field and 'empty' explicitly send an empty field, or remove the duplicate objective.<br><br>**Check by hand:** TD-TC-010462.json vs TD-TC-010010.json

</td>
</tr>
<tr>
<td align="left" valign="top">

37

</td>
<td align="left" valign="top">

**120 TCs** (Data element)<br>TC-009833 → TD-TC-009833.json<br>TC-009838 → TD-TC-009838.json<br>TC-009842 → TD-TC-009842.json<br>TC-009845 → TD-TC-009845.json<br>TC-009852 → TD-TC-009852.json<br>TC-009856 → TD-TC-009856.json<br>TC-009861 → TD-TC-009861.json<br>TC-009866 → TD-TC-009866.json<br>TC-009871 → TD-TC-009871.json<br>TC-009872 → TD-TC-009872.json<br>TC-009874 → TD-TC-009874.json<br>TC-009878 → TD-TC-009878.json<br>TC-009882 → TD-TC-009882.json<br>TC-009883 → TD-TC-009883.json<br>TC-009885 → TD-TC-009885.json<br>TC-009891 → TD-TC-009891.json<br>TC-009896 → TD-TC-009896.json<br>TC-009897 → TD-TC-009897.json<br>TC-009899 → TD-TC-009899.json<br>TC-009903 → TD-TC-009903.json<br>TC-009904 → TD-TC-009904.json<br>TC-009909 → TD-TC-009909.json<br>TC-009914 → TD-TC-009914.json<br>TC-009921 → TD-TC-009921.json<br>TC-009927 → TD-TC-009927.json<br>TC-009931 → TD-TC-009931.json<br>TC-009934 → TD-TC-009934.json<br>TC-009939 → TD-TC-009939.json<br>TC-009940 → TD-TC-009940.json<br>TC-009942 → TD-TC-009942.json<br>TC-009947 → TD-TC-009947.json<br>TC-009952 → TD-TC-009952.json<br>TC-009957 → TD-TC-009957.json<br>TC-009961 → TD-TC-009961.json<br>TC-009962 → TD-TC-009962.json<br>TC-009964 → TD-TC-009964.json<br>TC-010000 → TD-TC-010000.json<br>TC-010005 → TD-TC-010005.json<br>TC-010006 → TD-TC-010006.json<br>TC-010008 → TD-TC-010008.json<br>TC-010013 → TD-TC-010013.json<br>TC-010017 → TD-TC-010017.json<br>TC-010022 → TD-TC-010022.json<br>TC-010027 → TD-TC-010027.json<br>TC-010034 → TD-TC-010034.json<br>TC-010039 → TD-TC-010039.json<br>TC-010040 → TD-TC-010040.json<br>TC-010042 → TD-TC-010042.json<br>TC-010047 → TD-TC-010047.json<br>TC-010054 → TD-TC-010054.json<br>TC-010060 → TD-TC-010060.json<br>TC-010065 → TD-TC-010065.json<br>TC-010070 → TD-TC-010070.json<br>TC-010076 → TD-TC-010076.json<br>TC-010081 → TD-TC-010081.json<br>TC-010086 → TD-TC-010086.json<br>TC-010094 → TD-TC-010094.json<br>TC-010099 → TD-TC-010099.json<br>TC-010104 → TD-TC-010104.json<br>TC-010108 → TD-TC-010108.json<br>TC-010111 → TD-TC-010111.json<br>TC-010118 → TD-TC-010118.json<br>TC-010122 → TD-TC-010122.json<br>TC-010127 → TD-TC-010127.json<br>TC-010132 → TD-TC-010132.json<br>TC-010137 → TD-TC-010137.json<br>TC-010138 → TD-TC-010138.json<br>TC-010140 → TD-TC-010140.json<br>TC-010145 → TD-TC-010145.json<br>TC-010150 → TD-TC-010150.json<br>TC-010154 → TD-TC-010154.json<br>TC-010158 → TD-TC-010158.json<br>TC-010159 → TD-TC-010159.json<br>TC-010161 → TD-TC-010161.json<br>TC-010167 → TD-TC-010167.json<br>TC-010172 → TD-TC-010172.json<br>TC-010173 → TD-TC-010173.json<br>TC-010175 → TD-TC-010175.json<br>TC-010179 → TD-TC-010179.json<br>TC-010180 → TD-TC-010180.json<br>TC-010240 → TD-TC-010240.json<br>TC-010245 → TD-TC-010245.json<br>TC-010246 → TD-TC-010246.json<br>TC-010248 → TD-TC-010248.json<br>TC-010253 → TD-TC-010253.json<br>TC-010257 → TD-TC-010257.json<br>TC-010262 → TD-TC-010262.json<br>TC-010267 → TD-TC-010267.json<br>TC-010272 → TD-TC-010272.json<br>TC-010282 → TD-TC-010282.json<br>TC-010288 → TD-TC-010288.json<br>TC-010294 → TD-TC-010294.json<br>TC-010299 → TD-TC-010299.json<br>TC-010304 → TD-TC-010304.json<br>TC-010310 → TD-TC-010310.json<br>TC-010316 → TD-TC-010316.json<br>TC-010321 → TD-TC-010321.json<br>TC-010325 → TD-TC-010325.json<br>TC-010330 → TD-TC-010330.json<br>TC-010336 → TD-TC-010336.json<br>TC-010341 → TD-TC-010341.json<br>TC-010345 → TD-TC-010345.json<br>TC-010350 → TD-TC-010350.json<br>TC-010449 → TD-TC-010449.json<br>TC-010450 → TD-TC-010450.json<br>TC-010455 → TD-TC-010455.json<br>TC-010456 → TD-TC-010456.json<br>TC-010466 → TD-TC-010466.json<br>TC-010467 → TD-TC-010467.json<br>TC-010482 → TD-TC-010482.json<br>TC-010483 → TD-TC-010483.json<br>TC-010501 → TD-TC-010501.json<br>TC-010502 → TD-TC-010502.json<br>TC-010514 → TD-TC-010514.json<br>TC-010520 → TD-TC-010520.json<br>TC-010526 → TD-TC-010526.json<br>TC-010529 → TD-TC-010529.json<br>TC-010532 → TD-TC-010532.json<br>TC-010538 → TD-TC-010538.json<br>TC-010544 → TD-TC-010544.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The Totals test accepts several response codes without a settled host setup)<br>`C-04`

</td>
<td align="left" valign="top">

**The Totals test accepts several response codes without a settled host setup.**<br><br>**What the checker reports:** The test case accepts any of 5 = Approved - Totals; 6 = Approved - Totals with electronic mail retrieval pending; B = Approved - Totals with electronic mail retrieval pending and proprietary data pending; D = Approved - Totals with proprietary data pending; N = Approved - Totals with Proprietary Host Discount data pending; W = Approved - Totals with Proprietary Custom Receipt Text pending for the purchase step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Define the host pending-data state and then choose the response expected for that setup.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "5 Approved—Totals" - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "6 Approved—Totals with electronic mail retrieval pending" - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Data element defect 26](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p26>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009833** (BRDE_TS6_TC13)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted"*<br>**Goal:** Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted<br>**File:** `TD-TC-009833.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 105 (Totals), Length `084`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br><br>**The question.** The test case accepts any of 5 = Approved - Totals; 6 = Approved - Totals with electronic mail retrieval pending; B = Approved - Totals with electronic mail retrieval pending and proprietary data pending; D = Approved - Totals with proprietary data pending; N = Approved - Totals with Proprietary Host Discount data pending; W = Approved - Totals with Proprietary Custom Receipt Text pending for the purchase step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 1)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** Define the host pending-data state and then choose the response expected for that setup.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 101](<../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L101>)) → `expected_response.response_code (step 1)`

</td>
</tr>
<tr>
<td align="left" valign="top">

38

</td>
<td align="left" valign="top">

**559 TCs** (Data element)<br>TC-009733 → TD-TC-009733.json<br>TC-009734 → TD-TC-009734.json<br>TC-009735 → TD-TC-009735.json<br>TC-009736 → TD-TC-009736.json<br>TC-009737 → TD-TC-009737.json<br>TC-009738 → TD-TC-009738.json<br>TC-009739 → TD-TC-009739.json<br>TC-009740 → TD-TC-009740.json<br>TC-009741 → TD-TC-009741.json<br>TC-009742 → TD-TC-009742.json<br>TC-009743 → TD-TC-009743.json<br>TC-009744 → TD-TC-009744.json<br>TC-009745 → TD-TC-009745.json<br>TC-009746 → TD-TC-009746.json<br>TC-009747 → TD-TC-009747.json<br>TC-009748 → TD-TC-009748.json<br>TC-009749 → TD-TC-009749.json<br>TC-009750 → TD-TC-009750.json<br>TC-009751 → TD-TC-009751.json<br>TC-009752 → TD-TC-009752.json<br>TC-009753 → TD-TC-009753.json<br>TC-009754 → TD-TC-009754.json<br>TC-009755 → TD-TC-009755.json<br>TC-009756 → TD-TC-009756.json<br>TC-009757 → TD-TC-009757.json<br>TC-009761 → TD-TC-009761.json<br>TC-009762 → TD-TC-009762.json<br>TC-009763 → TD-TC-009763.json<br>TC-009767 → TD-TC-009767.json<br>TC-009768 → TD-TC-009768.json<br>TC-009769 → TD-TC-009769.json<br>TC-009772 → TD-TC-009772.json<br>TC-009773 → TD-TC-009773.json<br>TC-009774 → TD-TC-009774.json<br>TC-009779 → TD-TC-009779.json<br>TC-009780 → TD-TC-009780.json<br>TC-009781 → TD-TC-009781.json<br>TC-009785 → TD-TC-009785.json<br>TC-009786 → TD-TC-009786.json<br>TC-009787 → TD-TC-009787.json<br>TC-009788 → TD-TC-009788.json<br>TC-009793 → TD-TC-009793.json<br>TC-009794 → TD-TC-009794.json<br>TC-009795 → TD-TC-009795.json<br>TC-009797 → TD-TC-009797.json<br>TC-009798 → TD-TC-009798.json<br>TC-009799 → TD-TC-009799.json<br>TC-009800 → TD-TC-009800.json<br>TC-009801 → TD-TC-009801.json<br>TC-009802 → TD-TC-009802.json<br>TC-009803 → TD-TC-009803.json<br>TC-009804 → TD-TC-009804.json<br>TC-009808 → TD-TC-009808.json<br>TC-009809 → TD-TC-009809.json<br>TC-009810 → TD-TC-009810.json<br>TC-009811 → TD-TC-009811.json<br>TC-009812 → TD-TC-009812.json<br>TC-009813 → TD-TC-009813.json<br>TC-009814 → TD-TC-009814.json<br>TC-009815 → TD-TC-009815.json<br>TC-009816 → TD-TC-009816.json<br>TC-009817 → TD-TC-009817.json<br>TC-009818 → TD-TC-009818.json<br>TC-009819 → TD-TC-009819.json<br>TC-009820 → TD-TC-009820.json<br>TC-009821 → TD-TC-009821.json<br>TC-009822 → TD-TC-009822.json<br>TC-009823 → TD-TC-009823.json<br>TC-009824 → TD-TC-009824.json<br>TC-009825 → TD-TC-009825.json<br>TC-009826 → TD-TC-009826.json<br>TC-009827 → TD-TC-009827.json<br>TC-009828 → TD-TC-009828.json<br>TC-009829 → TD-TC-009829.json<br>TC-009830 → TD-TC-009830.json<br>TC-009831 → TD-TC-009831.json<br>TC-009832 → TD-TC-009832.json<br>TC-009833 → TD-TC-009833.json<br>TC-009834 → TD-TC-009834.json<br>TC-009835 → TD-TC-009835.json<br>TC-009837 → TD-TC-009837.json<br>TC-009838 → TD-TC-009838.json<br>TC-009839 → TD-TC-009839.json<br>TC-009841 → TD-TC-009841.json<br>TC-009842 → TD-TC-009842.json<br>TC-009843 → TD-TC-009843.json<br>TC-009844 → TD-TC-009844.json<br>TC-009845 → TD-TC-009845.json<br>TC-009846 → TD-TC-009846.json<br>TC-009847 → TD-TC-009847.json<br>TC-009848 → TD-TC-009848.json<br>TC-009851 → TD-TC-009851.json<br>TC-009852 → TD-TC-009852.json<br>TC-009853 → TD-TC-009853.json<br>TC-009854 → TD-TC-009854.json<br>TC-009855 → TD-TC-009855.json<br>TC-009856 → TD-TC-009856.json<br>TC-009857 → TD-TC-009857.json<br>TC-009858 → TD-TC-009858.json<br>TC-009860 → TD-TC-009860.json<br>TC-009861 → TD-TC-009861.json<br>TC-009862 → TD-TC-009862.json<br>TC-009863 → TD-TC-009863.json<br>TC-009865 → TD-TC-009865.json<br>TC-009866 → TD-TC-009866.json<br>TC-009867 → TD-TC-009867.json<br>TC-009868 → TD-TC-009868.json<br>TC-009873 → TD-TC-009873.json<br>TC-009874 → TD-TC-009874.json<br>TC-009875 → TD-TC-009875.json<br>TC-009877 → TD-TC-009877.json<br>TC-009878 → TD-TC-009878.json<br>TC-009879 → TD-TC-009879.json<br>TC-009880 → TD-TC-009880.json<br>TC-009884 → TD-TC-009884.json<br>TC-009885 → TD-TC-009885.json<br>TC-009886 → TD-TC-009886.json<br>TC-009887 → TD-TC-009887.json<br>TC-009888 → TD-TC-009888.json<br>TC-009890 → TD-TC-009890.json<br>TC-009891 → TD-TC-009891.json<br>TC-009892 → TD-TC-009892.json<br>TC-009893 → TD-TC-009893.json<br>TC-009898 → TD-TC-009898.json<br>TC-009899 → TD-TC-009899.json<br>TC-009900 → TD-TC-009900.json<br>TC-009901 → TD-TC-009901.json<br>TC-009907 → TD-TC-009907.json<br>TC-009908 → TD-TC-009908.json<br>TC-009909 → TD-TC-009909.json<br>TC-009910 → TD-TC-009910.json<br>TC-009911 → TD-TC-009911.json<br>TC-009912 → TD-TC-009912.json<br>TC-009913 → TD-TC-009913.json<br>TC-009914 → TD-TC-009914.json<br>TC-009915 → TD-TC-009915.json<br>TC-009916 → TD-TC-009916.json<br>TC-009917 → TD-TC-009917.json<br>TC-009918 → TD-TC-009918.json<br>TC-009919 → TD-TC-009919.json<br>TC-009920 → TD-TC-009920.json<br>TC-009921 → TD-TC-009921.json<br>TC-009922 → TD-TC-009922.json<br>TC-009923 → TD-TC-009923.json<br>TC-009924 → TD-TC-009924.json<br>TC-009926 → TD-TC-009926.json<br>TC-009927 → TD-TC-009927.json<br>TC-009928 → TD-TC-009928.json<br>TC-009930 → TD-TC-009930.json<br>TC-009931 → TD-TC-009931.json<br>TC-009932 → TD-TC-009932.json<br>TC-009933 → TD-TC-009933.json<br>TC-009934 → TD-TC-009934.json<br>TC-009935 → TD-TC-009935.json<br>TC-009936 → TD-TC-009936.json<br>TC-009941 → TD-TC-009941.json<br>TC-009942 → TD-TC-009942.json<br>TC-009943 → TD-TC-009943.json<br>TC-009946 → TD-TC-009946.json<br>TC-009947 → TD-TC-009947.json<br>TC-009948 → TD-TC-009948.json<br>TC-009951 → TD-TC-009951.json<br>TC-009952 → TD-TC-009952.json<br>TC-009953 → TD-TC-009953.json<br>TC-009956 → TD-TC-009956.json<br>TC-009957 → TD-TC-009957.json<br>TC-009958 → TD-TC-009958.json<br>TC-009963 → TD-TC-009963.json<br>TC-009964 → TD-TC-009964.json<br>TC-009965 → TD-TC-009965.json<br>TC-009968 → TD-TC-009968.json<br>TC-009969 → TD-TC-009969.json<br>TC-009970 → TD-TC-009970.json<br>TC-009971 → TD-TC-009971.json<br>TC-009972 → TD-TC-009972.json<br>TC-009974 → TD-TC-009974.json<br>TC-009975 → TD-TC-009975.json<br>TC-009976 → TD-TC-009976.json<br>TC-009981 → TD-TC-009981.json<br>TC-009982 → TD-TC-009982.json<br>TC-009983 → TD-TC-009983.json<br>TC-009989 → TD-TC-009989.json<br>TC-009990 → TD-TC-009990.json<br>TC-009991 → TD-TC-009991.json<br>TC-009992 → TD-TC-009992.json<br>TC-009993 → TD-TC-009993.json<br>TC-009994 → TD-TC-009994.json<br>TC-009995 → TD-TC-009995.json<br>TC-009996 → TD-TC-009996.json<br>TC-009997 → TD-TC-009997.json<br>TC-009998 → TD-TC-009998.json<br>TC-009999 → TD-TC-009999.json<br>TC-010000 → TD-TC-010000.json<br>TC-010001 → TD-TC-010001.json<br>TC-010002 → TD-TC-010002.json<br>TC-010007 → TD-TC-010007.json<br>TC-010008 → TD-TC-010008.json<br>TC-010009 → TD-TC-010009.json<br>TC-010010 → TD-TC-010010.json<br>TC-010011 → TD-TC-010011.json<br>TC-010012 → TD-TC-010012.json<br>TC-010013 → TD-TC-010013.json<br>TC-010014 → TD-TC-010014.json<br>TC-010015 → TD-TC-010015.json<br>TC-010016 → TD-TC-010016.json<br>TC-010017 → TD-TC-010017.json<br>TC-010018 → TD-TC-010018.json<br>TC-010019 → TD-TC-010019.json<br>TC-010021 → TD-TC-010021.json<br>TC-010022 → TD-TC-010022.json<br>TC-010023 → TD-TC-010023.json<br>TC-010024 → TD-TC-010024.json<br>TC-010026 → TD-TC-010026.json<br>TC-010027 → TD-TC-010027.json<br>TC-010028 → TD-TC-010028.json<br>TC-010032 → TD-TC-010032.json<br>TC-010033 → TD-TC-010033.json<br>TC-010034 → TD-TC-010034.json<br>TC-010035 → TD-TC-010035.json<br>TC-010036 → TD-TC-010036.json<br>TC-010041 → TD-TC-010041.json<br>TC-010042 → TD-TC-010042.json<br>TC-010043 → TD-TC-010043.json<br>TC-010044 → TD-TC-010044.json<br>TC-010045 → TD-TC-010045.json<br>TC-010046 → TD-TC-010046.json<br>TC-010047 → TD-TC-010047.json<br>TC-010048 → TD-TC-010048.json<br>TC-010049 → TD-TC-010049.json<br>TC-010050 → TD-TC-010050.json<br>TC-010051 → TD-TC-010051.json<br>TC-010052 → TD-TC-010052.json<br>TC-010053 → TD-TC-010053.json<br>TC-010054 → TD-TC-010054.json<br>TC-010055 → TD-TC-010055.json<br>TC-010056 → TD-TC-010056.json<br>TC-010057 → TD-TC-010057.json<br>TC-010085 → TD-TC-010085.json<br>TC-010086 → TD-TC-010086.json<br>TC-010087 → TD-TC-010087.json<br>TC-010088 → TD-TC-010088.json<br>TC-010092 → TD-TC-010092.json<br>TC-010093 → TD-TC-010093.json<br>TC-010094 → TD-TC-010094.json<br>TC-010095 → TD-TC-010095.json<br>TC-010096 → TD-TC-010096.json<br>TC-010097 → TD-TC-010097.json<br>TC-010098 → TD-TC-010098.json<br>TC-010099 → TD-TC-010099.json<br>TC-010100 → TD-TC-010100.json<br>TC-010101 → TD-TC-010101.json<br>TC-010103 → TD-TC-010103.json<br>TC-010104 → TD-TC-010104.json<br>TC-010105 → TD-TC-010105.json<br>TC-010107 → TD-TC-010107.json<br>TC-010108 → TD-TC-010108.json<br>TC-010109 → TD-TC-010109.json<br>TC-010110 → TD-TC-010110.json<br>TC-010111 → TD-TC-010111.json<br>TC-010112 → TD-TC-010112.json<br>TC-010113 → TD-TC-010113.json<br>TC-010114 → TD-TC-010114.json<br>TC-010117 → TD-TC-010117.json<br>TC-010118 → TD-TC-010118.json<br>TC-010119 → TD-TC-010119.json<br>TC-010120 → TD-TC-010120.json<br>TC-010121 → TD-TC-010121.json<br>TC-010122 → TD-TC-010122.json<br>TC-010123 → TD-TC-010123.json<br>TC-010124 → TD-TC-010124.json<br>TC-010126 → TD-TC-010126.json<br>TC-010127 → TD-TC-010127.json<br>TC-010128 → TD-TC-010128.json<br>TC-010129 → TD-TC-010129.json<br>TC-010131 → TD-TC-010131.json<br>TC-010132 → TD-TC-010132.json<br>TC-010133 → TD-TC-010133.json<br>TC-010134 → TD-TC-010134.json<br>TC-010149 → TD-TC-010149.json<br>TC-010150 → TD-TC-010150.json<br>TC-010151 → TD-TC-010151.json<br>TC-010153 → TD-TC-010153.json<br>TC-010154 → TD-TC-010154.json<br>TC-010155 → TD-TC-010155.json<br>TC-010156 → TD-TC-010156.json<br>TC-010160 → TD-TC-010160.json<br>TC-010161 → TD-TC-010161.json<br>TC-010162 → TD-TC-010162.json<br>TC-010163 → TD-TC-010163.json<br>TC-010164 → TD-TC-010164.json<br>TC-010166 → TD-TC-010166.json<br>TC-010167 → TD-TC-010167.json<br>TC-010168 → TD-TC-010168.json<br>TC-010169 → TD-TC-010169.json<br>TC-010174 → TD-TC-010174.json<br>TC-010175 → TD-TC-010175.json<br>TC-010176 → TD-TC-010176.json<br>TC-010177 → TD-TC-010177.json<br>TC-010183 → TD-TC-010183.json<br>TC-010184 → TD-TC-010184.json<br>TC-010185 → TD-TC-010185.json<br>TC-010186 → TD-TC-010186.json<br>TC-010188 → TD-TC-010188.json<br>TC-010189 → TD-TC-010189.json<br>TC-010190 → TD-TC-010190.json<br>TC-010191 → TD-TC-010191.json<br>TC-010193 → TD-TC-010193.json<br>TC-010194 → TD-TC-010194.json<br>TC-010195 → TD-TC-010195.json<br>TC-010196 → TD-TC-010196.json<br>TC-010200 → TD-TC-010200.json<br>TC-010201 → TD-TC-010201.json<br>TC-010202 → TD-TC-010202.json<br>TC-010203 → TD-TC-010203.json<br>TC-010204 → TD-TC-010204.json<br>TC-010205 → TD-TC-010205.json<br>TC-010207 → TD-TC-010207.json<br>TC-010208 → TD-TC-010208.json<br>TC-010209 → TD-TC-010209.json<br>TC-010210 → TD-TC-010210.json<br>TC-010216 → TD-TC-010216.json<br>TC-010217 → TD-TC-010217.json<br>TC-010218 → TD-TC-010218.json<br>TC-010219 → TD-TC-010219.json<br>TC-010223 → TD-TC-010223.json<br>TC-010224 → TD-TC-010224.json<br>TC-010225 → TD-TC-010225.json<br>TC-010226 → TD-TC-010226.json<br>TC-010227 → TD-TC-010227.json<br>TC-010228 → TD-TC-010228.json<br>TC-010229 → TD-TC-010229.json<br>TC-010230 → TD-TC-010230.json<br>TC-010231 → TD-TC-010231.json<br>TC-010232 → TD-TC-010232.json<br>TC-010233 → TD-TC-010233.json<br>TC-010234 → TD-TC-010234.json<br>TC-010235 → TD-TC-010235.json<br>TC-010236 → TD-TC-010236.json<br>TC-010237 → TD-TC-010237.json<br>TC-010238 → TD-TC-010238.json<br>TC-010239 → TD-TC-010239.json<br>TC-010240 → TD-TC-010240.json<br>TC-010241 → TD-TC-010241.json<br>TC-010242 → TD-TC-010242.json<br>TC-010247 → TD-TC-010247.json<br>TC-010248 → TD-TC-010248.json<br>TC-010249 → TD-TC-010249.json<br>TC-010250 → TD-TC-010250.json<br>TC-010251 → TD-TC-010251.json<br>TC-010252 → TD-TC-010252.json<br>TC-010253 → TD-TC-010253.json<br>TC-010254 → TD-TC-010254.json<br>TC-010255 → TD-TC-010255.json<br>TC-010256 → TD-TC-010256.json<br>TC-010257 → TD-TC-010257.json<br>TC-010258 → TD-TC-010258.json<br>TC-010259 → TD-TC-010259.json<br>TC-010261 → TD-TC-010261.json<br>TC-010262 → TD-TC-010262.json<br>TC-010263 → TD-TC-010263.json<br>TC-010264 → TD-TC-010264.json<br>TC-010266 → TD-TC-010266.json<br>TC-010267 → TD-TC-010267.json<br>TC-010268 → TD-TC-010268.json<br>TC-010269 → TD-TC-010269.json<br>TC-010271 → TD-TC-010271.json<br>TC-010272 → TD-TC-010272.json<br>TC-010273 → TD-TC-010273.json<br>TC-010274 → TD-TC-010274.json<br>TC-010275 → TD-TC-010275.json<br>TC-010280 → TD-TC-010280.json<br>TC-010281 → TD-TC-010281.json<br>TC-010282 → TD-TC-010282.json<br>TC-010283 → TD-TC-010283.json<br>TC-010284 → TD-TC-010284.json<br>TC-010285 → TD-TC-010285.json<br>TC-010286 → TD-TC-010286.json<br>TC-010287 → TD-TC-010287.json<br>TC-010288 → TD-TC-010288.json<br>TC-010289 → TD-TC-010289.json<br>TC-010290 → TD-TC-010290.json<br>TC-010291 → TD-TC-010291.json<br>TC-010292 → TD-TC-010292.json<br>TC-010293 → TD-TC-010293.json<br>TC-010294 → TD-TC-010294.json<br>TC-010295 → TD-TC-010295.json<br>TC-010296 → TD-TC-010296.json<br>TC-010298 → TD-TC-010298.json<br>TC-010299 → TD-TC-010299.json<br>TC-010300 → TD-TC-010300.json<br>TC-010301 → TD-TC-010301.json<br>TC-010303 → TD-TC-010303.json<br>TC-010304 → TD-TC-010304.json<br>TC-010305 → TD-TC-010305.json<br>TC-010306 → TD-TC-010306.json<br>TC-010308 → TD-TC-010308.json<br>TC-010309 → TD-TC-010309.json<br>TC-010310 → TD-TC-010310.json<br>TC-010311 → TD-TC-010311.json<br>TC-010312 → TD-TC-010312.json<br>TC-010313 → TD-TC-010313.json<br>TC-010314 → TD-TC-010314.json<br>TC-010315 → TD-TC-010315.json<br>TC-010316 → TD-TC-010316.json<br>TC-010317 → TD-TC-010317.json<br>TC-010318 → TD-TC-010318.json<br>TC-010319 → TD-TC-010319.json<br>TC-010320 → TD-TC-010320.json<br>TC-010321 → TD-TC-010321.json<br>TC-010322 → TD-TC-010322.json<br>TC-010323 → TD-TC-010323.json<br>TC-010324 → TD-TC-010324.json<br>TC-010325 → TD-TC-010325.json<br>TC-010326 → TD-TC-010326.json<br>TC-010327 → TD-TC-010327.json<br>TC-010329 → TD-TC-010329.json<br>TC-010330 → TD-TC-010330.json<br>TC-010331 → TD-TC-010331.json<br>TC-010332 → TD-TC-010332.json<br>TC-010334 → TD-TC-010334.json<br>TC-010335 → TD-TC-010335.json<br>TC-010336 → TD-TC-010336.json<br>TC-010337 → TD-TC-010337.json<br>TC-010338 → TD-TC-010338.json<br>TC-010339 → TD-TC-010339.json<br>TC-010340 → TD-TC-010340.json<br>TC-010341 → TD-TC-010341.json<br>TC-010342 → TD-TC-010342.json<br>TC-010343 → TD-TC-010343.json<br>TC-010344 → TD-TC-010344.json<br>TC-010345 → TD-TC-010345.json<br>TC-010346 → TD-TC-010346.json<br>TC-010347 → TD-TC-010347.json<br>TC-010349 → TD-TC-010349.json<br>TC-010350 → TD-TC-010350.json<br>TC-010351 → TD-TC-010351.json<br>TC-010352 → TD-TC-010352.json<br>TC-010354 → TD-TC-010354.json<br>TC-010355 → TD-TC-010355.json<br>TC-010356 → TD-TC-010356.json<br>TC-010357 → TD-TC-010357.json<br>TC-010358 → TD-TC-010358.json<br>TC-010359 → TD-TC-010359.json<br>TC-010368 → TD-TC-010368.json<br>TC-010369 → TD-TC-010369.json<br>TC-010370 → TD-TC-010370.json<br>TC-010371 → TD-TC-010371.json<br>TC-010372 → TD-TC-010372.json<br>TC-010373 → TD-TC-010373.json<br>TC-010374 → TD-TC-010374.json<br>TC-010375 → TD-TC-010375.json<br>TC-010376 → TD-TC-010376.json<br>TC-010377 → TD-TC-010377.json<br>TC-010378 → TD-TC-010378.json<br>TC-010379 → TD-TC-010379.json<br>TC-010380 → TD-TC-010380.json<br>TC-010381 → TD-TC-010381.json<br>TC-010382 → TD-TC-010382.json<br>TC-010383 → TD-TC-010383.json<br>TC-010384 → TD-TC-010384.json<br>TC-010385 → TD-TC-010385.json<br>TC-010386 → TD-TC-010386.json<br>TC-010387 → TD-TC-010387.json<br>TC-010388 → TD-TC-010388.json<br>TC-010389 → TD-TC-010389.json<br>TC-010390 → TD-TC-010390.json<br>TC-010391 → TD-TC-010391.json<br>TC-010392 → TD-TC-010392.json<br>TC-010393 → TD-TC-010393.json<br>TC-010394 → TD-TC-010394.json<br>TC-010395 → TD-TC-010395.json<br>TC-010396 → TD-TC-010396.json<br>TC-010397 → TD-TC-010397.json<br>TC-010398 → TD-TC-010398.json<br>TC-010399 → TD-TC-010399.json<br>TC-010400 → TD-TC-010400.json<br>TC-010401 → TD-TC-010401.json<br>TC-010402 → TD-TC-010402.json<br>TC-010403 → TD-TC-010403.json<br>TC-010404 → TD-TC-010404.json<br>TC-010405 → TD-TC-010405.json<br>TC-010406 → TD-TC-010406.json<br>TC-010407 → TD-TC-010407.json<br>TC-010408 → TD-TC-010408.json<br>TC-010416 → TD-TC-010416.json<br>TC-010417 → TD-TC-010417.json<br>TC-010418 → TD-TC-010418.json<br>TC-010419 → TD-TC-010419.json<br>TC-010420 → TD-TC-010420.json<br>TC-010421 → TD-TC-010421.json<br>TC-010422 → TD-TC-010422.json<br>TC-010423 → TD-TC-010423.json<br>TC-010424 → TD-TC-010424.json<br>TC-010425 → TD-TC-010425.json<br>TC-010426 → TD-TC-010426.json<br>TC-010427 → TD-TC-010427.json<br>TC-010428 → TD-TC-010428.json<br>TC-010429 → TD-TC-010429.json<br>TC-010430 → TD-TC-010430.json<br>TC-010431 → TD-TC-010431.json<br>TC-010432 → TD-TC-010432.json<br>TC-010433 → TD-TC-010433.json<br>TC-010434 → TD-TC-010434.json<br>TC-010435 → TD-TC-010435.json<br>TC-010436 → TD-TC-010436.json<br>TC-010437 → TD-TC-010437.json<br>TC-010438 → TD-TC-010438.json<br>TC-010439 → TD-TC-010439.json<br>TC-010440 → TD-TC-010440.json<br>TC-010441 → TD-TC-010441.json<br>TC-010442 → TD-TC-010442.json<br>TC-010443 → TD-TC-010443.json<br>TC-010444 → TD-TC-010444.json<br>TC-010445 → TD-TC-010445.json<br>TC-010446 → TD-TC-010446.json<br>TC-010447 → TD-TC-010447.json<br>TC-010448 → TD-TC-010448.json<br>TC-010461 → TD-TC-010461.json<br>TC-010462 → TD-TC-010462.json<br>TC-010463 → TD-TC-010463.json<br>TC-010464 → TD-TC-010464.json<br>TC-010465 → TD-TC-010465.json<br>TC-010472 → TD-TC-010472.json<br>TC-010473 → TD-TC-010473.json<br>TC-010474 → TD-TC-010474.json<br>TC-010475 → TD-TC-010475.json<br>TC-010476 → TD-TC-010476.json<br>TC-010488 → TD-TC-010488.json<br>TC-010489 → TD-TC-010489.json<br>TC-010490 → TD-TC-010490.json<br>TC-010491 → TD-TC-010491.json<br>TC-010492 → TD-TC-010492.json<br>TC-010493 → TD-TC-010493.json<br>TC-010494 → TD-TC-010494.json<br>TC-010497 → TD-TC-010497.json<br>TC-010498 → TD-TC-010498.json<br>TC-010499 → TD-TC-010499.json<br>TC-010500 → TD-TC-010500.json<br>TC-010507 → TD-TC-010507.json<br>TC-010508 → TD-TC-010508.json<br>TC-010509 → TD-TC-010509.json<br>TC-010510 → TD-TC-010510.json<br>TC-010511 → TD-TC-010511.json<br>TC-010512 → TD-TC-010512.json<br>TC-010513 → TD-TC-010513.json<br>TC-010522 → TD-TC-010522.json<br>TC-010523 → TD-TC-010523.json<br>TC-010524 → TD-TC-010524.json<br>TC-010525 → TD-TC-010525.json<br>TC-010528 → TD-TC-010528.json<br>TC-010531 → TD-TC-010531.json<br>TC-010534 → TD-TC-010534.json<br>TC-010535 → TD-TC-010535.json<br>TC-010536 → TD-TC-010536.json<br>TC-010537 → TD-TC-010537.json<br>TC-010540 → TD-TC-010540.json<br>TC-010541 → TD-TC-010541.json<br>TC-010542 → TD-TC-010542.json<br>TC-010543 → TD-TC-010543.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(A Segment Type summary is presented as an exact quotation)<br>`Q-03`

</td>
<td align="left" valign="top">

**A Segment Type summary is presented as an exact quotation.**<br><br>**What the checker reports:** The test case quotes "Segment Type: N max 3, fixed 100" for p.408. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Use an exact ATL105 quotation or label the extracted attributes as a summary.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Data element defect 27](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p27>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009733** (BRDE_TS1_TC70)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Segment Type differs from its fixed value '100'"*<br>**Goal:** Segment Type differs from its fixed value '100'<br>**File:** `TD-TC-009733.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 101, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 101 (Standard Message), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5118448214534835`**<br>• **Card Discretionary Block Data** = **`311120125911305`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **POS Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **Terminal Capability**: Length = **`002`**, Data = **`12`**<br>• Table `030` **Terminal Information**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "Segment Type: N max 3, fixed 100" for p.408. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[0]` = `p.408: "Segment Type: N max 3, fixed 100"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Use an exact ATL105 quotation or label the extracted attributes as a summary.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 1](<../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L1>)) → `spec_basis[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

39

</td>
<td align="left" valign="top">

**38 TCs** (Data element)<br>TC-009836 → TD-TC-009836.json<br>TC-010059 → TD-TC-010059.json<br>TC-010060 → TD-TC-010060.json<br>TC-010061 → TD-TC-010061.json<br>TC-010062 → TD-TC-010062.json<br>TC-010064 → TD-TC-010064.json<br>TC-010065 → TD-TC-010065.json<br>TC-010066 → TD-TC-010066.json<br>TC-010067 → TD-TC-010067.json<br>TC-010069 → TD-TC-010069.json<br>TC-010070 → TD-TC-010070.json<br>TC-010071 → TD-TC-010071.json<br>TC-010072 → TD-TC-010072.json<br>TC-010073 → TD-TC-010073.json<br>TC-010075 → TD-TC-010075.json<br>TC-010076 → TD-TC-010076.json<br>TC-010077 → TD-TC-010077.json<br>TC-010078 → TD-TC-010078.json<br>TC-010080 → TD-TC-010080.json<br>TC-010081 → TD-TC-010081.json<br>TC-010082 → TD-TC-010082.json<br>TC-010083 → TD-TC-010083.json<br>TC-010102 → TD-TC-010102.json<br>TC-010139 → TD-TC-010139.json<br>TC-010140 → TD-TC-010140.json<br>TC-010141 → TD-TC-010141.json<br>TC-010142 → TD-TC-010142.json<br>TC-010144 → TD-TC-010144.json<br>TC-010145 → TD-TC-010145.json<br>TC-010146 → TD-TC-010146.json<br>TC-010147 → TD-TC-010147.json<br>TC-010477 → TD-TC-010477.json<br>TC-010478 → TD-TC-010478.json<br>TC-010479 → TD-TC-010479.json<br>TC-010480 → TD-TC-010480.json<br>TC-010481 → TD-TC-010481.json<br>TC-010495 → TD-TC-010495.json<br>TC-010496 → TD-TC-010496.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quoted Prompt Code text cannot be found in ATL105)<br>`Q-01`

</td>
<td align="left" valign="top">

**The quoted Prompt Code text cannot be found in ATL105.**<br><br>**What the checker reports:** The test case quotes "Prompt Code: AN max 4, fixed 990" for p.400. Not found in ATL105.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Replace the unsupported quotation with the actual ATL105 text for the field.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Data element defect 28](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p28>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009836** (BRDE_TS6_TC57)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Prompt Code differs from its fixed value '990'"*<br>**Goal:** Prompt Code differs from its fixed value '990'<br>**File:** `TD-TC-009836.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 105 (Totals), Length `084`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`991`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br><br>**The question.** The test case quotes "Prompt Code: AN max 4, fixed 990" for p.400. Not found in ATL105. ⚠️<br>• **Actual** = `spec_basis[0]` = `p.400: "Prompt Code: AN max 4, fixed 990"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Replace the unsupported quotation with the actual ATL105 text for the field.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 104](<../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L104>)) → `spec_basis[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

40

</td>
<td align="left" valign="top">

**29 TCs** (Data element)<br>TC-010360 → TD-TC-010360.json<br>TC-010361 → TD-TC-010361.json<br>TC-010366 → TD-TC-010366.json<br>TC-010409 → TD-TC-010409.json<br>TC-010410 → TD-TC-010410.json<br>TC-010414 → TD-TC-010414.json<br>TC-010449 → TD-TC-010449.json<br>TC-010450 → TD-TC-010450.json<br>TC-010453 → TD-TC-010453.json<br>TC-010455 → TD-TC-010455.json<br>TC-010456 → TD-TC-010456.json<br>TC-010459 → TD-TC-010459.json<br>TC-010466 → TD-TC-010466.json<br>TC-010467 → TD-TC-010467.json<br>TC-010470 → TD-TC-010470.json<br>TC-010482 → TD-TC-010482.json<br>TC-010483 → TD-TC-010483.json<br>TC-010486 → TD-TC-010486.json<br>TC-010501 → TD-TC-010501.json<br>TC-010502 → TD-TC-010502.json<br>TC-010505 → TD-TC-010505.json<br>TC-010514 → TD-TC-010514.json<br>TC-010518 → TD-TC-010518.json<br>TC-010520 → TD-TC-010520.json<br>TC-010526 → TD-TC-010526.json<br>TC-010529 → TD-TC-010529.json<br>TC-010532 → TD-TC-010532.json<br>TC-010538 → TD-TC-010538.json<br>TC-010544 → TD-TC-010544.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The specification basis has no page and only says 'minimal')<br>`Q-01`

</td>
<td align="left" valign="top">

**The specification basis has no page and only says 'minimal'.**<br><br>**What the checker reports:** The spec_basis entry quotes "minimal" with page = null, so it cannot be traced to ATL105. The text is a summary of the element's attributes, not an ATL105 sentence.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Add a traceable ATL105 page and its actual supporting sentence.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Data element defect 29](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p29>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010360** (BRDE_TS30_TC2)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Message structure: Minimal field-inclusion profile request is accepted"*<br>**Goal:** Minimal field-inclusion profile request is accepted<br>**File:** `TD-TC-010360.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5156619742420373`**<br>• **Card Discretionary Block Data** = **`320920180037866`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `026`.**<br>• Table `005` **POS Entry Mode**: Length = **`003`**, Data = **`911`**<br>• Table `031` **Terminal Capability**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The spec_basis entry quotes "minimal" with page = null, so it cannot be traced to ATL105. The text is a summary of the element's attributes, not an ATL105 sentence. ⚠️<br>• **Actual** = `spec_basis[0]` = `p.None: "minimal"` ⚠️<br>• **Expected** = Cite the Chapter 13 page of the element and quote its ATL105 text word for word.<br><br>**Corrected version.** Add a traceable ATL105 page and its actual supporting sentence.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 627](<../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L627>)) → `spec_basis[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

41

</td>
<td align="left" valign="top">

**22 TCs** (Data element)<br>TC-010362 → TD-TC-010362.json<br>TC-010363 → TD-TC-010363.json<br>TC-010364 → TD-TC-010364.json<br>TC-010365 → TD-TC-010365.json<br>TC-010367 → TD-TC-010367.json<br>TC-010411 → TD-TC-010411.json<br>TC-010412 → TD-TC-010412.json<br>TC-010413 → TD-TC-010413.json<br>TC-010415 → TD-TC-010415.json<br>TC-010452 → TD-TC-010452.json<br>TC-010454 → TD-TC-010454.json<br>TC-010458 → TD-TC-010458.json<br>TC-010460 → TD-TC-010460.json<br>TC-010484 → TD-TC-010484.json<br>TC-010485 → TD-TC-010485.json<br>TC-010487 → TD-TC-010487.json<br>TC-010503 → TD-TC-010503.json<br>TC-010504 → TD-TC-010504.json<br>TC-010506 → TD-TC-010506.json<br>TC-010516 → TD-TC-010516.json<br>TC-010517 → TD-TC-010517.json<br>TC-010519 → TD-TC-010519.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The specification basis lists rule IDs and pages but no quoted text)<br>`Q-01`

</td>
<td align="left" valign="top">

**The specification basis lists rule IDs and pages but no quoted text.**<br><br>**What the checker reports:** The spec_basis entry gives a rule id and a page but no ATL105 text, so the basis cannot be checked word for word.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Add the ATL105 sentence behind the listed rule IDs.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Data element defect 30](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p30>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010362** (BRDE_TS30_TC3)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Message structure: 111 Variable Information Data Segment present"*<br>**Goal:** 111 Variable Information Data Segment present<br>**File:** `TD-TC-010362.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5169510453402756`**<br>• **Card Discretionary Block Data** = **`311020188692558`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `026`.**<br>• Table `005` **POS Entry Mode**: Length = **`003`**, Data = **`911`**<br>• Table `031` **Terminal Capability**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The spec_basis entry gives a rule id and a page but no ATL105 text, so the basis cannot be checked word for word. ⚠️<br>• **Actual** = `spec_basis` = [{"rule_id": "BR-575-1", "page": 575, "source_id": "SRC-ATL105-PDF-001", "verbatim": false}, {"rule_id": "BR-575-4", "page": 575, "source_id": "SRC-ATL105-PDF-001", "verbatim": false}, {"rule_id": "BR-575-5", "page": 575, "source_id": "SRC-ATL105-PDF-001", "verbatim": false}, {"rule_id": "BR-610-3", "page": 610, "source_id": "SRC-ATL105-PDF-001", "verbatim": false}] ⚠️<br>• **Expected** = Add the ATL105 sentence the rule is based on.<br><br>**Corrected version.** Add the ATL105 sentence behind the listed rule IDs.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 629](<../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L629>)) → `spec_basis`

</td>
</tr>
<tr>
<td align="left" valign="top">

42

</td>
<td align="left" valign="top">

**10 TCs** (Data element)<br>TC-009974 → TD-TC-009974.json<br>TC-009975 → TD-TC-009975.json<br>TC-009976 → TD-TC-009976.json<br>TC-009977 → TD-TC-009977.json<br>TC-009978 → TD-TC-009978.json<br>TC-009979 → TD-TC-009979.json<br>TC-009980 → TD-TC-009980.json<br>TC-009981 → TD-TC-009981.json<br>TC-009982 → TD-TC-009982.json<br>TC-009983 → TD-TC-009983.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The POS Entry Mode table cites the wrong specification page)<br>`Q-02`

</td>
<td align="left" valign="top">

**The POS Entry Mode table cites the wrong specification page.**<br><br>**What the checker reports:** The test case cites p.246 for the POS Entry Mode table (Table 005). In ATL105 2026-4, 2026-4 PDF p.246 (printed 12-29) does not contain it; it is on 2026-4 PDF p.555 (printed Appendix I-6).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Correct the Table 005 citation from 2026-4 PDF page 246 to page 555; the data values are unchanged.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.548** (printed Appendix I-6), Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005): "Point-of-Service Entry Mode Information" - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548>)<br>
**ATL105 2026-3, PDF p.419** (printed 13-86): definition of Element 113 Variable Information (format, length and values) - [open PDF](<../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=419>)<br>**Compendium p.92**: Element 113 Variable Information, the field in the compendium - [open compendium](<../ATL105_Reference_Compendium.pdf#page=92>)<br><br>
**Detailed report:** [Data element defect 31](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p31>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009974** (BRDE_TS10_TC2)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment: Variable Information Length one byte over its documented maximum length (3)"*<br>**Goal:** Variable Information Length one byte over its documented maximum length (3)<br>**File:** `TD-TC-009974.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5165961855429828`**<br>• **Card Discretionary Block Data** = **`310220109219854`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `043`.**<br>• Table `005` **POS Entry Mode**: Length = **`0000`**, Data = **`000`**<br>• Table `031` **Terminal Capability**: Length = **`002`**, Data = **`12`**<br>• Table `030` **Terminal Information**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case cites p.246 for the POS Entry Mode table (Table 005). In ATL105 2026-4, 2026-4 PDF p.246 (printed 12-29) does not contain it; it is on 2026-4 PDF p.555 (printed Appendix I-6). ⚠️<br>• **Actual** = `request -> Variable Information Data Segment -> Variable Information (source_page), every step` = `null` ⚠️<br>• **Expected** = Change the cited page from 246 to 555. The data values are not affected.<br><br>**Corrected version.** Correct the Table 005 citation from 2026-4 PDF page 246 to page 555; the data values are unchanged.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 242](<../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L242>)) → `request -> Variable Information Data Segment -> Variable Information (source_page), every step`

</td>
</tr>
<tr>
<td align="left" valign="top">

43

</td>
<td align="left" valign="top">

**5 TCs** (Data element)<br>TC-009850 → TD-TC-009850.json<br>TC-009945 → TD-TC-009945.json<br>TC-009950 → TD-TC-009950.json<br>TC-009955 → TD-TC-009955.json<br>TC-010116 → TD-TC-010116.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The Totals Date quotation is on a different specification page)<br>`Q-02`

</td>
<td align="left" valign="top">

**The Totals Date quotation is on a different specification page.**<br><br>**What the checker reports:** The test case quotes "Format: MMDDYY" for p.419. Found on a different page, not the cited one (p.78, p.698).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Correct the cited date-format page using the source report; the quoted text itself is not the issue.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Data element defect 32](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p32>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009850** (BRDE_TS6_TC79)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Totals Date is not a valid MMDDYY value (impossible month / hour)"*<br>**Goal:** Totals Date is not a valid MMDDYY value (impossible month / hour)<br>**File:** `TD-TC-009850.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 105 (Totals), Length `084`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`130126`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br><br>**The question.** The test case quotes "Format: MMDDYY" for p.419. Found on a different page, not the cited one (p.78, p.698). ⚠️<br>• **Actual** = `spec_basis[0]` = `p.419: "Format: MMDDYY"` ⚠️<br>• **Expected** = `spec_basis[0].page` = `78` instead of `419` - the quoted text itself is right.<br><br>**Corrected version.** Correct the cited date-format page using the source report; the quoted text itself is not the issue.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 118](<../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L118>)) → `spec_basis[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

44

</td>
<td align="left" valign="top">

**3 TCs** (Data element)<br>TC-009758 → TD-TC-009758.json<br>TC-009759 → TD-TC-009759.json<br>TC-009760 → TD-TC-009760.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The Pump/Lane Number quotation is on the neighbouring page)<br>`Q-02`

</td>
<td align="left" valign="top">

**The Pump/Lane Number quotation is on the neighbouring page.**<br><br>**What the checker reports:** The test case quotes "Valid Codes/Values: 1-99" for p.401. Found on a neighbouring page, not the cited one (p.402).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Correct the cited page from 401 to 402.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Data element defect 33](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md#p33>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009758** (BRDE_TS1_TC87)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Pump/Lane Number one below its documented range (1-99)"*<br>**Goal:** Pump/Lane Number one below its documented range (1-99)<br>**File:** `TD-TC-009758.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `085`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5167327294248013`**<br>• **Card Discretionary Block Data** = **`291120103556303`**<br>• **Pump/Lane Number** = **`00`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **POS Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **Terminal Capability**: Length = **`002`**, Data = **`12`**<br>• Table `030` **Terminal Information**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "Valid Codes/Values: 1-99" for p.401. Found on a neighbouring page, not the cited one (p.402). ⚠️<br>• **Actual** = `spec_basis[0]` = `p.401: "Valid Codes/Values: 1-99"` ⚠️<br>• **Expected** = Cite p.402 instead of p.401.<br><br>**Corrected version.** Correct the cited page from 401 to 402.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 26](<../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L26>)) → `spec_basis[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

45

</td>
<td align="left" valign="top">

**22 TCs** (Terminal / host)<br>TC-010723 → TD-TC-010723.json<br>TC-010724 → TD-TC-010724.json<br>TC-010726 → TD-TC-010726.step1.totals.json, TD-TC-010726.step2.totals.json<br>TC-010727 → TD-TC-010727.json<br>TC-010729 → TD-TC-010729.json<br>TC-010730 → TD-TC-010730.json<br>TC-010731 → TD-TC-010731.json<br>TC-010732 → TD-TC-010732.json<br>TC-010737 → TD-TC-010737.json<br>TC-010738 → TD-TC-010738.json<br>TC-010739 → TD-TC-010739.json<br>TC-010740 → TD-TC-010740.json<br>TC-010741 → TD-TC-010741.json<br>TC-010747 → TD-TC-010747.json<br>TC-010749 → TD-TC-010749.json<br>TC-010752 → TD-TC-010752.json<br>TC-010753 → TD-TC-010753.json<br>TC-010754 → TD-TC-010754.json<br>TC-010755 → TD-TC-010755.json<br>TC-010756 → TD-TC-010756.json<br>TC-010757 → TD-TC-010757.json<br>TC-010758 → TD-TC-010758.step1.purchase.json, TD-TC-010758.step2.table-load.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The older-date Totals test has no single expected response code)<br>`C-04`

</td>
<td align="left" valign="top">

**The older-date Totals test has no single expected response code.**<br><br>**What the checker reports:** The test case accepts any of 7 = see Element 83; C = see Element 83; E = see Element 83; M = see Element 83; V = see Element 83 for the totals step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Agree the host/date precondition and the operation-specific Totals response; do not invent one.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Terminal / host defect 1](<../mc2711_review2/Terminal_Host_Operations/Terminal_Host_Operations_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010723** (BROP_TS2_TC8)<br>**Name:** *"BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Totals Request: Totals for a date before the third most recent date with activity → declined"*<br>**Goal:** Totals for a date before the third most recent date with activity → declined<br>**File:** `TD-TC-010723.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 105 (Totals), Length `084`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br><br>**The question.** The test case accepts any of 7 = see Element 83; C = see Element 83; E = see Element 83; M = see Element 83; V = see Element 83 for the totals step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 1)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** Agree the host/date precondition and the operation-specific Totals response; do not invent one.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 178](<../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L178>)) → `expected_response.response_code (step 1)`

</td>
</tr>
<tr>
<td align="left" valign="top">

46

</td>
<td align="left" valign="top">

**11 TC** (Terminal / host)<br>TC-010557 → no delivered TD file (TC record only)<br>TC-010567 → no delivered TD file (TC record only)<br>TC-010588 → no delivered TD file (TC record only)<br>TC-010594 → no delivered TD file (TC record only)<br>TC-010613 → no delivered TD file (TC record only)<br>TC-010615 → no delivered TD file (TC record only)<br>TC-010625 → no delivered TD file (TC record only)<br>TC-010638 → no delivered TD file (TC record only)<br>TC-010671 → no delivered TD file (TC record only)<br>TC-010707 → no delivered TD file (TC record only)<br>TC-010710 → no delivered TD file (TC record only)

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The Pause Indicator quotation includes extracted table headings)<br>`Q-03`

</td>
<td align="left" valign="top">

**The Pause Indicator quotation includes extracted table headings.**<br><br>**What the checker reports:** The test case quotes "Host 5 66 Pause 1 C Indicates that the device should pause Indicator approximately one second before proceeding." for p.330. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the Pause Indicator sentence without mixing in extracted column headings.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Terminal / host defect 2](<../mc2711_review2/Terminal_Host_Operations/Terminal_Host_Operations_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010557** (BROP_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Soft constraint: Device behaviour - Pause Indicator - ATL105"*<br>**Goal:** Soft constraint: Device behaviour - Pause Indicator - ATL105<br>**File:** no request test-data file; status `requires_review`<br><br>**Step 1: What the TC carries.** A device/terminal procedure and specification basis, not a request payload. ⚠️<br><br>**The question.** The test case quotes "Host 5 66 Pause 1 C Indicates that the device should pause Indicator approximately one second before proceeding." for p.330. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[0]` = p.330: "Host 5 66 Pause 1 C Indicates that the device should pause Indicator approximately one second before proceeding." ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the Pause Indicator sentence without mixing in extracted column headings.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 12](<../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L12>)) → `spec_basis[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

47

</td>
<td align="left" valign="top">

**6 TCs** (Terminal / host)<br>TC-010546 → no delivered TD file (TC record only)<br>TC-010547 → no delivered TD file (TC record only)<br>TC-010548 → no delivered TD file (TC record only)<br>TC-010550 → no delivered TD file (TC record only)<br>TC-010560 → no delivered TD file (TC record only)<br>TC-010561 → no delivered TD file (TC record only)

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The supported-card quotation is on the neighbouring specification page)<br>`Q-02`

</td>
<td align="left" valign="top">

**The supported-card quotation is on the neighbouring specification page.**<br><br>**What the checker reports:** The test case quotes "The following credit cards are supported for EMV processing: ... MasterCard" for p.161. Found on a neighbouring page, not the cited one (p.160).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Correct the cited page from 161 to 160.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Terminal / host defect 3](<../mc2711_review2/Terminal_Host_Operations/Terminal_Host_Operations_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010546** (BROP_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Store and Forward blocking window → no off-line approval inside the window"*<br>**Goal:** Store and Forward blocking window (card type 173) → no off-line approval inside the window<br>**File:** no request test-data file; status `requires_review`<br><br>**Step 1: What the TC carries.** A device/terminal procedure and specification basis, not a request payload. ⚠️<br><br>**The question.** The test case quotes "The following credit cards are supported for EMV processing: ... MasterCard" for p.161. Found on a neighbouring page, not the cited one (p.160). ⚠️<br>• **Actual** = `spec_basis[5]` = p.161: "The following credit cards are supported for EMV processing: ... MasterCard" ⚠️<br>• **Expected** = Cite p.160 instead of p.161.<br><br>**Corrected version.** Correct the cited page from 161 to 160.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 1](<../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L1>)) → `spec_basis[5]`

</td>
</tr>
<tr>
<td align="left" valign="top">

48

</td>
<td align="left" valign="top">

Data element

</td>
<td align="left" valign="top">

**Coverage limitation**<br>(field-level checks not available)

</td>
<td align="left" valign="top">

**Some request layouts have not been checked field by field.**<br><br>445 of the 805 test cases of this part send request types the validator has no trained ATL105 rules for: Totals with Proprietary Data Load Request (110), Proprietary Data Load Request (76), Electronic Mail Request (67), CA Public Key File Load Request (53), TransArmor Key Load Request (45), Moneris Key Load Request (27), Software Load Request (25), Table Load Request (25), Date and Time Load Request (8), Phone Load Request (8), Communications Test Request (1). For these only the test case level was checked (status, expected response, citations, identical requests); their test data must be reviewed against their Chapter 11 / 12 layouts by hand.<br><br>**Action:** manually review those request layouts or add trained validation rules. This is a validator coverage limitation, not proof that the test scenarios are missing.

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** field-level validation coverage<br><br>**Step 1: Is field-level validation available?** The technical report lists the request types and counts. ⚠️<br><br>**Step 2: What was checked.** Test-case-level checks only for these request types.<br><br>**Step 3: What is missing.** Validate their actual request fields against the Chapter 11 / 12 message layouts.<br><br>**Step 4: Action.** [Read the recorded validation scope](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#not-checked-field-by-field>)

</td>
</tr>
<tr>
<td align="left" valign="top">

49

</td>
<td align="left" valign="top">

Terminal / host

</td>
<td align="left" valign="top">

**Coverage limitation**<br>(field-level checks not available)

</td>
<td align="left" valign="top">

**Some request layouts have not been checked field by field.**<br><br>32 of the 213 test cases of this part send request types the validator has no trained ATL105 rules for: Proprietary Data Load Request (10), Electronic Mail Request (8), Table Load Request (3), Totals with Proprietary Data Load Request (2), TransArmor Key Load Request (2), CA Public Key File Load Request (2), Communications Test Request (1), Phone Load Request (1), Date and Time Load Request (1), Software Load Request (1), Moneris Key Load Request (1). For these only the test case level was checked (status, expected response, citations, identical requests); their test data must be reviewed against their Chapter 11 / 12 layouts by hand.<br><br>**Action:** manually review those request layouts or add trained validation rules. This is a validator coverage limitation, not proof that the test scenarios are missing.

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** field-level validation coverage<br><br>**Step 1: Is field-level validation available?** The technical report lists the request types and counts. ⚠️<br><br>**Step 2: What was checked.** Test-case-level checks only for these request types.<br><br>**Step 3: What is missing.** Validate their actual request fields against the Chapter 11 / 12 message layouts.<br><br>**Step 4: Action.** [Read the recorded validation scope](<../mc2711_review2/Terminal_Host_Operations/Terminal_Host_Operations_Defect_Sheet.md#not-checked-field-by-field>)

</td>
</tr>
<tr>
<td align="left" valign="top">

50

</td>
<td align="left" valign="top">

**Main**<br>`TC-008873`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The transaction number is still a client/simulator value.**<br><br>The sidecar explicitly awaits a unique client/simulator transaction ID. A single original request and a provisional value cannot establish terminal-wide uniqueness or subsequent-series retention.<br><br>**Action:** Unique TTN per open original IA; retained across its series<br><br>**Recorded review:** `5b3e27c7`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../mc2711_review2/MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-008873** (BR1_TS1_TC24)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-008873.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 111 -> Table 082`<br><br>**Step 2: What the test data sends / setup.** `0318; awaiting_client_value` ⚠️<br><br>**Step 3: Conclusion.** The sidecar explicitly awaits a unique client/simulator transaction ID. A single original request and a provisional value cannot establish terminal-wide uniqueness or subsequent-series retention. ⚠️<br><br>**Step 4: Action.** Unique TTN per open original IA; retained across its series

</td>
</tr>
<tr>
<td align="left" valign="top">

51

</td>
<td align="left" valign="top">

**Main**<br>`TC-008893`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**No captured response is available to check returned Table 034.**<br><br>Opened TD-TC-008893.json and its sidecar. The request lacks this gate, but no actual Segment 112 response is supplied; response-table presence, value and length cannot be certified from a request.<br><br>**Action:** Check returned Table 034 against its request gate<br><br>**Recorded review:** `7a531f47`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../mc2711_review2/MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-008893** (BR1_TS1_TC44)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved"*<br>**Goal:** Response / oracle check: Purchase/Capture sending Merchant Supplementary Data → Merchant Advice Code returned<br>**File:** `TD-TC-008893.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Request I-049/18; response K-034`<br><br>**Step 2: What the test data sends / setup.** `I-049=071Y; required response-gating sub-table absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-008893.json and its sidecar. The request lacks this gate, but no actual Segment 112 response is supplied; response-table presence, value and length cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Check returned Table 034 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

52

</td>
<td align="left" valign="top">

**Main**<br>`TC-008893`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**No captured response is available to check returned Table 038.**<br><br>Opened TD-TC-008893.json and its sidecar. The request lacks this gate, but no actual Segment 112 response is supplied; response-table presence, value and length cannot be certified from a request.<br><br>**Action:** Check returned Table 038 against its request gate<br><br>**Recorded review:** `b29fbf81`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../mc2711_review2/MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-008893** (BR1_TS1_TC44)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved"*<br>**Goal:** Response / oracle check: Purchase/Capture sending Merchant Supplementary Data → Merchant Advice Code returned<br>**File:** `TD-TC-008893.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Request I-049/22; response K-038`<br><br>**Step 2: What the test data sends / setup.** `I-049=071Y; required response-gating sub-table absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-008893.json and its sidecar. The request lacks this gate, but no actual Segment 112 response is supplied; response-table presence, value and length cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Check returned Table 038 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

53

</td>
<td align="left" valign="top">

**Main**<br>`TC-008893`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**No captured response is available to check returned Table 039.**<br><br>Opened TD-TC-008893.json and its sidecar. The request lacks this gate, but no actual Segment 112 response is supplied; response-table presence, value and length cannot be certified from a request.<br><br>**Action:** Check returned Table 039 against its request gate<br><br>**Recorded review:** `627b3f48`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../mc2711_review2/MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-008893** (BR1_TS1_TC44)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved"*<br>**Goal:** Response / oracle check: Purchase/Capture sending Merchant Supplementary Data → Merchant Advice Code returned<br>**File:** `TD-TC-008893.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Request I-049/26; response K-039`<br><br>**Step 2: What the test data sends / setup.** `I-049=071Y; required response-gating sub-table absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-008893.json and its sidecar. The request lacks this gate, but no actual Segment 112 response is supplied; response-table presence, value and length cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Check returned Table 039 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

54

</td>
<td align="left" valign="top">

**Main**<br>`TC-008893`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**No captured response is available to check returned Table 045.**<br><br>Opened TD-TC-008893.json and its sidecar. The request lacks this gate, but no actual Segment 112 response is supplied; response-table presence, value and length cannot be certified from a request.<br><br>**Action:** Check returned Table 045 against its request gate<br><br>**Recorded review:** `3dd380e2`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../mc2711_review2/MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-008893** (BR1_TS1_TC44)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved"*<br>**Goal:** Response / oracle check: Purchase/Capture sending Merchant Supplementary Data → Merchant Advice Code returned<br>**File:** `TD-TC-008893.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Request I-049/27; response K-045`<br><br>**Step 2: What the test data sends / setup.** `I-049=071Y; required response-gating sub-table absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-008893.json and its sidecar. The request lacks this gate, but no actual Segment 112 response is supplied; response-table presence, value and length cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Check returned Table 045 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

55

</td>
<td align="left" valign="top">

**Data element**<br>`TC-009968`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The request's deliberate Segment Type change is not a real response.**<br><br>Opened TD-TC-009968.json, its sidecar and the negative objective: change fixed Segment Type 111. The value 112 is an intended violation, not evidence of a valid response carrying this optional indicator; this rule cannot decide response conformance.<br><br>**Action:** Review this optional response content in an actual Additional Information response<br><br>**Recorded review:** `4e49ce5b`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009968** (BRDE_TS10_TC22)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment: Segment Type differs from its fixed value '111'"*<br>**Goal:** Segment Type differs from its fixed value '111'<br>**File:** `TD-TC-009968.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 112 -> Transaction Link Action Indicator`<br><br>**Step 2: What the test data sends / setup.** `Request's Variable Information segment deliberately has SegmentType=112` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-009968.json, its sidecar and the negative objective: change fixed Segment Type 111. The value 112 is an intended violation, not evidence of a valid response carrying this optional indicator; this rule cannot decide response conformance. ⚠️<br><br>**Step 4: Action.** Review this optional response content in an actual Additional Information response

</td>
</tr>
<tr>
<td align="left" valign="top">

56

</td>
<td align="left" valign="top">

**Data element**<br>`TC-009968`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The request's deliberate Segment Type change is not a real response.**<br><br>Opened TD-TC-009968.json, its sidecar and the negative objective: change fixed Segment Type 111. The value 112 is an intended violation, not evidence of a valid response carrying this optional indicator; this rule cannot decide response conformance.<br><br>**Action:** Review this optional response content in an actual Additional Information response<br><br>**Recorded review:** `79bdedff`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009968** (BRDE_TS10_TC22)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment: Segment Type differs from its fixed value '111'"*<br>**Goal:** Segment Type differs from its fixed value '111'<br>**File:** `TD-TC-009968.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 112 -> Applied Special Service Indicator`<br><br>**Step 2: What the test data sends / setup.** `Request's Variable Information segment deliberately has SegmentType=112` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-009968.json, its sidecar and the negative objective: change fixed Segment Type 111. The value 112 is an intended violation, not evidence of a valid response carrying this optional indicator; this rule cannot decide response conformance. ⚠️<br><br>**Step 4: Action.** Review this optional response content in an actual Additional Information response

</td>
</tr>
<tr>
<td align="left" valign="top">

57

</td>
<td align="left" valign="top">

**Data element**<br>`TC-009968`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The request's deliberate Segment Type change is not a real response.**<br><br>Opened TD-TC-009968.json, its sidecar and the negative objective: change fixed Segment Type 111. The value 112 is an intended violation, not evidence of a valid response carrying this optional indicator; this rule cannot decide response conformance.<br><br>**Action:** Review this optional response content in an actual Additional Information response<br><br>**Recorded review:** `aeed9236`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009968** (BRDE_TS10_TC22)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment: Segment Type differs from its fixed value '111'"*<br>**Goal:** Segment Type differs from its fixed value '111'<br>**File:** `TD-TC-009968.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 112 -> Merchant Tran ID Indicator`<br><br>**Step 2: What the test data sends / setup.** `Request's Variable Information segment deliberately has SegmentType=112` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-009968.json, its sidecar and the negative objective: change fixed Segment Type 111. The value 112 is an intended violation, not evidence of a valid response carrying this optional indicator; this rule cannot decide response conformance. ⚠️<br><br>**Step 4: Action.** Review this optional response content in an actual Additional Information response

</td>
</tr>
<tr>
<td align="left" valign="top">

58

</td>
<td align="left" valign="top">

**Data element**<br>`TC-009968`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The request's deliberate Segment Type change is not a real response.**<br><br>Opened TD-TC-009968.json, its sidecar and the negative objective: change fixed Segment Type 111. The value 112 is an intended violation, not evidence of a valid response carrying this optional indicator; this rule cannot decide response conformance.<br><br>**Action:** Review this optional response content in an actual Additional Information response<br><br>**Recorded review:** `7a9e0f0e`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009968** (BRDE_TS10_TC22)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment: Segment Type differs from its fixed value '111'"*<br>**Goal:** Segment Type differs from its fixed value '111'<br>**File:** `TD-TC-009968.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 112 -> Voyager Restriction Code Indicator`<br><br>**Step 2: What the test data sends / setup.** `Request's Variable Information segment deliberately has SegmentType=112` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-009968.json, its sidecar and the negative objective: change fixed Segment Type 111. The value 112 is an intended violation, not evidence of a valid response carrying this optional indicator; this rule cannot decide response conformance. ⚠️<br><br>**Step 4: Action.** Review this optional response content in an actual Additional Information response

</td>
</tr>
<tr>
<td align="left" valign="top">

59

</td>
<td align="left" valign="top">

**Data element**<br>`TC-009988`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The returned table must be checked with its brand and request conditions.**<br><br>Opened TD-TC-009988.json and its sidecar. Its intended negative is I-049/02=X, not this gate. No actual response exists to check conditional returned data; no Voyager or Visa requirement is inferred for MasterCard.<br><br>**Action:** Apply Table 044's stated brand and request-gating conditions<br><br>**Recorded review:** `1209e469`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009988** (BRDE_TS10_TC20)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment: Merchant Supplementary Data - Transaction Initiation Indicator (Sub Table 02): code 'X' outside its documented valid codes M/C"*<br>**Goal:** Table 049 Merchant Supplementary Data - Transaction Initiation Indicator (Sub Table 02): code 'X' outside its documented valid codes M/C<br>**File:** `TD-TC-009988.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Request I-049/25; response K-044`<br><br>**Step 2: What the test data sends / setup.** `MasterCard request; I-049=021X; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-009988.json and its sidecar. Its intended negative is I-049/02=X, not this gate. No actual response exists to check conditional returned data; no Voyager or Visa requirement is inferred for MasterCard. ⚠️<br><br>**Step 4: Action.** Apply Table 044's stated brand and request-gating conditions

</td>
</tr>
<tr>
<td align="left" valign="top">

60

</td>
<td align="left" valign="top">

**Data element**<br>`TC-009968`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The request's deliberate Segment Type change is not a real response.**<br><br>Opened TD-TC-009968.json, its sidecar and the negative objective: change fixed Segment Type 111. The value 112 is an intended violation, not evidence of a valid response carrying this optional indicator; this rule cannot decide response conformance.<br><br>**Action:** Review this optional response content in an actual Additional Information response<br><br>**Recorded review:** `a19ee3f2`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009968** (BRDE_TS10_TC22)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment: Segment Type differs from its fixed value '111'"*<br>**Goal:** Segment Type differs from its fixed value '111'<br>**File:** `TD-TC-009968.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 112 -> Visa Category Code`<br><br>**Step 2: What the test data sends / setup.** `Request's Variable Information segment deliberately has SegmentType=112` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-009968.json, its sidecar and the negative objective: change fixed Segment Type 111. The value 112 is an intended violation, not evidence of a valid response carrying this optional indicator; this rule cannot decide response conformance. ⚠️<br><br>**Step 4: Action.** Review this optional response content in an actual Additional Information response

</td>
</tr>
<tr>
<td align="left" valign="top">

61

</td>
<td align="left" valign="top">

**Data element**<br>`TC-009988`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The returned table must be checked with its brand and request conditions.**<br><br>Opened TD-TC-009988.json and its sidecar. Its intended negative is I-049/02=X, not this gate. No actual response exists to check conditional returned data; no Voyager or Visa requirement is inferred for MasterCard.<br><br>**Action:** Apply Table 046's stated brand and request-gating conditions<br><br>**Recorded review:** `e208f4dc`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009988** (BRDE_TS10_TC20)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment: Merchant Supplementary Data - Transaction Initiation Indicator (Sub Table 02): code 'X' outside its documented valid codes M/C"*<br>**Goal:** Table 049 Merchant Supplementary Data - Transaction Initiation Indicator (Sub Table 02): code 'X' outside its documented valid codes M/C<br>**File:** `TD-TC-009988.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Request I-049/28; response K-046`<br><br>**Step 2: What the test data sends / setup.** `MasterCard request; I-049=021X; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-009988.json and its sidecar. Its intended negative is I-049/02=X, not this gate. No actual response exists to check conditional returned data; no Voyager or Visa requirement is inferred for MasterCard. ⚠️<br><br>**Step 4: Action.** Apply Table 046's stated brand and request-gating conditions

</td>
</tr>
<tr>
<td align="left" valign="top">

62

</td>
<td align="left" valign="top">

**Data element**<br>`TC-009988`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The returned table must be checked with its brand and request conditions.**<br><br>Opened TD-TC-009988.json and its sidecar. Its intended negative is I-049/02=X, not this gate. No actual response exists to check conditional returned data; no Voyager or Visa requirement is inferred for MasterCard.<br><br>**Action:** Apply Table 047's stated brand and request-gating conditions<br><br>**Recorded review:** `fc32b5f2`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009988** (BRDE_TS10_TC20)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment: Merchant Supplementary Data - Transaction Initiation Indicator (Sub Table 02): code 'X' outside its documented valid codes M/C"*<br>**Goal:** Table 049 Merchant Supplementary Data - Transaction Initiation Indicator (Sub Table 02): code 'X' outside its documented valid codes M/C<br>**File:** `TD-TC-009988.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Request I-049/30; response K-047`<br><br>**Step 2: What the test data sends / setup.** `MasterCard request; I-049=021X; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-009988.json and its sidecar. Its intended negative is I-049/02=X, not this gate. No actual response exists to check conditional returned data; no Voyager or Visa requirement is inferred for MasterCard. ⚠️<br><br>**Step 4: Action.** Apply Table 047's stated brand and request-gating conditions

</td>
</tr>
<tr>
<td align="left" valign="top">

63

</td>
<td align="left" valign="top">

**Main**<br>`TC-009723`<br>Step `1`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Partial-track entry mode 02 is valid; this scenario's track requirement is unresolved.**<br><br>The negative objective is omitted Prompt Code. Appendix J explicitly lists 02 as magnetic stripe with partial track data and 90 as full track; the sheet assumes MAGSTRIPE always means 90. The evidence does not establish that assumption, so this is not confidently an extra violation.<br><br>**Action:** Resolve whether this scenario requires full rather than partial track data<br><br>**Recorded review:** `c92d6b37`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../mc2711_review2/MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009723** (BR1_TS175_TC1)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only Required field Prompt Code omitted → declined"*<br>**Goal:** Required field Prompt Code omitted<br>**File:** `TD-TC-009723.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 111 -> Table 005`<br><br>**Step 2: What the test data sends / setup.** `021` ⚠️<br><br>**Step 3: Conclusion.** The negative objective is omitted Prompt Code. Appendix J explicitly lists 02 as magnetic stripe with partial track data and 90 as full track; the sheet assumes MAGSTRIPE always means 90. The evidence does not establish that assumption, so this is not confidently an extra violation. ⚠️<br><br>**Step 4: Action.** Resolve whether this scenario requires full rather than partial track data

</td>
</tr>
<tr>
<td align="left" valign="top">

64

</td>
<td align="left" valign="top">

**Main**<br>`TC-009723`<br>Step `1`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The partial-track card-data layout needs source-card confirmation.**<br><br>Opened the request and sidecar. It uses partial magnetic-stripe entry mode 02, while the supplied basis describes track parsing and keyed expiry. Without original track data, these rules do not directly establish the partial-track content; request SME confirmation rather than invent a layout.<br><br>**Action:** Resolve partial-track layout against the actual source card data<br><br>**Recorded review:** `f775460e`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../mc2711_review2/MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009723** (BR1_TS175_TC1)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only Required field Prompt Code omitted → declined"*<br>**Goal:** Required field Prompt Code omitted<br>**File:** `TD-TC-009723.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 100 -> CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `1030; Table 005=021` ⚠️<br><br>**Step 3: Conclusion.** Opened the request and sidecar. It uses partial magnetic-stripe entry mode 02, while the supplied basis describes track parsing and keyed expiry. Without original track data, these rules do not directly establish the partial-track content; request SME confirmation rather than invent a layout. ⚠️<br><br>**Step 4: Action.** Resolve partial-track layout against the actual source card data

</td>
</tr>
<tr>
<td align="left" valign="top">

65

</td>
<td align="left" valign="top">

**Main**<br>`TC-008874`<br>Step `2`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The reversal response code needs an agreed operation-specific expectation.**<br><br>Opened both flow legs and sidecars; the definition explicitly flags the missing single-code mapping. Keep the unresolved oracle for SME rather than assert a code not supplied by verified evidence.<br><br>**Action:** Resolve an operation-specific reversal response oracle<br><br>**Recorded review:** `28977862`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../mc2711_review2/MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-008874** (BR1_TS1_TC25)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-008874.step1.purchase.json`, `TD-TC-008874.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Step 2 expected Response Code`<br><br>**Step 2: What the test data sends / setup.** `acceptable_codes=[0,2], tier FLAG` ⚠️<br><br>**Step 3: Conclusion.** Opened both flow legs and sidecars; the definition explicitly flags the missing single-code mapping. Keep the unresolved oracle for SME rather than assert a code not supplied by verified evidence. ⚠️<br><br>**Step 4: Action.** Resolve an operation-specific reversal response oracle

</td>
</tr>
<tr>
<td align="left" valign="top">

66

</td>
<td align="left" valign="top">

**Main**<br>`TC-009226`<br>Step `2`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The chip-data requirement for the completion leg needs confirmation.**<br><br>Opened the original EMV authorization, completion and sidecars. The completion carries the original Approval Number and no chip-data segment; the worklist supplies no direct compendium basis deciding this completion-specific requirement.<br><br>**Action:** BUYPASS-confirmed chip-data requirements for this EMV completion<br><br>**Recorded review:** `90b5ffad`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../mc2711_review2/MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009226** (BR1_TS11_TC23)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-009226.step1.auth-only.json`, `TD-TC-009226.step2.completion.json`, `TD-TC-009226.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Step 2 -> Segment 130`<br><br>**Step 2: What the test data sends / setup.** `(absent)` ⚠️<br><br>**Step 3: Conclusion.** Opened the original EMV authorization, completion and sidecars. The completion carries the original Approval Number and no chip-data segment; the worklist supplies no direct compendium basis deciding this completion-specific requirement. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed chip-data requirements for this EMV completion

</td>
</tr>
<tr>
<td align="left" valign="top">

67

</td>
<td align="left" valign="top">

**Main**<br>`TC-009388`<br>Step `2`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The Mail/Phone completion transaction type needs confirmation.**<br><br>Opened both Mail/Phone requests and sidecars. The test deliberately changes the Sequence Number and sends completion code 6; the worklist names the completion-code choice as unresolved. No unsupported completion code is substituted.<br><br>**Action:** BUYPASS-confirmed Mail/Phone completion Transaction Type<br><br>**Recorded review:** `f9a30ac0`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../mc2711_review2/MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009388** (BR1_TS19_TC4)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Authorization Only → Mail/Phone Purchase with Sequence Number not matching the original → declined<br>**File:** `TD-TC-009388.step1.moto-auth-only.json`, `TD-TC-009388.step2.completion.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 -> PromptCode`<br><br>**Step 2: What the test data sends / setup.** `6020` ⚠️<br><br>**Step 3: Conclusion.** Opened both Mail/Phone requests and sidecars. The test deliberately changes the Sequence Number and sends completion code 6; the worklist names the completion-code choice as unresolved. No unsupported completion code is substituted. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed Mail/Phone completion Transaction Type

</td>
</tr>
<tr>
<td align="left" valign="top">

68

</td>
<td align="left" valign="top">

**Main**<br>`TC-009226`<br>Step `3`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The AO bucket after a completed authorization needs confirmation.**<br><br>Opened the authorization/completion/totals flow and sidecars. Grand-total exclusion for AO is stated, but the read rules do not settle its separate bucket after a completed authorization; do not extend the confirmed CC arithmetic finding to this unresolved point.<br><br>**Action:** Clarify AO bucket treatment after completion<br><br>**Recorded review:** `632090ba`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../mc2711_review2/MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009226** (BR1_TS11_TC23)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-009226.step1.auth-only.json`, `TD-TC-009226.step2.completion.json`, `TD-TC-009226.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Step 3 Segment 105 -> AO bucket`<br><br>**Step 2: What the test data sends / setup.** `Only CC bucket` ⚠️<br><br>**Step 3: Conclusion.** Opened the authorization/completion/totals flow and sidecars. Grand-total exclusion for AO is stated, but the read rules do not settle its separate bucket after a completed authorization; do not extend the confirmed CC arithmetic finding to this unresolved point. ⚠️<br><br>**Step 4: Action.** Clarify AO bucket treatment after completion

</td>
</tr>
<tr>
<td align="left" valign="top">

69

</td>
<td align="left" valign="top">

**Main**<br>`TC-009135`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The stored-card expiry layout cannot be decided by a manually keyed-card rule.**<br><br>The opened request uses stored-credential entry mode 10, not manual entry. The cited MMYY rule is explicitly conditional on manually keyed cards and cannot decide the COF layout.<br><br>**Action:** Clarify expiry format for MasterCard stored credentials<br><br>**Recorded review:** `a60bd297`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../mc2711_review2/MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009135** (BR1_TS7_TC32)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved"*<br>**Goal:** Response / oracle check: Purchase/Capture sending Merchant Supplementary Data → Merchant Advice Code returned<br>**File:** `TD-TC-009135.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 100 -> CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0929; entry mode 10` ⚠️<br><br>**Step 3: Conclusion.** The opened request uses stored-credential entry mode 10, not manual entry. The cited MMYY rule is explicitly conditional on manually keyed cards and cannot decide the COF layout. ⚠️<br><br>**Step 4: Action.** Clarify expiry format for MasterCard stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

70

</td>
<td align="left" valign="top">

**Main**<br>`TC-009434`<br>Step `2`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The encoding of negative totals after a return needs confirmation.**<br><br>Opened both requests and sidecars. The return amount is 1500 and the rule reduces the dollar total, but no signed representation is established; the sidecar explicitly awaits that representation.<br><br>**Action:** BUYPASS-confirmed encoding of a negative amount after the return<br><br>**Recorded review:** `07f2e430`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../mc2711_review2/MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009434** (BR1_TS21_TC8)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-009434.step1.return.json`, `TD-TC-009434.step2.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 105 -> totals`<br><br>**Step 2: What the test data sends / setup.** `Count 00001; amount/grand total 00000000; awaited negative-net representation` ⚠️<br><br>**Step 3: Conclusion.** Opened both requests and sidecars. The return amount is 1500 and the rule reduces the dollar total, but no signed representation is established; the sidecar explicitly awaits that representation. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed encoding of a negative amount after the return

</td>
</tr>
<tr>
<td align="left" valign="top">

71

</td>
<td align="left" valign="top">

**Data element**<br>`TC-009743`<br>Step `1`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The EMV card-data content needs a direct rule or source-card evidence.**<br><br>Opened the request, sidecar and Prompt Code overlength objective. The cited basis is for swiped track parsing and manually keyed expiry, not a direct EMV content rule; do not infer a mandatory EMV layout from those conditional rules.<br><br>**Action:** Verify EMV card-data content using a direct EMV rule/source card<br><br>**Recorded review:** `5911b07f`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009743** (BRDE_TS1_TC25)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Prompt Code one byte over its documented maximum length (4)"*<br>**Goal:** Prompt Code one byte over its documented maximum length (4)<br>**File:** `TD-TC-009743.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 100 -> CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `1029; Table 005=051` ⚠️<br><br>**Step 3: Conclusion.** Opened the request, sidecar and Prompt Code overlength objective. The cited basis is for swiped track parsing and manually keyed expiry, not a direct EMV content rule; do not infer a mandatory EMV layout from those conditional rules. ⚠️<br><br>**Step 4: Action.** Verify EMV card-data content using a direct EMV rule/source card

</td>
</tr>
<tr>
<td align="left" valign="top">

72

</td>
<td align="left" valign="top">

**Data element**<br>`TC-009765`<br>Step `1`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The claimed fuel-field prohibition needs a direct merchant-specific basis.**<br><br>Opened the request and its sidecar. The worklist's basis rules address approval, date/time and PIN data, not prohibition of fuel data for this merchant; Element 41 describes fuel sales without establishing M01's merchant eligibility. Its independent overlength D-15 finding remains unchanged.<br><br>**Action:** Direct basis for the claimed non-petroleum prohibition<br><br>**Recorded review:** `6d1f8d2a`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009765** (BRDE_TS1_TC74)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Fuel Purchase Amount exactly at its documented range minimum (1-99999999) is accepted"*<br>**Goal:** Fuel Purchase Amount exactly at its documented range minimum (1-99999999) is accepted<br>**File:** `TD-TC-009765.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 100 -> FuelPurchaseAmount`<br><br>**Step 2: What the test data sends / setup.** `00000001 at M01` ⚠️<br><br>**Step 3: Conclusion.** Opened the request and its sidecar. The worklist's basis rules address approval, date/time and PIN data, not prohibition of fuel data for this merchant; Element 41 describes fuel sales without establishing M01's merchant eligibility. Its independent overlength D-15 finding remains unchanged. ⚠️<br><br>**Step 4: Action.** Direct basis for the claimed non-petroleum prohibition

</td>
</tr>
<tr>
<td align="left" valign="top">

73

</td>
<td align="left" valign="top">

**Data element**<br>`TC-009828`<br>Step `1`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The Totals response depends on the host's pending-data state.**<br><br>Opened the test definition, request and sidecar. The oracle explicitly records host-state dependence; several codes alone do not establish an incorrect oracle without its host precondition. Keep this as an unresolved execution setup point.<br><br>**Action:** Define host pending-data state before selecting a single totals response code<br><br>**Recorded review:** `83bead20`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009828** (BRDE_TS6_TC9)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Information Byte exactly at its documented maximum length (1 bytes) is accepted"*<br>**Goal:** Information Byte exactly at its documented maximum length (1 bytes) is accepted<br>**File:** `TD-TC-009828.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Expected Response Code`<br><br>**Step 2: What the test data sends / setup.** `acceptable_values=[5,6,B,D,N,W]; HOST_STATE_DEPENDENT` ⚠️<br><br>**Step 3: Conclusion.** Opened the test definition, request and sidecar. The oracle explicitly records host-state dependence; several codes alone do not establish an incorrect oracle without its host precondition. Keep this as an unresolved execution setup point. ⚠️<br><br>**Step 4: Action.** Define host pending-data state before selecting a single totals response code

</td>
</tr>
<tr>
<td align="left" valign="top">

74

</td>
<td align="left" valign="top">

**Terminal / host**<br>`TC-010726`<br>Step `2`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals retrieval cannot be judged without the opening device balance.**<br><br>Opened both Totals Request legs and sidecars. Neither leg creates a financial transaction; totals are awaited for a settlement date and no starting balance is stated. Assuming an empty CC bucket from no financial legs is not justified, so the extra-violation label needs SME.<br><br>**Action:** Use the known device/settlement opening balance to judge totals<br><br>**Recorded review:** `9ca3033d`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../mc2711_review2/Terminal_Host_Operations/Terminal_Host_Operations_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010726** (BROP_TS2_TC11)<br>**Name:** *"BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Totals Request: Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response declined"*<br>**Goal:** Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response declined<br>**File:** `TD-TC-010726.step1.totals.json`, `TD-TC-010726.step2.totals.json`, status `blocked_verification`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 105 -> totals`<br><br>**Step 2: What the test data sends / setup.** `CC count 00001; amount/grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Opened both Totals Request legs and sidecars. Neither leg creates a financial transaction; totals are awaited for a settlement date and no starting balance is stated. Assuming an empty CC bucket from no financial legs is not justified, so the extra-violation label needs SME. ⚠️<br><br>**Step 4: Action.** Use the known device/settlement opening balance to judge totals

</td>
</tr>
<tr>
<td align="left" valign="top">

75

</td>
<td align="left" valign="top">

**Data element**<br>`TC-009987`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The stored-card expiry representation needs confirmation.**<br><br>Opened the negative Table 032/08=X test, request and sidecar. The keyed-card MMYY rule does not specify expiry formatting for entry mode 10; the intended indicator violation does not resolve that question.<br><br>**Action:** Clarify stored-credential expiry representation<br><br>**Recorded review:** `ac6ca1e0`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009987** (BRDE_TS10_TC19)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment: POS Additional Information Indicator - Initial/Credential on File Indicator (Sub Table 08): code 'X' outside its documented valid codes I/C"*<br>**Goal:** Table 032 POS Additional Information Indicator - Initial/Credential on File Indicator (Sub Table 08): code 'X' outside its documented valid codes I/C<br>**File:** `TD-TC-009987.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Segment 100 -> CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `1229; Table 005=101` ⚠️<br><br>**Step 3: Conclusion.** Opened the negative Table 032/08=X test, request and sidecar. The keyed-card MMYY rule does not specify expiry formatting for entry mode 10; the intended indicator violation does not resolve that question. ⚠️<br><br>**Step 4: Action.** Clarify stored-credential expiry representation

</td>
</tr>
<tr>
<td align="left" valign="top">

76

</td>
<td align="left" valign="top">

**Terminal / host**<br>`TC-010722`<br>Step `2`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals retrieval cannot be judged without the opening device balance.**<br><br>Opened both totals requests and sidecars. They retrieve totals rather than add purchases, and the sidecar awaits device totals; the evidence gives no opening balance. The rules do not establish the validator's assumed zero-count bucket.<br><br>**Action:** Judge against the device's known starting totals for the requested date<br><br>**Recorded review:** `8562859c`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../mc2711_review2/Terminal_Host_Operations/Terminal_Host_Operations_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010722** (BROP_TS2_TC7)<br>**Name:** *"BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Totals Request: Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response"*<br>**Goal:** Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response<br>**File:** `TD-TC-010722.step1.totals.json`, `TD-TC-010722.step2.totals.json`, status `blocked_verification`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 105 -> totals`<br><br>**Step 2: What the test data sends / setup.** `CC count 00001; amount/grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Opened both totals requests and sidecars. They retrieve totals rather than add purchases, and the sidecar awaits device totals; the evidence gives no opening balance. The rules do not establish the validator's assumed zero-count bucket. ⚠️<br><br>**Step 4: Action.** Judge against the device's known starting totals for the requested date

</td>
</tr>
<tr>
<td align="left" valign="top">

77

</td>
<td align="left" valign="top">

**Terminal / host**<br>`TC-010722`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The Totals response needs the host-state precondition.**<br><br>Opened the definition, both requests and sidecars. The definition does include an outcome class and acceptable codes even though the finding prints ? (FLAG); without host state a single exact code is unresolved, not safely a confirmed missing-code defect.<br><br>**Action:** Specify host pending-data state to select a single response code<br><br>**Recorded review:** `d6ff500a`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../mc2711_review2/Terminal_Host_Operations/Terminal_Host_Operations_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010722** (BROP_TS2_TC7)<br>**Name:** *"BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Totals Request: Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response"*<br>**Goal:** Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response<br>**File:** `TD-TC-010722.step1.totals.json`, `TD-TC-010722.step2.totals.json`, status `blocked_verification`<br><br>**Step 1: What the TC carries.** `Expected Response Code`<br><br>**Step 2: What the test data sends / setup.** `Tier FLAG with explicit acceptable totals codes` ⚠️<br><br>**Step 3: Conclusion.** Opened the definition, both requests and sidecars. The definition does include an outcome class and acceptable codes even though the finding prints ? (FLAG); without host state a single exact code is unresolved, not safely a confirmed missing-code defect. ⚠️<br><br>**Step 4: Action.** Specify host pending-data state to select a single response code

</td>
</tr>
<tr>
<td align="left" valign="top">

78

</td>
<td align="left" valign="top">

**Main**<br>`TC-009719`<br>Step `1`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Omitting Segment 100 deliberately is not a different-terminal defect.**<br><br>The opened negative objective is omission of required Segment 100, not a different-terminal flow. The finding's None is caused by that intentional omission; the recorded C-07 environment-value filter also prohibits treating it as a test-data defect.<br><br>**Conclusion:** Do not infer a different generated terminal from an omitted segment<br><br>**Recorded review:** `3e2bf58c`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../mc2711_review2/MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009719** (BR1_TS29_TC1)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry required Standard Message Data Segment omitted → declined"*<br>**Goal:** required segment 100 Standard Message Data Segment omitted<br>**File:** `TD-TC-009719.json`, status `ready`<br><br>**Step 1: What the TC carries.** `Segment 100 -> TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `Segment 100 deliberately omitted; no TerminalIdentifier` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** The opened negative objective is omission of required Segment 100, not a different-terminal flow. The finding's None is caused by that intentional omission; the recorded C-07 environment-value filter also prohibits treating it as a test-data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Do not infer a different generated terminal from an omitted segment

</td>
</tr>
<tr>
<td align="left" valign="top">

79

</td>
<td align="left" valign="top">

**Data element**<br>`TC-009739`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A deliberately overlong Terminal Identifier is not an unregistered-terminal blocker.**<br><br>Opened the definition, request and sidecar: the target is Terminal Identifier one byte over 22. This is an intentional malformed value, not a generated valid terminal needing registration; the earlier C-03 filter also says not to raise placeholder-only readiness as a defect.<br><br>**Conclusion:** Preserve the deliberate overlength Terminal Identifier test<br><br>**Recorded review:** `323fef0b`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009739** (BRDE_TS1_TC29)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Terminal Identifier one byte over its documented maximum length (22)"*<br>**Goal:** Terminal Identifier one byte over its documented maximum length (22)<br>**File:** `TD-TC-009739.json`, status `ready`<br><br>**Step 1: What the TC carries.** `Test readiness / TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `ready; 23 A characters` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened the definition, request and sidecar: the target is Terminal Identifier one byte over 22. This is an intentional malformed value, not a generated valid terminal needing registration; the earlier C-03 filter also says not to raise placeholder-only readiness as a defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Preserve the deliberate overlength Terminal Identifier test

</td>
</tr>
<tr>
<td align="left" valign="top">

80

</td>
<td align="left" valign="top">

**Data element**<br>`TC-009739`<br>Step `1`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A deliberately overlong Terminal Identifier is not a random-terminal defect.**<br><br>Opened the negative objective, request and sidecar. This is a one-field length-negative, not a different-terminal follow-on; reporting its deliberately malformed identifier as an unregistered environment terminal misidentifies the target. Respect the earlier C-07 filter.<br><br>**Conclusion:** Keep the intentional 23-character length violation<br><br>**Recorded review:** `63804c93`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009739** (BRDE_TS1_TC29)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Terminal Identifier one byte over its documented maximum length (22)"*<br>**Goal:** Terminal Identifier one byte over its documented maximum length (22)<br>**File:** `TD-TC-009739.json`, status `ready`<br><br>**Step 1: What the TC carries.** `Segment 100 -> TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `AAAAAAAAAAAAAAAAAAAAAAA` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened the negative objective, request and sidecar. This is a one-field length-negative, not a different-terminal follow-on; reporting its deliberately malformed identifier as an unregistered environment terminal misidentifies the target. Respect the earlier C-07 filter.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Keep the intentional 23-character length violation

</td>
</tr>
<tr>
<td align="left" valign="top">

81

</td>
<td align="left" valign="top">

**Data element**<br>`TC-009895`<br>Step `1`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**The zero total count is the intended below-minimum violation.**<br><br>Opened the definition, request and sidecar. The objective is exactly one below documented range 00001-99999; zero is intentional, not a new SME defect. This rejection covers only the zero-count finding; other missing bucket fields remain unreviewed.<br><br>**Conclusion:** Preserve the deliberate below-minimum negative test<br><br>**Recorded review:** `13df4297`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../mc2711_review2/Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009895** (BRDE_TS6_TC77)<br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Card Type Total Count one below its documented range (00001-99999)"*<br>**Goal:** Card Type Total Count one below its documented range (00001-99999)<br>**File:** `TD-TC-009895.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 105 -> CardTypeTotalCount`<br><br>**Step 2: What the test data sends / setup.** `00000` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened the definition, request and sidecar. The objective is exactly one below documented range 00001-99999; zero is intentional, not a new SME defect. This rejection covers only the zero-count finding; other missing bucket fields remain unreviewed.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Preserve the deliberate below-minimum negative test

</td>
</tr>
<tr>
<td align="left" valign="top">

82

</td>
<td align="left" valign="top">

**Terminal / host**<br>`TC-010728`<br>Step `1`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Matching requests are valid when the negative test explicitly sets the host to decline.**<br><br>Opened both definitions, requests and sidecars. Although the requests match, TC-010728 explicitly declares the host/simulator decline setup while TC-010727 expects approval; the distinction is already documented on the execution side, so an identical request is not a defect to fix.<br><br>**Conclusion:** Keep the documented host setup distinguishing positive and negative operation tests<br><br>**Recorded review:** `e95365d0`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../mc2711_review2/Terminal_Host_Operations/Terminal_Host_Operations_Defect_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010728** (BROP_TS3_TC2)<br>**Name:** *"BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Totals with Proprietary Data Load Request: Totals with the device's card table version and host discount data declined"*<br>**Goal:** Totals with the device's card table version and host discount data (333333) declined<br>**File:** `TD-TC-010728.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Request identity versus TC-010727 and host execution precondition`<br><br>**Step 2: What the test data sends / setup.** `Identical request; TC-010728 explicitly sets host/simulator to decline` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened both definitions, requests and sidecars. Although the requests match, TC-010728 explicitly declares the host/simulator decline setup while TC-010727 expects approval; the distinction is already documented on the execution side, so an identical request is not a defect to fix.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Keep the documented host setup distinguishing positive and negative operation tests

</td>
</tr>
</tbody>
</table>
