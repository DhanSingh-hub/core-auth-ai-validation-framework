# Run Set 30-11-2026: Defect Sheet (Interlink Debit, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/interlink_debit/test_cases/test_cases.jsonl>) (413 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/interlink_debit/test_data>) (715 files)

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

**Main:** `atl105-full-generated-26914aa6d1`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `interlink_debit:main:20261201-154142-06fd72` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** BLOCKED 386 · FAIL 26 · REVIEW 1

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [Interlink_Debit_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/interlink_debit/Interlink_Debit_Defect_Demo_Sheet.md>) · easy-read: [Interlink_Debit_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/interlink_debit/Interlink_Debit_Defect_Sheet_Easy_Read.md>)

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

8-12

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

13-14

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (4 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

8-12

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (2 results)

</td>
<td align="left" valign="top">

13-14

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

Generated from the finalized batch(es) `interlink_debit@20261201-154142-06fd72`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**1 TC** (Main)<br>TC-033789 → TD-TC-033789.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Other negative tests that break a second rule besides the one under test)<br>`D-09`

</td>
<td align="left" valign="top">

**Other negative tests that break a second rule besides the one under test.**<br><br>This balance inquiry must carry the data read from the card (entry mode 07 = contactless chip read), but Card Discretionary Block Data is empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here.<br><br>**Review:** ❌ confirmed for this example (medium confidence).<br><br>**Fix:** only the Account Number length broken; card data of the contactless read (entry mode 07) present<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "If the Account Number is obtained from a Track 2 card reader, instead of being manually keyed, the Account Number and Card Discretionary Block Data should consist of all data read from the card between, but not including, the Start Sentinel and End Sentinel." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/interlink_debit/Interlink_Debit_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033789** (BR54_TS20_TC1)<br>**Name:** *"BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined"*<br>**Goal:** Account Number one byte over its documented maximum length (24)<br>**File:** `TD-TC-033789.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `109`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `E` + `011`<br>• **Account Number** = **`AAAAAAAAAAAAAAAAAAAAAAAAA`**<br>• **Encrypted PIN Block Data** = **`359B4D0F4ADED035EE4C4EF377CD7D638619`**<br>• **Sequence Number** = **`337891`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** This balance inquiry must carry the data read from the card (entry mode 07 = contactless chip read), but Card Discretionary Block Data is empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here. ❌<br>• **Actual** = `(empty)` ❌<br>• **Expected** = Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's Interlink Debit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Corrected version.** only the Account Number length broken; card data of the contactless read (entry mode 07) present<br><br>**Check by hand:** step 1, [TD-TC-033789.json line 15](<../../../../30_11_11_full_run/interlink_debit/test_data/TD-TC-033789.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**18 TCs** (Main)<br>TC-033471 → TD-TC-033471.step1.auth-only.json, TD-TC-033471.step2.completion.json, TD-TC-033471.step3.totals.json<br>TC-033472 → TD-TC-033472.step1.auth-only.json, TD-TC-033472.step2.totals.json<br>TC-033517 → TD-TC-033517.step1.auth-only.json, TD-TC-033517.step2.completion.json, TD-TC-033517.step3.totals.json<br>TC-033518 → TD-TC-033518.step1.auth-only.json, TD-TC-033518.step2.totals.json<br>TC-033553 → TD-TC-033553.step1.auth-only.json, TD-TC-033553.step2.completion.json, TD-TC-033553.step3.totals.json<br>TC-033554 → TD-TC-033554.step1.auth-only.json, TD-TC-033554.step2.totals.json<br>TC-033588 → TD-TC-033588.step1.auth-only.json, TD-TC-033588.step2.completion.json, TD-TC-033588.step3.totals.json<br>TC-033589 → TD-TC-033589.step1.auth-only.json, TD-TC-033589.step2.totals.json<br>TC-033623 → TD-TC-033623.step1.auth-only.json, TD-TC-033623.step2.completion.json, TD-TC-033623.step3.totals.json<br>TC-033624 → TD-TC-033624.step1.auth-only.json, TD-TC-033624.step2.totals.json<br>TC-033658 → TD-TC-033658.step1.auth-only.json, TD-TC-033658.step2.completion.json, TD-TC-033658.step3.totals.json<br>TC-033659 → TD-TC-033659.step1.auth-only.json, TD-TC-033659.step2.totals.json<br>TC-033672 → TD-TC-033672.step1.return.json, TD-TC-033672.step2.void-return.json, TD-TC-033672.step3.totals.json<br>TC-033681 → TD-TC-033681.step1.return.json, TD-TC-033681.step2.void-return.json, TD-TC-033681.step3.totals.json<br>TC-033690 → TD-TC-033690.step1.return.json, TD-TC-033690.step2.void-return.json, TD-TC-033690.step3.totals.json<br>TC-033698 → TD-TC-033698.step1.return.json, TD-TC-033698.step2.void-return.json, TD-TC-033698.step3.totals.json<br>TC-033706 → TD-TC-033706.step1.return.json, TD-TC-033706.step2.void-return.json, TD-TC-033706.step3.totals.json<br>TC-033714 → TD-TC-033714.step1.return.json, TD-TC-033714.step2.void-return.json, TD-TC-033714.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** DB count 00001 with amount 00001500 for the 1500 Purchase/Capture completion<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/interlink_debit/Interlink_Debit_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033471** (BR54_TS7_TC34)<br>**Name:** *"BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-033471.step1.auth-only.json`, `TD-TC-033471.step2.completion.json`, `TD-TC-033471.step3.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-033471.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5560899826011500`**<br>• **Card Discretionary Block Data** = **`28082011143896601710`**<br>• **Encrypted PIN Block Data** = **`32959212FD97136724E018AB843D0E50C1EB`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`334711`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-033471.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5560899826011500`**<br>• **Card Discretionary Block Data** = **`2808`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`334711`**<br>• **Approval Number** = **`RBQBUC`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-033471.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`SCDOV4DY`**<br>• **Software Version** = **`G6M9GL7C`**<br>• **Firmware Version** = **`RCCLPZB6`**<br>• **Sequence Number** = **`334712`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`DB  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** DB count 00001 with amount 00001500 for the 1500 Purchase/Capture completion<br><br>**Check by hand:** step 3, [TD-TC-033471.step3.totals.json line 5](<../../../../30_11_11_full_run/interlink_debit/test_data/TD-TC-033471.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**6 TCs** (Main)<br>TC-033464 → TD-TC-033464.step1.auth-only.json, TD-TC-033464.step2.completion.json, TD-TC-033464.step3.timeout-reversal.json<br>TC-033510 → TD-TC-033510.step1.auth-only.json, TD-TC-033510.step2.completion.json, TD-TC-033510.step3.timeout-reversal.json<br>TC-033548 → TD-TC-033548.step1.auth-only.json, TD-TC-033548.step2.completion.json, TD-TC-033548.step3.timeout-reversal.json<br>TC-033583 → TD-TC-033583.step1.auth-only.json, TD-TC-033583.step2.completion.json, TD-TC-033583.step3.timeout-reversal.json<br>TC-033618 → TD-TC-033618.step1.auth-only.json, TD-TC-033618.step2.completion.json, TD-TC-033618.step3.timeout-reversal.json<br>TC-033653 → TD-TC-033653.step1.auth-only.json, TD-TC-033653.step2.completion.json, TD-TC-033653.step3.timeout-reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(A Time-out Reversal is sent for a debit Completion (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**A Time-out Reversal is sent for a debit Completion (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>Step 3 reverses the debit Completion of step 2 with a Time-out Reversal, but ATL105 does not support a Time-out Reversal for a debit Completion transaction.<br><br>**Review:** ❌ confirmed for this example (high confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** no Time-out Reversal of a debit Completion<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.95** (printed 10-18), Section 10.2.2 Supported Transaction Types: "Note: Time-out Reversal for debit Completion transaction is not supported." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=95>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.95** [AI review]: "Time-out Reversal for debit Completion transaction is not supported" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=95>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/interlink_debit/Interlink_Debit_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033464** (BR54_TS7_TC27)<br>**Name:** *"BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved"*<br>**Goal:** Valid flow: Authorization Only → Purchase/Capture → Time-out Reversal<br>**File:** `TD-TC-033464.step1.auth-only.json`, `TD-TC-033464.step2.completion.json`, `TD-TC-033464.step3.timeout-reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-033464.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5567994202982847`**<br>• **Card Discretionary Block Data** = **`30032012516854105110`**<br>• **Encrypted PIN Block Data** = **`751BF42D68E87F5AB8512D97BAA499AA1FB0`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`334641`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-033464.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5567994202982847`**<br>• **Card Discretionary Block Data** = **`3003`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`334641`**<br>• **Approval Number** = **`LONTFG`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-033464.step3.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `011` ❌<br>• **Account Number** = **`5567994202982847`**<br>• **Card Discretionary Block Data** = **`3003`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`334641`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 3 reverses the debit Completion of step 2 with a Time-out Reversal, but ATL105 does not support a Time-out Reversal for a debit Completion transaction. ❌<br>• **Actual** = `Z (Time-out Reversal)` ❌<br>• **Expected** = Remove the Time-out Reversal of the debit Completion (or replace the test case); ask BUYPASS how an unanswered debit Completion is to be handled.<br><br>**Corrected version.** no Time-out Reversal of a debit Completion<br><br>**Check by hand:** step 3, [TD-TC-033464.step3.timeout-reversal.json line 10](<../../../../30_11_11_full_run/interlink_debit/test_data/TD-TC-033464.step3.timeout-reversal.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**6 TCs** (Main)<br>TC-033472 → TD-TC-033472.step1.auth-only.json, TD-TC-033472.step2.totals.json<br>TC-033518 → TD-TC-033518.step1.auth-only.json, TD-TC-033518.step2.totals.json<br>TC-033554 → TD-TC-033554.step1.auth-only.json, TD-TC-033554.step2.totals.json<br>TC-033589 → TD-TC-033589.step1.auth-only.json, TD-TC-033589.step2.totals.json<br>TC-033624 → TD-TC-033624.step1.auth-only.json, TD-TC-033624.step2.totals.json<br>TC-033659 → TD-TC-033659.step1.auth-only.json, TD-TC-033659.step2.totals.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** 'AO  ' is not the DB bucket of a Interlink Debit card.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** A value that meets: Fixed 4 characters, left-aligned and space-filled; DB = Debit bucket.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.365** (printed 13-32), Element 13 Card Label (Chapter 13): "Fixed length of four alphanumeric characters; left-aligned and space-filled" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=60>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/interlink_debit/Interlink_Debit_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033472** (BR54_TS7_TC35)<br>**Name:** *"BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only approved → Totals Request<br>**File:** `TD-TC-033472.step1.auth-only.json`, `TD-TC-033472.step2.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-033472.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5560968824346836`**<br>• **Card Discretionary Block Data** = **`30092014062191772610`**<br>• **Encrypted PIN Block Data** = **`22829DBA602DB4D01F32F1DB754CAC81D141`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`334721`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-033472.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`LQOY92KG`**<br>• **Software Version** = **`8KFZ7U1O`**<br>• **Firmware Version** = **`1KB08MU6`**<br>• **Sequence Number** = **`334722`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`AO  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'AO  ' is not the DB bucket of a Interlink Debit card. ⚠️<br>• **Actual** = `AO  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; DB = Debit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; DB = Debit bucket.<br><br>**Check by hand:** step 2, [TD-TC-033472.step2.totals.json line 20](<../../../../30_11_11_full_run/interlink_debit/test_data/TD-TC-033472.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**145 TCs** (Main)<br>TC-033334 → TD-TC-033334.step1.purchase.json, TD-TC-033334.step2.reversal.json<br>TC-033342 → TD-TC-033342.step1.purchase.json, TD-TC-033342.step2.reversal.json<br>TC-033343 → TD-TC-033343.step1.purchase.json, TD-TC-033343.step2.timeout-reversal.json<br>TC-033344 → TD-TC-033344.step1.purchase.json, TD-TC-033344.step2.timeout-reversal.json, TD-TC-033344.step3.timeout-reversal.json<br>TC-033346 → TD-TC-033346.step1.purchase.json, TD-TC-033346.step2.timeout-reversal.json<br>TC-033347 → TD-TC-033347.step1.purchase.json, TD-TC-033347.step2.timeout-reversal.json<br>TC-033348 → TD-TC-033348.step1.purchase.json, TD-TC-033348.step2.timeout-reversal.json, TD-TC-033348.step3.timeout-reversal.json, TD-TC-033348.step4.timeout-reversal.json<br>TC-033349 → TD-TC-033349.step1.purchase.json, TD-TC-033349.step2.reversal.json, TD-TC-033349.step3.totals.json<br>TC-033360 → TD-TC-033360.step1.purchase.json, TD-TC-033360.step2.reversal.json<br>TC-033361 → TD-TC-033361.step1.purchase.json, TD-TC-033361.step2.timeout-reversal.json<br>TC-033362 → TD-TC-033362.step1.purchase.json, TD-TC-033362.step2.timeout-reversal.json, TD-TC-033362.step3.timeout-reversal.json<br>TC-033364 → TD-TC-033364.step1.purchase.json, TD-TC-033364.step2.timeout-reversal.json<br>TC-033365 → TD-TC-033365.step1.purchase.json, TD-TC-033365.step2.timeout-reversal.json<br>TC-033366 → TD-TC-033366.step1.purchase.json, TD-TC-033366.step2.timeout-reversal.json, TD-TC-033366.step3.timeout-reversal.json, TD-TC-033366.step4.timeout-reversal.json<br>TC-033367 → TD-TC-033367.step1.purchase.json, TD-TC-033367.step2.reversal.json, TD-TC-033367.step3.totals.json<br>TC-033378 → TD-TC-033378.step1.purchase.json, TD-TC-033378.step2.reversal.json<br>TC-033379 → TD-TC-033379.step1.purchase.json, TD-TC-033379.step2.timeout-reversal.json<br>TC-033380 → TD-TC-033380.step1.purchase.json, TD-TC-033380.step2.timeout-reversal.json, TD-TC-033380.step3.timeout-reversal.json<br>TC-033382 → TD-TC-033382.step1.purchase.json, TD-TC-033382.step2.timeout-reversal.json<br>TC-033383 → TD-TC-033383.step1.purchase.json, TD-TC-033383.step2.timeout-reversal.json<br>TC-033384 → TD-TC-033384.step1.purchase.json, TD-TC-033384.step2.timeout-reversal.json, TD-TC-033384.step3.timeout-reversal.json, TD-TC-033384.step4.timeout-reversal.json<br>TC-033385 → TD-TC-033385.step1.purchase.json, TD-TC-033385.step2.reversal.json, TD-TC-033385.step3.totals.json<br>TC-033395 → TD-TC-033395.step1.purchase.json, TD-TC-033395.step2.reversal.json<br>TC-033396 → TD-TC-033396.step1.purchase.json, TD-TC-033396.step2.timeout-reversal.json<br>TC-033397 → TD-TC-033397.step1.purchase.json, TD-TC-033397.step2.timeout-reversal.json, TD-TC-033397.step3.timeout-reversal.json<br>TC-033399 → TD-TC-033399.step1.purchase.json, TD-TC-033399.step2.timeout-reversal.json<br>TC-033400 → TD-TC-033400.step1.purchase.json, TD-TC-033400.step2.timeout-reversal.json<br>TC-033401 → TD-TC-033401.step1.purchase.json, TD-TC-033401.step2.timeout-reversal.json, TD-TC-033401.step3.timeout-reversal.json, TD-TC-033401.step4.timeout-reversal.json<br>TC-033402 → TD-TC-033402.step1.purchase.json, TD-TC-033402.step2.reversal.json, TD-TC-033402.step3.totals.json<br>TC-033412 → TD-TC-033412.step1.purchase.json, TD-TC-033412.step2.reversal.json<br>TC-033413 → TD-TC-033413.step1.purchase.json, TD-TC-033413.step2.timeout-reversal.json<br>TC-033414 → TD-TC-033414.step1.purchase.json, TD-TC-033414.step2.timeout-reversal.json, TD-TC-033414.step3.timeout-reversal.json<br>TC-033416 → TD-TC-033416.step1.purchase.json, TD-TC-033416.step2.timeout-reversal.json<br>TC-033417 → TD-TC-033417.step1.purchase.json, TD-TC-033417.step2.timeout-reversal.json<br>TC-033418 → TD-TC-033418.step1.purchase.json, TD-TC-033418.step2.timeout-reversal.json, TD-TC-033418.step3.timeout-reversal.json, TD-TC-033418.step4.timeout-reversal.json<br>TC-033419 → TD-TC-033419.step1.purchase.json, TD-TC-033419.step2.reversal.json, TD-TC-033419.step3.totals.json<br>TC-033429 → TD-TC-033429.step1.purchase.json, TD-TC-033429.step2.reversal.json<br>TC-033430 → TD-TC-033430.step1.purchase.json, TD-TC-033430.step2.timeout-reversal.json<br>TC-033431 → TD-TC-033431.step1.purchase.json, TD-TC-033431.step2.timeout-reversal.json, TD-TC-033431.step3.timeout-reversal.json<br>TC-033433 → TD-TC-033433.step1.purchase.json, TD-TC-033433.step2.timeout-reversal.json<br>TC-033434 → TD-TC-033434.step1.purchase.json, TD-TC-033434.step2.timeout-reversal.json<br>TC-033435 → TD-TC-033435.step1.purchase.json, TD-TC-033435.step2.timeout-reversal.json, TD-TC-033435.step3.timeout-reversal.json, TD-TC-033435.step4.timeout-reversal.json<br>TC-033436 → TD-TC-033436.step1.purchase.json, TD-TC-033436.step2.reversal.json, TD-TC-033436.step3.totals.json<br>TC-033439 → TD-TC-033439.step1.auth-only.json, TD-TC-033439.step2.cancellation.json<br>TC-033461 → TD-TC-033461.step1.auth-only.json, TD-TC-033461.step2.cancellation.json<br>TC-033463 → TD-TC-033463.step1.auth-only.json, TD-TC-033463.step2.completion.json, TD-TC-033463.step3.reversal.json<br>TC-033469 → TD-TC-033469.step1.auth-only.json, TD-TC-033469.step2.cancellation.json, TD-TC-033469.step3.cancellation.json<br>TC-033470 → TD-TC-033470.step1.auth-only.json, TD-TC-033470.step2.cancellation.json, TD-TC-033470.step3.totals.json<br>TC-033485 → TD-TC-033485.json<br>TC-033507 → TD-TC-033507.step1.auth-only.json, TD-TC-033507.step2.cancellation.json<br>TC-033509 → TD-TC-033509.step1.auth-only.json, TD-TC-033509.step2.completion.json, TD-TC-033509.step3.reversal.json<br>TC-033510 → TD-TC-033510.step1.auth-only.json, TD-TC-033510.step2.completion.json, TD-TC-033510.step3.timeout-reversal.json<br>TC-033515 → TD-TC-033515.step1.auth-only.json, TD-TC-033515.step2.cancellation.json, TD-TC-033515.step3.cancellation.json<br>TC-033516 → TD-TC-033516.step1.auth-only.json, TD-TC-033516.step2.cancellation.json, TD-TC-033516.step3.totals.json<br>TC-033545 → TD-TC-033545.step1.auth-only.json, TD-TC-033545.step2.cancellation.json<br>TC-033547 → TD-TC-033547.step1.auth-only.json, TD-TC-033547.step2.completion.json, TD-TC-033547.step3.reversal.json<br>TC-033548 → TD-TC-033548.step1.auth-only.json, TD-TC-033548.step2.completion.json, TD-TC-033548.step3.timeout-reversal.json<br>TC-033551 → TD-TC-033551.step1.auth-only.json, TD-TC-033551.step2.cancellation.json, TD-TC-033551.step3.cancellation.json<br>TC-033552 → TD-TC-033552.step1.auth-only.json, TD-TC-033552.step2.cancellation.json, TD-TC-033552.step3.totals.json<br>TC-033580 → TD-TC-033580.step1.auth-only.json, TD-TC-033580.step2.cancellation.json<br>TC-033582 → TD-TC-033582.step1.auth-only.json, TD-TC-033582.step2.completion.json, TD-TC-033582.step3.reversal.json<br>TC-033583 → TD-TC-033583.step1.auth-only.json, TD-TC-033583.step2.completion.json, TD-TC-033583.step3.timeout-reversal.json<br>TC-033586 → TD-TC-033586.step1.auth-only.json, TD-TC-033586.step2.cancellation.json, TD-TC-033586.step3.cancellation.json<br>TC-033587 → TD-TC-033587.step1.auth-only.json, TD-TC-033587.step2.cancellation.json, TD-TC-033587.step3.totals.json<br>TC-033615 → TD-TC-033615.step1.auth-only.json, TD-TC-033615.step2.cancellation.json<br>TC-033617 → TD-TC-033617.step1.auth-only.json, TD-TC-033617.step2.completion.json, TD-TC-033617.step3.reversal.json<br>TC-033618 → TD-TC-033618.step1.auth-only.json, TD-TC-033618.step2.completion.json, TD-TC-033618.step3.timeout-reversal.json<br>TC-033621 → TD-TC-033621.step1.auth-only.json, TD-TC-033621.step2.cancellation.json, TD-TC-033621.step3.cancellation.json<br>TC-033622 → TD-TC-033622.step1.auth-only.json, TD-TC-033622.step2.cancellation.json, TD-TC-033622.step3.totals.json<br>TC-033650 → TD-TC-033650.step1.auth-only.json, TD-TC-033650.step2.cancellation.json<br>TC-033652 → TD-TC-033652.step1.auth-only.json, TD-TC-033652.step2.completion.json, TD-TC-033652.step3.reversal.json<br>TC-033653 → TD-TC-033653.step1.auth-only.json, TD-TC-033653.step2.completion.json, TD-TC-033653.step3.timeout-reversal.json<br>TC-033656 → TD-TC-033656.step1.auth-only.json, TD-TC-033656.step2.cancellation.json, TD-TC-033656.step3.cancellation.json<br>TC-033657 → TD-TC-033657.step1.auth-only.json, TD-TC-033657.step2.cancellation.json, TD-TC-033657.step3.totals.json<br>TC-033666 → TD-TC-033666.step1.return.json, TD-TC-033666.step2.void-return.json<br>TC-033667 → TD-TC-033667.json<br>TC-033668 → TD-TC-033668.step1.return.json, TD-TC-033668.step2.void-return.json<br>TC-033669 → TD-TC-033669.step1.return.json, TD-TC-033669.step2.void-return.json<br>TC-033670 → TD-TC-033670.step1.return.json, TD-TC-033670.step2.void-return.json<br>TC-033671 → TD-TC-033671.step1.return.json, TD-TC-033671.step2.void-return.json, TD-TC-033671.step3.void-return.json<br>TC-033672 → TD-TC-033672.step1.return.json, TD-TC-033672.step2.void-return.json, TD-TC-033672.step3.totals.json<br>TC-033673 → TD-TC-033673.step1.return.json, TD-TC-033673.step2.totals.json<br>TC-033674 → TD-TC-033674.json<br>TC-033676 → TD-TC-033676.json<br>TC-033677 → TD-TC-033677.step1.return.json, TD-TC-033677.step2.void-return.json<br>TC-033678 → TD-TC-033678.step1.return.json, TD-TC-033678.step2.void-return.json<br>TC-033679 → TD-TC-033679.step1.return.json, TD-TC-033679.step2.void-return.json<br>TC-033680 → TD-TC-033680.step1.return.json, TD-TC-033680.step2.void-return.json, TD-TC-033680.step3.void-return.json<br>TC-033681 → TD-TC-033681.step1.return.json, TD-TC-033681.step2.void-return.json, TD-TC-033681.step3.totals.json<br>TC-033682 → TD-TC-033682.step1.return.json, TD-TC-033682.step2.totals.json<br>TC-033683 → TD-TC-033683.json<br>TC-033685 → TD-TC-033685.json<br>TC-033686 → TD-TC-033686.step1.return.json, TD-TC-033686.step2.void-return.json<br>TC-033687 → TD-TC-033687.step1.return.json, TD-TC-033687.step2.void-return.json<br>TC-033688 → TD-TC-033688.step1.return.json, TD-TC-033688.step2.void-return.json<br>TC-033689 → TD-TC-033689.step1.return.json, TD-TC-033689.step2.void-return.json, TD-TC-033689.step3.void-return.json<br>TC-033690 → TD-TC-033690.step1.return.json, TD-TC-033690.step2.void-return.json, TD-TC-033690.step3.totals.json<br>TC-033691 → TD-TC-033691.step1.return.json, TD-TC-033691.step2.totals.json<br>TC-033693 → TD-TC-033693.json<br>TC-033694 → TD-TC-033694.step1.return.json, TD-TC-033694.step2.void-return.json<br>TC-033695 → TD-TC-033695.step1.return.json, TD-TC-033695.step2.void-return.json<br>TC-033696 → TD-TC-033696.step1.return.json, TD-TC-033696.step2.void-return.json<br>TC-033697 → TD-TC-033697.step1.return.json, TD-TC-033697.step2.void-return.json, TD-TC-033697.step3.void-return.json<br>TC-033698 → TD-TC-033698.step1.return.json, TD-TC-033698.step2.void-return.json, TD-TC-033698.step3.totals.json<br>TC-033699 → TD-TC-033699.step1.return.json, TD-TC-033699.step2.totals.json<br>TC-033701 → TD-TC-033701.json<br>TC-033702 → TD-TC-033702.step1.return.json, TD-TC-033702.step2.void-return.json<br>TC-033703 → TD-TC-033703.step1.return.json, TD-TC-033703.step2.void-return.json<br>TC-033704 → TD-TC-033704.step1.return.json, TD-TC-033704.step2.void-return.json<br>TC-033705 → TD-TC-033705.step1.return.json, TD-TC-033705.step2.void-return.json, TD-TC-033705.step3.void-return.json<br>TC-033706 → TD-TC-033706.step1.return.json, TD-TC-033706.step2.void-return.json, TD-TC-033706.step3.totals.json<br>TC-033707 → TD-TC-033707.step1.return.json, TD-TC-033707.step2.totals.json<br>TC-033709 → TD-TC-033709.json<br>TC-033710 → TD-TC-033710.step1.return.json, TD-TC-033710.step2.void-return.json<br>TC-033711 → TD-TC-033711.step1.return.json, TD-TC-033711.step2.void-return.json<br>TC-033712 → TD-TC-033712.step1.return.json, TD-TC-033712.step2.void-return.json<br>TC-033713 → TD-TC-033713.step1.return.json, TD-TC-033713.step2.void-return.json, TD-TC-033713.step3.void-return.json<br>TC-033714 → TD-TC-033714.step1.return.json, TD-TC-033714.step2.void-return.json, TD-TC-033714.step3.totals.json<br>TC-033715 → TD-TC-033715.step1.return.json, TD-TC-033715.step2.totals.json<br>TC-033717 → TD-TC-033717.json<br>TC-033718 → TD-TC-033718.step1.balance-inquiry.json, TD-TC-033718.step2.totals.json<br>TC-033719 → TD-TC-033719.json<br>TC-033721 → TD-TC-033721.json<br>TC-033722 → TD-TC-033722.step1.balance-inquiry.json, TD-TC-033722.step2.totals.json<br>TC-033723 → TD-TC-033723.json<br>TC-033725 → TD-TC-033725.json<br>TC-033726 → TD-TC-033726.step1.balance-inquiry.json, TD-TC-033726.step2.totals.json<br>TC-033728 → TD-TC-033728.json<br>TC-033729 → TD-TC-033729.step1.balance-inquiry.json, TD-TC-033729.step2.totals.json<br>TC-033731 → TD-TC-033731.json<br>TC-033732 → TD-TC-033732.step1.balance-inquiry.json, TD-TC-033732.step2.totals.json<br>TC-033734 → TD-TC-033734.json<br>TC-033735 → TD-TC-033735.step1.balance-inquiry.json, TD-TC-033735.step2.totals.json<br>TC-033750 → TD-TC-033750.step1.purchase.json, TD-TC-033750.step2.reversal.json, TD-TC-033750.step3.reversal.json<br>TC-033752 → TD-TC-033752.step1.purchase.json, TD-TC-033752.step2.reversal.json, TD-TC-033752.step3.reversal.json<br>TC-033754 → TD-TC-033754.step1.purchase.json, TD-TC-033754.step2.reversal.json, TD-TC-033754.step3.reversal.json<br>TC-033756 → TD-TC-033756.step1.purchase.json, TD-TC-033756.step2.reversal.json, TD-TC-033756.step3.reversal.json<br>TC-033758 → TD-TC-033758.step1.purchase.json, TD-TC-033758.step2.reversal.json, TD-TC-033758.step3.reversal.json<br>TC-033760 → TD-TC-033760.step1.purchase.json, TD-TC-033760.step2.reversal.json, TD-TC-033760.step3.reversal.json<br>TC-033775 → TD-TC-033775.json<br>TC-033776 → TD-TC-033776.json<br>TC-033777 → TD-TC-033777.json<br>TC-033778 → TD-TC-033778.json<br>TC-033779 → TD-TC-033779.json<br>TC-033780 → TD-TC-033780.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-033464.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/interlink_debit/Interlink_Debit_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033334** (BR54_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-033334.step1.purchase.json`, `TD-TC-033334.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-033334.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5533033734017516`**<br>• **Card Discretionary Block Data** = **`32122012849840016810`**<br>• **Encrypted PIN Block Data** = **`40F0C1C48FA77AEB8BE221573E1AA513B4E2`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`333341`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`049`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-033334.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5533033734017516`**<br>• **Card Discretionary Block Data** = **`3212`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`333341`**<br>• **Approval Number** = **`2GR4IS`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 1](<../../../../30_11_11_full_run/interlink_debit/test_cases/test_cases.jsonl#L1>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**32 TCs** (Main)<br>TC-033442 → TD-TC-033442.json<br>TC-033449 → TD-TC-033449.json<br>TC-033450 → TD-TC-033450.json<br>TC-033460 → TD-TC-033460.json<br>TC-033487 → TD-TC-033487.json<br>TC-033494 → TD-TC-033494.json<br>TC-033495 → TD-TC-033495.json<br>TC-033505 → TD-TC-033505.json<br>TC-033526 → TD-TC-033526.json<br>TC-033534 → TD-TC-033534.json<br>TC-033544 → TD-TC-033544.json<br>TC-033561 → TD-TC-033561.json<br>TC-033569 → TD-TC-033569.json<br>TC-033579 → TD-TC-033579.json<br>TC-033596 → TD-TC-033596.json<br>TC-033604 → TD-TC-033604.json<br>TC-033614 → TD-TC-033614.json<br>TC-033631 → TD-TC-033631.json<br>TC-033639 → TD-TC-033639.json<br>TC-033649 → TD-TC-033649.json<br>TC-033787 → TD-TC-033787.json<br>TC-033789 → TD-TC-033789.json<br>TC-033790 → TD-TC-033790.json<br>TC-033791 → TD-TC-033791.json<br>TC-033792 → TD-TC-033792.json<br>TC-033794 → TD-TC-033794.json<br>TC-033795 → TD-TC-033795.json<br>TC-033796 → TD-TC-033796.json<br>TC-033797 → TD-TC-033797.json<br>TC-033798 → TD-TC-033798.json<br>TC-033801 → TD-TC-033801.json<br>TC-033802 → TD-TC-033802.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/interlink_debit/Interlink_Debit_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033442** (BR54_TS7_TC5)<br>**Name:** *"BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Authorization Only sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-033442.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5567892405781158`**<br>• **Card Discretionary Block Data** = **`31082010692872681710`**<br>• **Encrypted PIN Block Data** = **`200F69ECFF6695B7583F38F073284075940A`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`334421`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 103](<../../../../30_11_11_full_run/interlink_debit/test_cases/test_cases.jsonl#L103>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-033803 → TD-TC-033803.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/interlink_debit/Interlink_Debit_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033803** (BR54_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-033803.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5565759795305298`**<br>• **Card Discretionary Block Data** = **`27022011014678163510`**<br>• **Encrypted PIN Block Data** = **`8AB5B34B68BA9C40C6E79AF3B3B3D2D2D31A`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`338031`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 413](<../../../../30_11_11_full_run/interlink_debit/test_cases/test_cases.jsonl#L413>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**Main**<br>`TC-033464`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C6 (30-11): opened the test case record of TC-033464: response_code tier INFER, value null, acceptable_values ['0','2'], note 'the spec names no single code for this transaction'. Several acceptable codes without a stated host setup (precedent).<br><br>**Action:** one BUYPASS-confirmed Response Code<br><br>**Recorded review:** `134c2b81`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/interlink_debit/Interlink_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033464** (BR54_TS7_TC27)<br>**Name:** *"BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved"*<br>**Goal:** Valid flow: Authorization Only → Purchase/Capture → Time-out Reversal<br>**File:** `TD-TC-033464.step1.auth-only.json`, `TD-TC-033464.step2.completion.json`, `TD-TC-033464.step3.timeout-reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `value null; acceptable_values 0, 2 (tier INFER)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened the test case record of TC-033464: response_code tier INFER, value null, acceptable_values ['0','2'], note 'the spec names no single code for this transaction'. Several acceptable codes without a stated host setup (precedent). ⚠️<br><br>**Step 4: Action.** one BUYPASS-confirmed Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**Main**<br>`TC-033464`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C7 (30-11): opened both first legs of TC-033464: the EMV contact Authorization Only (Table 005 = 051) carries the EMV segment, the completion carries the Approval Number and no chip data; no rule in the worklist decides this point.<br><br>**Action:** BUYPASS-confirmed chip-data requirement for an EMV completion<br><br>**Recorded review:** `734cd708`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/interlink_debit/Interlink_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033464** (BR54_TS7_TC27)<br>**Name:** *"BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved"*<br>**Goal:** Valid flow: Authorization Only → Purchase/Capture → Time-out Reversal<br>**File:** `TD-TC-033464.step1.auth-only.json`, `TD-TC-033464.step2.completion.json`, `TD-TC-033464.step3.timeout-reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `step 2 completion → Segment 130`<br><br>**Step 2: What the test data sends / setup.** `(absent); step 1 EMV Authorization Only carries chip data` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened both first legs of TC-033464: the EMV contact Authorization Only (Table 005 = 051) carries the EMV segment, the completion carries the Approval Number and no chip data; no rule in the worklist decides this point. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed chip-data requirement for an EMV completion

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**Main**<br>`TC-033471`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C8 (30-11): opened the three legs of TC-033471: the totals send only a DB bucket. The rule excludes AO from the grand total but does not settle whether an AO bucket remains after the authorization is completed.<br><br>**Action:** BUYPASS to confirm AO bucket treatment after the completion<br><br>**Recorded review:** `86751200`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-053<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/interlink_debit/Interlink_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033471** (BR54_TS7_TC34)<br>**Name:** *"BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-033471.step1.auth-only.json`, `TD-TC-033471.step2.completion.json`, `TD-TC-033471.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `step 3 Segment 105 → AO bucket`<br><br>**Step 2: What the test data sends / setup.** `only the DB bucket (count 00001)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened the three legs of TC-033471: the totals send only a DB bucket. The rule excludes AO from the grand total but does not settle whether an AO bucket remains after the authorization is completed. ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm AO bucket treatment after the completion

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**Main**<br>`TC-033673`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C9 (30-11): opened both legs of TC-033673: a 1500 Merchandise Return gives +count/-amount, i.e. a negative net; ATL105 defines no sign for the totals amounts, so the expected value cannot be set from the rule.<br><br>**Action:** BUYPASS-confirmed encoding of a negative net amount<br><br>**Recorded review:** `94b2d736`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/interlink_debit/Interlink_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033673** (BR54_TS13_TC10)<br>**Name:** *"BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-033673.step1.return.json`, `TD-TC-033673.step2.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `step 2 Segment 105 → totals`<br><br>**Step 2: What the test data sends / setup.** `DB count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened both legs of TC-033673: a 1500 Merchandise Return gives +count/-amount, i.e. a negative net; ATL105 defines no sign for the totals amounts, so the expected value cannot be set from the rule. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed encoding of a negative net amount

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**32 TCs** (Main)<br>TC-033337 → TD-TC-033337.step1.purchase.json, TD-TC-033337.step2.reversal.json<br>TC-033340 → TD-TC-033340.step1.purchase.json, TD-TC-033340.step2.timeout-reversal.json<br>TC-033355 → TD-TC-033355.step1.purchase.json, TD-TC-033355.step2.reversal.json<br>TC-033358 → TD-TC-033358.step1.purchase.json, TD-TC-033358.step2.timeout-reversal.json<br>TC-033373 → TD-TC-033373.step1.purchase.json, TD-TC-033373.step2.reversal.json<br>TC-033376 → TD-TC-033376.step1.purchase.json, TD-TC-033376.step2.timeout-reversal.json<br>TC-033390 → TD-TC-033390.step1.purchase.json, TD-TC-033390.step2.reversal.json<br>TC-033393 → TD-TC-033393.step1.purchase.json, TD-TC-033393.step2.timeout-reversal.json<br>TC-033407 → TD-TC-033407.step1.purchase.json, TD-TC-033407.step2.reversal.json<br>TC-033410 → TD-TC-033410.step1.purchase.json, TD-TC-033410.step2.timeout-reversal.json<br>TC-033424 → TD-TC-033424.step1.purchase.json, TD-TC-033424.step2.reversal.json<br>TC-033427 → TD-TC-033427.step1.purchase.json, TD-TC-033427.step2.timeout-reversal.json<br>TC-033457 → TD-TC-033457.step1.auth-only.json, TD-TC-033457.step2.cancellation.json<br>TC-033459 → TD-TC-033459.step1.auth-only.json, TD-TC-033459.step2.completion.json<br>TC-033502 → TD-TC-033502.step1.auth-only.json, TD-TC-033502.step2.cancellation.json<br>TC-033504 → TD-TC-033504.step1.auth-only.json, TD-TC-033504.step2.completion.json<br>TC-033541 → TD-TC-033541.step1.auth-only.json, TD-TC-033541.step2.cancellation.json<br>TC-033543 → TD-TC-033543.step1.auth-only.json, TD-TC-033543.step2.completion.json<br>TC-033576 → TD-TC-033576.step1.auth-only.json, TD-TC-033576.step2.cancellation.json<br>TC-033578 → TD-TC-033578.step1.auth-only.json, TD-TC-033578.step2.completion.json<br>TC-033611 → TD-TC-033611.step1.auth-only.json, TD-TC-033611.step2.cancellation.json<br>TC-033613 → TD-TC-033613.step1.auth-only.json, TD-TC-033613.step2.completion.json<br>TC-033646 → TD-TC-033646.step1.auth-only.json, TD-TC-033646.step2.cancellation.json<br>TC-033648 → TD-TC-033648.step1.auth-only.json, TD-TC-033648.step2.completion.json<br>TC-033669 → TD-TC-033669.step1.return.json, TD-TC-033669.step2.void-return.json<br>TC-033678 → TD-TC-033678.step1.return.json, TD-TC-033678.step2.void-return.json<br>TC-033687 → TD-TC-033687.step1.return.json, TD-TC-033687.step2.void-return.json<br>TC-033695 → TD-TC-033695.step1.return.json, TD-TC-033695.step2.void-return.json<br>TC-033703 → TD-TC-033703.step1.return.json, TD-TC-033703.step2.void-return.json<br>TC-033711 → TD-TC-033711.step1.return.json, TD-TC-033711.step2.void-return.json<br>TC-033795 → TD-TC-033795.json<br>TC-033796 → TD-TC-033796.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/interlink_debit/Interlink_Debit_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033337** (BR54_TS1_TC6)<br>**Name:** *"BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-033337.step1.purchase.json`, `TD-TC-033337.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `TD-TC-033337.step2.reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-033484`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C3 (30-11): opened TC-033484 (Transaction Type C). The finding cites the credit list (Section 10.1.2, PDF p.81); the Section 10.2.2 debit list (ATL105 2026-3 PDF p.95, via spec-find) has no Mail/Phone Reversal, so the test's premise is in ATL105.<br><br>**Conclusion:** premise backed by the Interlink Debit supported-transaction list<br><br>**Recorded review:** `2b557a08`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/interlink_debit/Interlink_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033484** (BR54_TS7_TC46)<br>**Name:** *"BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Interlink Debit card (transaction not supported) → declined<br>**File:** `TD-TC-033484.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `test_objective / Segment 100 Transaction Type C`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal declared not supported (expected Response Code 1)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): opened TC-033484 (Transaction Type C). The finding cites the credit list (Section 10.1.2, PDF p.81); the Section 10.2.2 debit list (ATL105 2026-3 PDF p.95, via spec-find) has no Mail/Phone Reversal, so the test's premise is in ATL105.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** premise backed by the Interlink Debit supported-transaction list

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-033793`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C5 (30-11): opened TD-TC-033793.json: the N-C7 objective is 'required segment 100 Standard Message Data Segment omitted' and only Segments 111/130 are sent, so there is no generated different terminal (precedent).<br><br>**Conclusion:** no 'different terminal' in this test<br><br>**Recorded review:** `b2da0a7e`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/interlink_debit/Interlink_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033793** (BR54_TS2_TC1)<br>**Name:** *"BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture required Standard Message Data Segment omitted → declined"*<br>**Goal:** required segment 100 Standard Message Data Segment omitted<br>**File:** `TD-TC-033793.json`, status `ready`<br><br>**Step 1: What the TC carries.** `Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `Segment 100 deliberately omitted (None)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TD-TC-033793.json: the N-C7 objective is 'required segment 100 Standard Message Data Segment omitted' and only Segments 111/130 are sent, so there is no generated different terminal (precedent).<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** no 'different terminal' in this test

</td>
</tr>
</tbody>
</table>
