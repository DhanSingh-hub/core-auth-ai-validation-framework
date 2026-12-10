# Run Set 30-11-2026: Defect Sheet (Maestro Direct Debit, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/maestro_direct_debit/test_cases/test_cases.jsonl>) (424 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/maestro_direct_debit/test_data>) (730 files)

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

**Main:** `atl105-full-generated-32bae153cf`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `maestro_direct_debit:main:20261130-222423-bec7f9` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** BLOCKED 397 · FAIL 26 · REVIEW 1

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [Maestro_Direct_Debit_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/maestro_direct_debit/Maestro_Direct_Debit_Defect_Demo_Sheet.md>) · easy-read: [Maestro_Direct_Debit_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/maestro_direct_debit/Maestro_Direct_Debit_Defect_Sheet_Easy_Read.md>)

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

1-4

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

5-7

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

8-20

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

21-22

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

§ Main: all 7 finalized easy-read defect cards

</td>
<td align="left" valign="top">

1-7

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

8-20

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (2 results)

</td>
<td align="left" valign="top">

21-22

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

7 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 5 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `maestro_direct_debit@20261130-222423-bec7f9`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**1 TC** (Main)<br>TC-029053 → TD-TC-029053.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Other negative tests that break a second rule besides the one under test)<br>`D-09`

</td>
<td align="left" valign="top">

**Other negative tests that break a second rule besides the one under test.**<br><br>This balance inquiry must carry the data read from the card (entry mode 07 = contactless chip read), but Card Discretionary Block Data is empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here.<br><br>**Review:** ❌ confirmed for this example (medium confidence).<br><br>**Fix:** card data read from the contactless chip (entry mode 07)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "If the Account Number is obtained from a Track 2 card reader, instead of being manually keyed, the Account Number and Card Discretionary Block Data should consist of all data read from the card between, but not including, the Start Sentinel and End Sentinel." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/maestro_direct_debit/Maestro_Direct_Debit_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029053** (BR40_TS20_TC1)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined"*<br>**Goal:** Account Number one byte over its documented maximum length (24)<br>**File:** `TD-TC-029053.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `109`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `E` + `011`<br>• **Account Number** = **`AAAAAAAAAAAAAAAAAAAAAAAAA`**<br>• **Encrypted PIN Block Data** = **`05C5E4F09FC9F33BDF8FBDCEB76B65C52BFA`**<br>• **Sequence Number** = **`290531`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** This balance inquiry must carry the data read from the card (entry mode 07 = contactless chip read), but Card Discretionary Block Data is empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here. ❌<br>• **Actual** = `(empty)` ❌<br>• **Expected** = Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's Maestro Direct Debit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Corrected version.** card data read from the contactless chip (entry mode 07)<br><br>**Check by hand:** step 1, [TD-TC-029053.json line 15](<../../../../30_11_11_full_run/maestro_direct_debit/test_data/TD-TC-029053.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**18 TCs** (Main)<br>TC-028724 → TD-TC-028724.step1.auth-only.json, TD-TC-028724.step2.completion.json, TD-TC-028724.step3.totals.json<br>TC-028725 → TD-TC-028725.step1.auth-only.json, TD-TC-028725.step2.totals.json<br>TC-028772 → TD-TC-028772.step1.auth-only.json, TD-TC-028772.step2.completion.json, TD-TC-028772.step3.totals.json<br>TC-028773 → TD-TC-028773.step1.auth-only.json, TD-TC-028773.step2.totals.json<br>TC-028810 → TD-TC-028810.step1.auth-only.json, TD-TC-028810.step2.completion.json, TD-TC-028810.step3.totals.json<br>TC-028811 → TD-TC-028811.step1.auth-only.json, TD-TC-028811.step2.totals.json<br>TC-028847 → TD-TC-028847.step1.auth-only.json, TD-TC-028847.step2.completion.json, TD-TC-028847.step3.totals.json<br>TC-028848 → TD-TC-028848.step1.auth-only.json, TD-TC-028848.step2.totals.json<br>TC-028884 → TD-TC-028884.step1.auth-only.json, TD-TC-028884.step2.completion.json, TD-TC-028884.step3.totals.json<br>TC-028885 → TD-TC-028885.step1.auth-only.json, TD-TC-028885.step2.totals.json<br>TC-028921 → TD-TC-028921.step1.auth-only.json, TD-TC-028921.step2.completion.json, TD-TC-028921.step3.totals.json<br>TC-028922 → TD-TC-028922.step1.auth-only.json, TD-TC-028922.step2.totals.json<br>TC-028936 → TD-TC-028936.step1.return.json, TD-TC-028936.step2.void-return.json, TD-TC-028936.step3.totals.json<br>TC-028945 → TD-TC-028945.step1.return.json, TD-TC-028945.step2.void-return.json, TD-TC-028945.step3.totals.json<br>TC-028954 → TD-TC-028954.step1.return.json, TD-TC-028954.step2.void-return.json, TD-TC-028954.step3.totals.json<br>TC-028962 → TD-TC-028962.step1.return.json, TD-TC-028962.step2.void-return.json, TD-TC-028962.step3.totals.json<br>TC-028970 → TD-TC-028970.step1.return.json, TD-TC-028970.step2.void-return.json, TD-TC-028970.step3.totals.json<br>TC-028978 → TD-TC-028978.step1.return.json, TD-TC-028978.step2.void-return.json, TD-TC-028978.step3.totals.json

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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/maestro_direct_debit/Maestro_Direct_Debit_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028724** (BR40_TS7_TC38)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-028724.step1.auth-only.json`, `TD-TC-028724.step2.completion.json`, `TD-TC-028724.step3.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-028724.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5562934568132814`**<br>• **Card Discretionary Block Data** = **`28072016997821428810`**<br>• **Encrypted PIN Block Data** = **`1A5A6EA38D195BBA2CD102E0703252CDE629`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`287241`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-028724.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5562934568132814`**<br>• **Card Discretionary Block Data** = **`2807`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`287241`**<br>• **Approval Number** = **`57GXJY`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-028724.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`8SB0KF0F`**<br>• **Software Version** = **`N1SWQMYX`**<br>• **Firmware Version** = **`4WLV7NHR`**<br>• **Sequence Number** = **`287242`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`DB  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-028724.step3.totals.json line 5](<../../../../30_11_11_full_run/maestro_direct_debit/test_data/TD-TC-028724.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**6 TCs** (Main)<br>TC-028717 → TD-TC-028717.step1.auth-only.json, TD-TC-028717.step2.completion.json, TD-TC-028717.step3.timeout-reversal.json<br>TC-028765 → TD-TC-028765.step1.auth-only.json, TD-TC-028765.step2.completion.json, TD-TC-028765.step3.timeout-reversal.json<br>TC-028805 → TD-TC-028805.step1.auth-only.json, TD-TC-028805.step2.completion.json, TD-TC-028805.step3.timeout-reversal.json<br>TC-028842 → TD-TC-028842.step1.auth-only.json, TD-TC-028842.step2.completion.json, TD-TC-028842.step3.timeout-reversal.json<br>TC-028879 → TD-TC-028879.step1.auth-only.json, TD-TC-028879.step2.completion.json, TD-TC-028879.step3.timeout-reversal.json<br>TC-028916 → TD-TC-028916.step1.auth-only.json, TD-TC-028916.step2.completion.json, TD-TC-028916.step3.timeout-reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(A Time-out Reversal is sent for a debit Completion (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**A Time-out Reversal is sent for a debit Completion (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>Step 3 reverses the debit Completion of step 2 with a Time-out Reversal, but ATL105 does not support a Time-out Reversal for a debit Completion transaction.<br><br>**Review:** ❌ confirmed for this example (high confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** no Time-out Reversal for a debit Completion<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.95** (printed 10-18), Section 10.2.2 Supported Transaction Types: "Note: Time-out Reversal for debit Completion transaction is not supported." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=95>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.95** [AI review]: "Time-out Reversal for debit Completion transaction is not supported." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=95>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/maestro_direct_debit/Maestro_Direct_Debit_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028717** (BR40_TS7_TC31)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved"*<br>**Goal:** Valid flow: Authorization Only → Purchase/Capture → Time-out Reversal<br>**File:** `TD-TC-028717.step1.auth-only.json`, `TD-TC-028717.step2.completion.json`, `TD-TC-028717.step3.timeout-reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-028717.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5568554796103330`**<br>• **Card Discretionary Block Data** = **`28082015831288633010`**<br>• **Encrypted PIN Block Data** = **`91DA1FB3793379E9512934D29753F64CAE7F`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`287171`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-028717.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5568554796103330`**<br>• **Card Discretionary Block Data** = **`2808`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`287171`**<br>• **Approval Number** = **`WL3Y5B`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-028717.step3.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `011` ❌<br>• **Account Number** = **`5568554796103330`**<br>• **Card Discretionary Block Data** = **`2808`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`287171`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 3 reverses the debit Completion of step 2 with a Time-out Reversal, but ATL105 does not support a Time-out Reversal for a debit Completion transaction. ❌<br>• **Actual** = `Z (Time-out Reversal)` ❌<br>• **Expected** = Remove the Time-out Reversal of the debit Completion (or replace the test case); ask BUYPASS how an unanswered debit Completion is to be handled.<br><br>**Corrected version.** no Time-out Reversal for a debit Completion<br><br>**Check by hand:** step 3, [TD-TC-028717.step3.timeout-reversal.json line 10](<../../../../30_11_11_full_run/maestro_direct_debit/test_data/TD-TC-028717.step3.timeout-reversal.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**6 TCs** (Main)<br>TC-028725 → TD-TC-028725.step1.auth-only.json, TD-TC-028725.step2.totals.json<br>TC-028773 → TD-TC-028773.step1.auth-only.json, TD-TC-028773.step2.totals.json<br>TC-028811 → TD-TC-028811.step1.auth-only.json, TD-TC-028811.step2.totals.json<br>TC-028848 → TD-TC-028848.step1.auth-only.json, TD-TC-028848.step2.totals.json<br>TC-028885 → TD-TC-028885.step1.auth-only.json, TD-TC-028885.step2.totals.json<br>TC-028922 → TD-TC-028922.step1.auth-only.json, TD-TC-028922.step2.totals.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** 'AO  ' is not the DB bucket of a Maestro Direct Debit card.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** A value that meets: Fixed 4 characters, left-aligned and space-filled; DB = Debit bucket.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.365** (printed 13-32), Element 13 Card Label (Chapter 13): "Fixed length of four alphanumeric characters; left-aligned and space-filled" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=60>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/maestro_direct_debit/Maestro_Direct_Debit_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028725** (BR40_TS7_TC39)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only approved → Totals Request<br>**File:** `TD-TC-028725.step1.auth-only.json`, `TD-TC-028725.step2.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-028725.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5567696175923209`**<br>• **Card Discretionary Block Data** = **`32062013298959390810`**<br>• **Encrypted PIN Block Data** = **`AA314396E71105E66AD6A9227906352A21B3`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`287251`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-028725.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`E7G9QF08`**<br>• **Software Version** = **`X9037H31`**<br>• **Firmware Version** = **`3EM0W0YB`**<br>• **Sequence Number** = **`287252`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`AO  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'AO  ' is not the DB bucket of a Maestro Direct Debit card. ⚠️<br>• **Actual** = `AO  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; DB = Debit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; DB = Debit bucket.<br><br>**Check by hand:** step 2, [TD-TC-028725.step2.totals.json line 20](<../../../../30_11_11_full_run/maestro_direct_debit/test_data/TD-TC-028725.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**148 TCs** (Main)<br>TC-028582 → TD-TC-028582.step1.purchase.json, TD-TC-028582.step2.reversal.json<br>TC-028583 → TD-TC-028583.step1.purchase.json, TD-TC-028583.step2.reversal.json<br>TC-028591 → TD-TC-028591.step1.purchase.json, TD-TC-028591.step2.reversal.json<br>TC-028592 → TD-TC-028592.step1.purchase.json, TD-TC-028592.step2.timeout-reversal.json<br>TC-028593 → TD-TC-028593.step1.purchase.json, TD-TC-028593.step2.timeout-reversal.json, TD-TC-028593.step3.timeout-reversal.json<br>TC-028595 → TD-TC-028595.step1.purchase.json, TD-TC-028595.step2.timeout-reversal.json<br>TC-028596 → TD-TC-028596.step1.purchase.json, TD-TC-028596.step2.timeout-reversal.json<br>TC-028597 → TD-TC-028597.step1.purchase.json, TD-TC-028597.step2.timeout-reversal.json, TD-TC-028597.step3.timeout-reversal.json, TD-TC-028597.step4.timeout-reversal.json<br>TC-028598 → TD-TC-028598.step1.purchase.json, TD-TC-028598.step2.reversal.json, TD-TC-028598.step3.totals.json<br>TC-028609 → TD-TC-028609.step1.purchase.json, TD-TC-028609.step2.reversal.json<br>TC-028610 → TD-TC-028610.step1.purchase.json, TD-TC-028610.step2.timeout-reversal.json<br>TC-028611 → TD-TC-028611.step1.purchase.json, TD-TC-028611.step2.timeout-reversal.json, TD-TC-028611.step3.timeout-reversal.json<br>TC-028613 → TD-TC-028613.step1.purchase.json, TD-TC-028613.step2.timeout-reversal.json<br>TC-028614 → TD-TC-028614.step1.purchase.json, TD-TC-028614.step2.timeout-reversal.json<br>TC-028615 → TD-TC-028615.step1.purchase.json, TD-TC-028615.step2.timeout-reversal.json, TD-TC-028615.step3.timeout-reversal.json, TD-TC-028615.step4.timeout-reversal.json<br>TC-028616 → TD-TC-028616.step1.purchase.json, TD-TC-028616.step2.reversal.json, TD-TC-028616.step3.totals.json<br>TC-028627 → TD-TC-028627.step1.purchase.json, TD-TC-028627.step2.reversal.json<br>TC-028628 → TD-TC-028628.step1.purchase.json, TD-TC-028628.step2.timeout-reversal.json<br>TC-028629 → TD-TC-028629.step1.purchase.json, TD-TC-028629.step2.timeout-reversal.json, TD-TC-028629.step3.timeout-reversal.json<br>TC-028631 → TD-TC-028631.step1.purchase.json, TD-TC-028631.step2.timeout-reversal.json<br>TC-028632 → TD-TC-028632.step1.purchase.json, TD-TC-028632.step2.timeout-reversal.json<br>TC-028633 → TD-TC-028633.step1.purchase.json, TD-TC-028633.step2.timeout-reversal.json, TD-TC-028633.step3.timeout-reversal.json, TD-TC-028633.step4.timeout-reversal.json<br>TC-028634 → TD-TC-028634.step1.purchase.json, TD-TC-028634.step2.reversal.json, TD-TC-028634.step3.totals.json<br>TC-028644 → TD-TC-028644.step1.purchase.json, TD-TC-028644.step2.reversal.json<br>TC-028645 → TD-TC-028645.step1.purchase.json, TD-TC-028645.step2.timeout-reversal.json<br>TC-028646 → TD-TC-028646.step1.purchase.json, TD-TC-028646.step2.timeout-reversal.json, TD-TC-028646.step3.timeout-reversal.json<br>TC-028648 → TD-TC-028648.step1.purchase.json, TD-TC-028648.step2.timeout-reversal.json<br>TC-028649 → TD-TC-028649.step1.purchase.json, TD-TC-028649.step2.timeout-reversal.json<br>TC-028650 → TD-TC-028650.step1.purchase.json, TD-TC-028650.step2.timeout-reversal.json, TD-TC-028650.step3.timeout-reversal.json, TD-TC-028650.step4.timeout-reversal.json<br>TC-028651 → TD-TC-028651.step1.purchase.json, TD-TC-028651.step2.reversal.json, TD-TC-028651.step3.totals.json<br>TC-028661 → TD-TC-028661.step1.purchase.json, TD-TC-028661.step2.reversal.json<br>TC-028662 → TD-TC-028662.step1.purchase.json, TD-TC-028662.step2.timeout-reversal.json<br>TC-028663 → TD-TC-028663.step1.purchase.json, TD-TC-028663.step2.timeout-reversal.json, TD-TC-028663.step3.timeout-reversal.json<br>TC-028665 → TD-TC-028665.step1.purchase.json, TD-TC-028665.step2.timeout-reversal.json<br>TC-028666 → TD-TC-028666.step1.purchase.json, TD-TC-028666.step2.timeout-reversal.json<br>TC-028667 → TD-TC-028667.step1.purchase.json, TD-TC-028667.step2.timeout-reversal.json, TD-TC-028667.step3.timeout-reversal.json, TD-TC-028667.step4.timeout-reversal.json<br>TC-028668 → TD-TC-028668.step1.purchase.json, TD-TC-028668.step2.reversal.json, TD-TC-028668.step3.totals.json<br>TC-028678 → TD-TC-028678.step1.purchase.json, TD-TC-028678.step2.reversal.json<br>TC-028679 → TD-TC-028679.step1.purchase.json, TD-TC-028679.step2.timeout-reversal.json<br>TC-028680 → TD-TC-028680.step1.purchase.json, TD-TC-028680.step2.timeout-reversal.json, TD-TC-028680.step3.timeout-reversal.json<br>TC-028682 → TD-TC-028682.step1.purchase.json, TD-TC-028682.step2.timeout-reversal.json<br>TC-028683 → TD-TC-028683.step1.purchase.json, TD-TC-028683.step2.timeout-reversal.json<br>TC-028684 → TD-TC-028684.step1.purchase.json, TD-TC-028684.step2.timeout-reversal.json, TD-TC-028684.step3.timeout-reversal.json, TD-TC-028684.step4.timeout-reversal.json<br>TC-028685 → TD-TC-028685.step1.purchase.json, TD-TC-028685.step2.reversal.json, TD-TC-028685.step3.totals.json<br>TC-028688 → TD-TC-028688.step1.auth-only.json, TD-TC-028688.step2.cancellation.json<br>TC-028690 → TD-TC-028690.step1.auth-only.json, TD-TC-028690.step2.cancellation.json<br>TC-028714 → TD-TC-028714.step1.auth-only.json, TD-TC-028714.step2.cancellation.json<br>TC-028716 → TD-TC-028716.step1.auth-only.json, TD-TC-028716.step2.completion.json, TD-TC-028716.step3.reversal.json<br>TC-028722 → TD-TC-028722.step1.auth-only.json, TD-TC-028722.step2.cancellation.json, TD-TC-028722.step3.cancellation.json<br>TC-028723 → TD-TC-028723.step1.auth-only.json, TD-TC-028723.step2.cancellation.json, TD-TC-028723.step3.totals.json<br>TC-028738 → TD-TC-028738.json<br>TC-028762 → TD-TC-028762.step1.auth-only.json, TD-TC-028762.step2.cancellation.json<br>TC-028764 → TD-TC-028764.step1.auth-only.json, TD-TC-028764.step2.completion.json, TD-TC-028764.step3.reversal.json<br>TC-028765 → TD-TC-028765.step1.auth-only.json, TD-TC-028765.step2.completion.json, TD-TC-028765.step3.timeout-reversal.json<br>TC-028770 → TD-TC-028770.step1.auth-only.json, TD-TC-028770.step2.cancellation.json, TD-TC-028770.step3.cancellation.json<br>TC-028771 → TD-TC-028771.step1.auth-only.json, TD-TC-028771.step2.cancellation.json, TD-TC-028771.step3.totals.json<br>TC-028802 → TD-TC-028802.step1.auth-only.json, TD-TC-028802.step2.cancellation.json<br>TC-028804 → TD-TC-028804.step1.auth-only.json, TD-TC-028804.step2.completion.json, TD-TC-028804.step3.reversal.json<br>TC-028805 → TD-TC-028805.step1.auth-only.json, TD-TC-028805.step2.completion.json, TD-TC-028805.step3.timeout-reversal.json<br>TC-028808 → TD-TC-028808.step1.auth-only.json, TD-TC-028808.step2.cancellation.json, TD-TC-028808.step3.cancellation.json<br>TC-028809 → TD-TC-028809.step1.auth-only.json, TD-TC-028809.step2.cancellation.json, TD-TC-028809.step3.totals.json<br>TC-028839 → TD-TC-028839.step1.auth-only.json, TD-TC-028839.step2.cancellation.json<br>TC-028841 → TD-TC-028841.step1.auth-only.json, TD-TC-028841.step2.completion.json, TD-TC-028841.step3.reversal.json<br>TC-028842 → TD-TC-028842.step1.auth-only.json, TD-TC-028842.step2.completion.json, TD-TC-028842.step3.timeout-reversal.json<br>TC-028845 → TD-TC-028845.step1.auth-only.json, TD-TC-028845.step2.cancellation.json, TD-TC-028845.step3.cancellation.json<br>TC-028846 → TD-TC-028846.step1.auth-only.json, TD-TC-028846.step2.cancellation.json, TD-TC-028846.step3.totals.json<br>TC-028876 → TD-TC-028876.step1.auth-only.json, TD-TC-028876.step2.cancellation.json<br>TC-028878 → TD-TC-028878.step1.auth-only.json, TD-TC-028878.step2.completion.json, TD-TC-028878.step3.reversal.json<br>TC-028879 → TD-TC-028879.step1.auth-only.json, TD-TC-028879.step2.completion.json, TD-TC-028879.step3.timeout-reversal.json<br>TC-028882 → TD-TC-028882.step1.auth-only.json, TD-TC-028882.step2.cancellation.json, TD-TC-028882.step3.cancellation.json<br>TC-028883 → TD-TC-028883.step1.auth-only.json, TD-TC-028883.step2.cancellation.json, TD-TC-028883.step3.totals.json<br>TC-028913 → TD-TC-028913.step1.auth-only.json, TD-TC-028913.step2.cancellation.json<br>TC-028915 → TD-TC-028915.step1.auth-only.json, TD-TC-028915.step2.completion.json, TD-TC-028915.step3.reversal.json<br>TC-028916 → TD-TC-028916.step1.auth-only.json, TD-TC-028916.step2.completion.json, TD-TC-028916.step3.timeout-reversal.json<br>TC-028919 → TD-TC-028919.step1.auth-only.json, TD-TC-028919.step2.cancellation.json, TD-TC-028919.step3.cancellation.json<br>TC-028920 → TD-TC-028920.step1.auth-only.json, TD-TC-028920.step2.cancellation.json, TD-TC-028920.step3.totals.json<br>TC-028929 → TD-TC-028929.step1.return.json, TD-TC-028929.step2.void-return.json<br>TC-028930 → TD-TC-028930.step1.return.json, TD-TC-028930.step2.void-return.json<br>TC-028931 → TD-TC-028931.json<br>TC-028932 → TD-TC-028932.step1.return.json, TD-TC-028932.step2.void-return.json<br>TC-028933 → TD-TC-028933.step1.return.json, TD-TC-028933.step2.void-return.json<br>TC-028934 → TD-TC-028934.step1.return.json, TD-TC-028934.step2.void-return.json<br>TC-028935 → TD-TC-028935.step1.return.json, TD-TC-028935.step2.void-return.json, TD-TC-028935.step3.void-return.json<br>TC-028936 → TD-TC-028936.step1.return.json, TD-TC-028936.step2.void-return.json, TD-TC-028936.step3.totals.json<br>TC-028937 → TD-TC-028937.step1.return.json, TD-TC-028937.step2.totals.json<br>TC-028938 → TD-TC-028938.json<br>TC-028940 → TD-TC-028940.json<br>TC-028941 → TD-TC-028941.step1.return.json, TD-TC-028941.step2.void-return.json<br>TC-028942 → TD-TC-028942.step1.return.json, TD-TC-028942.step2.void-return.json<br>TC-028943 → TD-TC-028943.step1.return.json, TD-TC-028943.step2.void-return.json<br>TC-028944 → TD-TC-028944.step1.return.json, TD-TC-028944.step2.void-return.json, TD-TC-028944.step3.void-return.json<br>TC-028945 → TD-TC-028945.step1.return.json, TD-TC-028945.step2.void-return.json, TD-TC-028945.step3.totals.json<br>TC-028946 → TD-TC-028946.step1.return.json, TD-TC-028946.step2.totals.json<br>TC-028947 → TD-TC-028947.json<br>TC-028949 → TD-TC-028949.json<br>TC-028950 → TD-TC-028950.step1.return.json, TD-TC-028950.step2.void-return.json<br>TC-028951 → TD-TC-028951.step1.return.json, TD-TC-028951.step2.void-return.json<br>TC-028952 → TD-TC-028952.step1.return.json, TD-TC-028952.step2.void-return.json<br>TC-028953 → TD-TC-028953.step1.return.json, TD-TC-028953.step2.void-return.json, TD-TC-028953.step3.void-return.json<br>TC-028954 → TD-TC-028954.step1.return.json, TD-TC-028954.step2.void-return.json, TD-TC-028954.step3.totals.json<br>TC-028955 → TD-TC-028955.step1.return.json, TD-TC-028955.step2.totals.json<br>TC-028957 → TD-TC-028957.json<br>TC-028958 → TD-TC-028958.step1.return.json, TD-TC-028958.step2.void-return.json<br>TC-028959 → TD-TC-028959.step1.return.json, TD-TC-028959.step2.void-return.json<br>TC-028960 → TD-TC-028960.step1.return.json, TD-TC-028960.step2.void-return.json<br>TC-028961 → TD-TC-028961.step1.return.json, TD-TC-028961.step2.void-return.json, TD-TC-028961.step3.void-return.json<br>TC-028962 → TD-TC-028962.step1.return.json, TD-TC-028962.step2.void-return.json, TD-TC-028962.step3.totals.json<br>TC-028963 → TD-TC-028963.step1.return.json, TD-TC-028963.step2.totals.json<br>TC-028965 → TD-TC-028965.json<br>TC-028966 → TD-TC-028966.step1.return.json, TD-TC-028966.step2.void-return.json<br>TC-028967 → TD-TC-028967.step1.return.json, TD-TC-028967.step2.void-return.json<br>TC-028968 → TD-TC-028968.step1.return.json, TD-TC-028968.step2.void-return.json<br>TC-028969 → TD-TC-028969.step1.return.json, TD-TC-028969.step2.void-return.json, TD-TC-028969.step3.void-return.json<br>TC-028970 → TD-TC-028970.step1.return.json, TD-TC-028970.step2.void-return.json, TD-TC-028970.step3.totals.json<br>TC-028971 → TD-TC-028971.step1.return.json, TD-TC-028971.step2.totals.json<br>TC-028973 → TD-TC-028973.json<br>TC-028974 → TD-TC-028974.step1.return.json, TD-TC-028974.step2.void-return.json<br>TC-028975 → TD-TC-028975.step1.return.json, TD-TC-028975.step2.void-return.json<br>TC-028976 → TD-TC-028976.step1.return.json, TD-TC-028976.step2.void-return.json<br>TC-028977 → TD-TC-028977.step1.return.json, TD-TC-028977.step2.void-return.json, TD-TC-028977.step3.void-return.json<br>TC-028978 → TD-TC-028978.step1.return.json, TD-TC-028978.step2.void-return.json, TD-TC-028978.step3.totals.json<br>TC-028979 → TD-TC-028979.step1.return.json, TD-TC-028979.step2.totals.json<br>TC-028981 → TD-TC-028981.json<br>TC-028982 → TD-TC-028982.step1.balance-inquiry.json, TD-TC-028982.step2.totals.json<br>TC-028983 → TD-TC-028983.json<br>TC-028985 → TD-TC-028985.json<br>TC-028986 → TD-TC-028986.step1.balance-inquiry.json, TD-TC-028986.step2.totals.json<br>TC-028987 → TD-TC-028987.json<br>TC-028989 → TD-TC-028989.json<br>TC-028990 → TD-TC-028990.step1.balance-inquiry.json, TD-TC-028990.step2.totals.json<br>TC-028992 → TD-TC-028992.json<br>TC-028993 → TD-TC-028993.step1.balance-inquiry.json, TD-TC-028993.step2.totals.json<br>TC-028995 → TD-TC-028995.json<br>TC-028996 → TD-TC-028996.step1.balance-inquiry.json, TD-TC-028996.step2.totals.json<br>TC-028998 → TD-TC-028998.json<br>TC-028999 → TD-TC-028999.step1.balance-inquiry.json, TD-TC-028999.step2.totals.json<br>TC-029014 → TD-TC-029014.step1.purchase.json, TD-TC-029014.step2.reversal.json, TD-TC-029014.step3.reversal.json<br>TC-029016 → TD-TC-029016.step1.purchase.json, TD-TC-029016.step2.reversal.json, TD-TC-029016.step3.reversal.json<br>TC-029018 → TD-TC-029018.step1.purchase.json, TD-TC-029018.step2.reversal.json, TD-TC-029018.step3.reversal.json<br>TC-029020 → TD-TC-029020.step1.purchase.json, TD-TC-029020.step2.reversal.json, TD-TC-029020.step3.reversal.json<br>TC-029022 → TD-TC-029022.step1.purchase.json, TD-TC-029022.step2.reversal.json, TD-TC-029022.step3.reversal.json<br>TC-029024 → TD-TC-029024.step1.purchase.json, TD-TC-029024.step2.reversal.json, TD-TC-029024.step3.reversal.json<br>TC-029039 → TD-TC-029039.json<br>TC-029040 → TD-TC-029040.json<br>TC-029041 → TD-TC-029041.json<br>TC-029042 → TD-TC-029042.json<br>TC-029043 → TD-TC-029043.json<br>TC-029044 → TD-TC-029044.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-028717.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/maestro_direct_debit/Maestro_Direct_Debit_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028582** (BR40_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Transaction Link Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Transaction Link Identifier) → Purchase Reversal sending Table 072 Transaction Link Identifier<br>**File:** `TD-TC-028582.step1.purchase.json`, `TD-TC-028582.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-028582.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5560854323293366`**<br>• **Card Discretionary Block Data** = **`27112011643810565110`**<br>• **Encrypted PIN Block Data** = **`6AF7F51C07EADBC6E327F2FD80CD2AC4AC7D`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`285821`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`052`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0101000004`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`221Y`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-028582.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5560854323293366`**<br>• **Card Discretionary Block Data** = **`2711`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`285821`**<br>• **Approval Number** = **`M4VH09`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`054`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `072` **Transaction Link Identifier**: Length = **`022`**, Data = **`5GTJF7MQILJ4UAOJ3HYJ5E`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 1](<../../../../30_11_11_full_run/maestro_direct_debit/test_cases/test_cases.jsonl#L1>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**33 TCs** (Main)<br>TC-028693 → TD-TC-028693.json<br>TC-028700 → TD-TC-028700.json<br>TC-028701 → TD-TC-028701.json<br>TC-028707 → TD-TC-028707.json<br>TC-028712 → TD-TC-028712.json<br>TC-028740 → TD-TC-028740.json<br>TC-028747 → TD-TC-028747.json<br>TC-028748 → TD-TC-028748.json<br>TC-028754 → TD-TC-028754.json<br>TC-028759 → TD-TC-028759.json<br>TC-028781 → TD-TC-028781.json<br>TC-028789 → TD-TC-028789.json<br>TC-028800 → TD-TC-028800.json<br>TC-028818 → TD-TC-028818.json<br>TC-028826 → TD-TC-028826.json<br>TC-028837 → TD-TC-028837.json<br>TC-028855 → TD-TC-028855.json<br>TC-028863 → TD-TC-028863.json<br>TC-028874 → TD-TC-028874.json<br>TC-028892 → TD-TC-028892.json<br>TC-028900 → TD-TC-028900.json<br>TC-028911 → TD-TC-028911.json<br>TC-029051 → TD-TC-029051.json<br>TC-029053 → TD-TC-029053.json<br>TC-029054 → TD-TC-029054.json<br>TC-029055 → TD-TC-029055.json<br>TC-029056 → TD-TC-029056.json<br>TC-029058 → TD-TC-029058.json<br>TC-029059 → TD-TC-029059.json<br>TC-029060 → TD-TC-029060.json<br>TC-029061 → TD-TC-029061.json<br>TC-029064 → TD-TC-029064.json<br>TC-029065 → TD-TC-029065.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/maestro_direct_debit/Maestro_Direct_Debit_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028693** (BR40_TS7_TC7)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Authorization Only sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-028693.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5560853835394902`**<br>• **Card Discretionary Block Data** = **`27062016319344283910`**<br>• **Encrypted PIN Block Data** = **`86C9F5220C7730612F034A2F0B478D2947EE`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`286931`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 106](<../../../../30_11_11_full_run/maestro_direct_debit/test_cases/test_cases.jsonl#L106>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-029066 → TD-TC-029066.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/maestro_direct_debit/Maestro_Direct_Debit_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029066** (BR40_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-029066.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5533524508730037`**<br>• **Card Discretionary Block Data** = **`27022017619383747310`**<br>• **Encrypted PIN Block Data** = **`2D5EB5B8ADE09FFF1AC41350D15A3C647706`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`290661`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 424](<../../../../30_11_11_full_run/maestro_direct_debit/test_cases/test_cases.jsonl#L424>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**Main**<br>`TC-028582`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A3 (30-11): opened TD-TC-028582, TD-TC-028688, TD-TC-028689 and sidecars; Rule governs data returned in a response (K-table); cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `bd3bbf6a`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/maestro_direct_debit/Maestro_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028582** (BR40_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Transaction Link Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Transaction Link Identifier) → Purchase Reversal sending Table 072 Transaction Link Identifier<br>**File:** `TD-TC-028582.step1.purchase.json`, `TD-TC-028582.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-028582/688/689 step 1 send T049 '221Y' (sub-table 22 = Y); step 2 sends T072 L=022` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A3 (30-11): opened TD-TC-028582, TD-TC-028688, TD-TC-028689 and sidecars; Rule governs data returned in a response (K-table); cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**Main**<br>`TC-028582`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A4 (30-11): opened TD-TC-028582, TD-TC-028688, TD-TC-028689 and sidecars; Rule governs data returned in a response (K-table); cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `f2766a3d`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/maestro_direct_debit/Maestro_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028582** (BR40_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Transaction Link Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Transaction Link Identifier) → Purchase Reversal sending Table 072 Transaction Link Identifier<br>**File:** `TD-TC-028582.step1.purchase.json`, `TD-TC-028582.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-028582/688/689 step 1 send T049 '221Y' (sub-table 22 = Y); step 2 sends T072 L=022` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A4 (30-11): opened TD-TC-028582, TD-TC-028688, TD-TC-028689 and sidecars; Rule governs data returned in a response (K-table); cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**Main**<br>`TC-028582`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A5 (30-11): opened TD-TC-028582, TD-TC-028688, TD-TC-028689 and sidecars; Rule governs data returned in a response (K-table); cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `81346ca6`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/maestro_direct_debit/Maestro_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028582** (BR40_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Transaction Link Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Transaction Link Identifier) → Purchase Reversal sending Table 072 Transaction Link Identifier<br>**File:** `TD-TC-028582.step1.purchase.json`, `TD-TC-028582.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-028582/688/689 step 1 send T049 '221Y' (sub-table 22 = Y); step 2 sends T072 L=022` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A5 (30-11): opened TD-TC-028582, TD-TC-028688, TD-TC-028689 and sidecars; Rule governs data returned in a response (K-table); cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**Main**<br>`TC-028582`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A6 (30-11): opened TD-TC-028582, TD-TC-028688, TD-TC-028689 and sidecars; Rule governs data returned in a response (K-table); cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `2db53568`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/maestro_direct_debit/Maestro_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028582** (BR40_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Transaction Link Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Transaction Link Identifier) → Purchase Reversal sending Table 072 Transaction Link Identifier<br>**File:** `TD-TC-028582.step1.purchase.json`, `TD-TC-028582.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-028582/688/689 step 1 send T049 '221Y' (sub-table 22 = Y); step 2 sends T072 L=022` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A6 (30-11): opened TD-TC-028582, TD-TC-028688, TD-TC-028689 and sidecars; Rule governs data returned in a response (K-table); cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-028582`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A7 (30-11): opened TD-TC-028582, TD-TC-028688, TD-TC-028689 and sidecars; Rule governs data returned in a response (K-table); cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `b586bfbb`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/maestro_direct_debit/Maestro_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028582** (BR40_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Transaction Link Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Transaction Link Identifier) → Purchase Reversal sending Table 072 Transaction Link Identifier<br>**File:** `TD-TC-028582.step1.purchase.json`, `TD-TC-028582.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-028582/688/689 step 1 send T049 '221Y' (sub-table 22 = Y); step 2 sends T072 L=022` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): opened TD-TC-028582, TD-TC-028688, TD-TC-028689 and sidecars; Rule governs data returned in a response (K-table); cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-028582`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A8 (30-11): opened TD-TC-028582, TD-TC-028688, TD-TC-028689 and sidecars; Rule governs data returned in a response (K-table); cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `df512668`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/maestro_direct_debit/Maestro_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028582** (BR40_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Transaction Link Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Transaction Link Identifier) → Purchase Reversal sending Table 072 Transaction Link Identifier<br>**File:** `TD-TC-028582.step1.purchase.json`, `TD-TC-028582.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-028582/688/689 step 1 send T049 '221Y' (sub-table 22 = Y); step 2 sends T072 L=022` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): opened TD-TC-028582, TD-TC-028688, TD-TC-028689 and sidecars; Rule governs data returned in a response (K-table); cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-028582`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A9 (30-11): opened TD-TC-028582, TD-TC-028688, TD-TC-028689 and sidecars; Rule governs data returned in a response (K-table); cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `60f91d56`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/maestro_direct_debit/Maestro_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028582** (BR40_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Transaction Link Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Transaction Link Identifier) → Purchase Reversal sending Table 072 Transaction Link Identifier<br>**File:** `TD-TC-028582.step1.purchase.json`, `TD-TC-028582.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-028582/688/689 step 1 send T049 '221Y' (sub-table 22 = Y); step 2 sends T072 L=022` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): opened TD-TC-028582, TD-TC-028688, TD-TC-028689 and sidecars; Rule governs data returned in a response (K-table); cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-028582`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A10 (30-11): opened TD-TC-028582, TD-TC-028688, TD-TC-028689 and sidecars; Rule governs data returned in a response (K-table); cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `1023c8cc`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-057<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/maestro_direct_debit/Maestro_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028582** (BR40_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Transaction Link Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Transaction Link Identifier) → Purchase Reversal sending Table 072 Transaction Link Identifier<br>**File:** `TD-TC-028582.step1.purchase.json`, `TD-TC-028582.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-028582/688/689 step 1 send T049 '221Y' (sub-table 22 = Y); step 2 sends T072 L=022` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): opened TD-TC-028582, TD-TC-028688, TD-TC-028689 and sidecars; Rule governs data returned in a response (K-table); cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-028717`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C6 (30-11): opened TC-028717 and its test data; several acceptable codes without a stated host setup (precedent C-04: NEEDS_SME)<br><br>**Action:** one expected Response Code<br><br>**Recorded review:** `c38d04bc`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/maestro_direct_debit/Maestro_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028717** (BR40_TS7_TC31)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved"*<br>**Goal:** Valid flow: Authorization Only → Purchase/Capture → Time-out Reversal<br>**File:** `TD-TC-028717.step1.auth-only.json`, `TD-TC-028717.step2.completion.json`, `TD-TC-028717.step3.timeout-reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `expected_response.response_code step 3`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TC-028717 and its test data; several acceptable codes without a stated host setup (precedent C-04: NEEDS_SME) ⚠️<br><br>**Step 4: Action.** one expected Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-028717`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C7 (30-11): opened TD-TC-028717.step2.completion.json: no Segment 130; no rule found that decides whether a completion of an EMV auth carries chip data (S-xx precedent)<br><br>**Action:** BUYPASS to confirm<br><br>**Recorded review:** `0e5301c7`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/maestro_direct_debit/Maestro_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028717** (BR40_TS7_TC31)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved"*<br>**Goal:** Valid flow: Authorization Only → Purchase/Capture → Time-out Reversal<br>**File:** `TD-TC-028717.step1.auth-only.json`, `TD-TC-028717.step2.completion.json`, `TD-TC-028717.step3.timeout-reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `step 2 Segment 130`<br><br>**Step 2: What the test data sends / setup.** `(absent) on Completion of EMV Auth Only` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TD-TC-028717.step2.completion.json: no Segment 130; no rule found that decides whether a completion of an EMV auth carries chip data (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-028724`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C8 (30-11): opened TD-TC-028724.step3.totals.json; CODE-RULE-053 only says grand total excludes AO, it does not say whether a completed Auth Only keeps an AO bucket (S-xx precedent)<br><br>**Action:** BUYPASS to confirm<br><br>**Recorded review:** `46eeea56`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/maestro_direct_debit/Maestro_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028724** (BR40_TS7_TC38)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-028724.step1.auth-only.json`, `TD-TC-028724.step2.completion.json`, `TD-TC-028724.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Seg 105 AO bucket`<br><br>**Step 2: What the test data sends / setup.** `only DB bucket after Auth Only + completion` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TD-TC-028724.step3.totals.json; CODE-RULE-053 only says grand total excludes AO, it does not say whether a completed Auth Only keeps an AO bucket (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-028937`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C9 (30-11): opened TD-TC-028937 steps 1-2; a Merchandise Return gives a negative amount and ATL105 defines no sign for the totals amount fields (S-xx precedent)<br><br>**Action:** BUYPASS to confirm sign of negative net<br><br>**Recorded review:** `b70ea9ea`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/maestro_direct_debit/Maestro_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028937** (BR40_TS13_TC10)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-028937.step1.return.json`, `TD-TC-028937.step2.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Seg 105 Totals`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000 after Merchandise Return 1500` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TD-TC-028937 steps 1-2; a Merchandise Return gives a negative amount and ATL105 defines no sign for the totals amount fields (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm sign of negative net

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**32 TCs** (Main)<br>TC-028586 → TD-TC-028586.step1.purchase.json, TD-TC-028586.step2.reversal.json<br>TC-028589 → TD-TC-028589.step1.purchase.json, TD-TC-028589.step2.timeout-reversal.json<br>TC-028604 → TD-TC-028604.step1.purchase.json, TD-TC-028604.step2.reversal.json<br>TC-028607 → TD-TC-028607.step1.purchase.json, TD-TC-028607.step2.timeout-reversal.json<br>TC-028622 → TD-TC-028622.step1.purchase.json, TD-TC-028622.step2.reversal.json<br>TC-028625 → TD-TC-028625.step1.purchase.json, TD-TC-028625.step2.timeout-reversal.json<br>TC-028639 → TD-TC-028639.step1.purchase.json, TD-TC-028639.step2.reversal.json<br>TC-028642 → TD-TC-028642.step1.purchase.json, TD-TC-028642.step2.timeout-reversal.json<br>TC-028656 → TD-TC-028656.step1.purchase.json, TD-TC-028656.step2.reversal.json<br>TC-028659 → TD-TC-028659.step1.purchase.json, TD-TC-028659.step2.timeout-reversal.json<br>TC-028673 → TD-TC-028673.step1.purchase.json, TD-TC-028673.step2.reversal.json<br>TC-028676 → TD-TC-028676.step1.purchase.json, TD-TC-028676.step2.timeout-reversal.json<br>TC-028709 → TD-TC-028709.step1.auth-only.json, TD-TC-028709.step2.cancellation.json<br>TC-028711 → TD-TC-028711.step1.auth-only.json, TD-TC-028711.step2.completion.json<br>TC-028756 → TD-TC-028756.step1.auth-only.json, TD-TC-028756.step2.cancellation.json<br>TC-028758 → TD-TC-028758.step1.auth-only.json, TD-TC-028758.step2.completion.json<br>TC-028797 → TD-TC-028797.step1.auth-only.json, TD-TC-028797.step2.cancellation.json<br>TC-028799 → TD-TC-028799.step1.auth-only.json, TD-TC-028799.step2.completion.json<br>TC-028834 → TD-TC-028834.step1.auth-only.json, TD-TC-028834.step2.cancellation.json<br>TC-028836 → TD-TC-028836.step1.auth-only.json, TD-TC-028836.step2.completion.json<br>TC-028871 → TD-TC-028871.step1.auth-only.json, TD-TC-028871.step2.cancellation.json<br>TC-028873 → TD-TC-028873.step1.auth-only.json, TD-TC-028873.step2.completion.json<br>TC-028908 → TD-TC-028908.step1.auth-only.json, TD-TC-028908.step2.cancellation.json<br>TC-028910 → TD-TC-028910.step1.auth-only.json, TD-TC-028910.step2.completion.json<br>TC-028933 → TD-TC-028933.step1.return.json, TD-TC-028933.step2.void-return.json<br>TC-028942 → TD-TC-028942.step1.return.json, TD-TC-028942.step2.void-return.json<br>TC-028951 → TD-TC-028951.step1.return.json, TD-TC-028951.step2.void-return.json<br>TC-028959 → TD-TC-028959.step1.return.json, TD-TC-028959.step2.void-return.json<br>TC-028967 → TD-TC-028967.step1.return.json, TD-TC-028967.step2.void-return.json<br>TC-028975 → TD-TC-028975.step1.return.json, TD-TC-028975.step2.void-return.json<br>TC-029058 → TD-TC-029058.json<br>TC-029059 → TD-TC-029059.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/maestro_direct_debit/Maestro_Direct_Debit_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028586** (BR40_TS1_TC7)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-028586.step1.purchase.json`, `TD-TC-028586.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `TD-TC-028586.step2.reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-028737`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C3 (30-11): opened TD-TC-028737.json and spec p.95: the card is debit; Section 10.2.2 debit list does not include Mail/Phone Reversal, so the negative premise has an ATL105 basis and the credit-list argument does not apply<br><br>**Conclusion:** validator premise relies on the credit list (10.1.2)<br><br>**Recorded review:** `a0cc578d`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/maestro_direct_debit/Maestro_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028737** (BR40_TS7_TC50)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Maestro Direct Debit card (transaction not supported) → declined<br>**File:** `TD-TC-028737.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `test_objective / Prompt Code C (Mail/Phone Reversal)`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal on Maestro Direct Debit card type 011, expected decline` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): opened TD-TC-028737.json and spec p.95: the card is debit; Section 10.2.2 debit list does not include Mail/Phone Reversal, so the negative premise has an ATL105 basis and the credit-list argument does not apply<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator premise relies on the credit list (10.1.2)

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-029057`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C5 (30-11): opened TD-TC-029057.json: the negative test omits Standard Message Data Segment 100, so there is no 'different terminal' at all (precedent C-07 on Segment-100-omission tests; part D: generated terminal is an environment value)<br><br>**Conclusion:** n/a - test objective is omission of Segment 100<br><br>**Recorded review:** `8420ddac`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/maestro_direct_debit/Maestro_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029057** (BR40_TS2_TC1)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture required Standard Message Data Segment omitted → declined"*<br>**Goal:** required segment 100 Standard Message Data Segment omitted<br>**File:** `TD-TC-029057.json`, status `ready`<br><br>**Step 1: What the TC carries.** `Seg 100 → Terminal Identifier`<br><br>**Step 2: What the test data sends / setup.** `Segment 100 omitted (None)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TD-TC-029057.json: the negative test omits Standard Message Data Segment 100, so there is no 'different terminal' at all (precedent C-07 on Segment-100-omission tests; part D: generated terminal is an environment value)<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** n/a - test objective is omission of Segment 100

</td>
</tr>
</tbody>
</table>
