# Run Set 30-11-2026: Defect Sheet (ECA/ TeleCheck Service Check, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/eca_telecheck_service_check/test_cases/test_cases.jsonl>) (178 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/eca_telecheck_service_check/test_data>) (186 files)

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

**Main:** `atl105-full-generated-afcbdad2d0`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `eca_telecheck_service_check:main:20261201-153654-dcc97b` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** FAIL 177 · REVIEW 1

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [ECA__TeleCheck_Service_Check_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Demo_Sheet.md>) · easy-read: [ECA__TeleCheck_Service_Check_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Sheet_Easy_Read.md>)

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

1-6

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

7-10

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

11-33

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

34-37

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

§ Main: all 10 finalized easy-read defect cards

</td>
<td align="left" valign="top">

1-10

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (23 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

11-33

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (4 results)

</td>
<td align="left" valign="top">

34-37

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

9 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 2 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `eca_telecheck_service_check@20261201-153654-dcc97b`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**6 TCs** (Main)<br>TC-016676 → TD-TC-016676.json<br>TC-016678 → TD-TC-016678.json<br>TC-016681 → TD-TC-016681.json<br>TC-016807 → TD-TC-016807.json<br>TC-016808 → TD-TC-016808.json<br>TC-016812 → TD-TC-016812.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The file is not a Financial Transaction Request (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**The file is not a Financial Transaction Request (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** The test data root must be 'Financial Transaction Request' or 'EMV Financial Transaction Request'.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-016671.<br><br>**Fix:** Regenerate the test data file.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.164** (printed 11-4), Section 11.1 Financial Transactions (Data Section No. 1): "All Financial Transaction Requests contain Element Nos. 55 and 63." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=164>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016676** (BR13_TS3_TC22)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Void of a Merchandise Return (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Void of a Merchandise Return sent on a BUYPASS ATL105 ECA/ TeleCheck Service Check card (transaction not supported) → declined<br>**File:** `TD-TC-016676.json`, status `pending_sme`<br><br>**Step 1: Message type.** `ECA/TeleCheck Service Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 110, 111, 113). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `U` + `041`<br>• **Account Number** = **`5564735121389744`**<br>• **Card Discretionary Block Data** = **`3101`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`166761`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Check Data Segment (Segment 110), Length `112`.**<br>• **MICR Data** = **`0MP4WR7AXFW6…`** (50 characters)<br>• **Check Type** = **`P`**<br>• **Customer Phone Number** = **`6626119054`**<br>• **Customer Last Name** = **`CVP8RTLGL4H68HG5M0CFW6ZW`**<br>• **Check Issue Date** = **`06152025`**<br>• **Alternate MICRIND** = **`Y`**<br><br>**Step 4: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 5: ECA/ TeleCheck Data Segment Format ® (Segment 113), Length `051`.**<br>• **ECA Tele Check Clerk ID** = **`1`**<br>• **ECA Tele Check Phone Number** = **`3467671238`**<br>• **Merchant Trace ID** = **`UHM9C3P2RXEKAUFTQS8GQV5FE`**<br><br>**The question.** The test data root must be 'Financial Transaction Request' or 'EMV Financial Transaction Request'. ⚠️<br>• **Actual** = `ECA/TeleCheck Service Transaction Request` ⚠️<br>• **Expected** = Regenerate the test data file.<br><br>**Corrected version.** Regenerate the test data file.<br><br>**Check by hand:** TD-TC-016676.json

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**4 TCs** (Main)<br>TC-016809 → TD-TC-016809.json<br>TC-016810 → TD-TC-016810.json<br>TC-016811 → TD-TC-016811.json<br>TC-016816 → TD-TC-016816.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0041' has Card Type '041', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016809** (BR13_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field EMV Chip Data Length omitted → declined"*<br>**Goal:** Required field EMV Chip Data Length omitted<br>**File:** `TD-TC-016809.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041` ⚠️<br>• **Account Number** = **`5533501130721345`**<br>• **Card Discretionary Block Data** = **`32122019066819964710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`168091`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0201`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0041' has Card Type '041', not 020 (Credit). ⚠️<br>• **Actual** = `0041` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-016809.json line 10](<../../../../30_11_11_full_run/eca_telecheck_service_check/test_data/TD-TC-016809.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**5 TCs** (Main)<br>TC-016697 → TD-TC-016697.step1.purchase.json, TD-TC-016697.step2.totals.json<br>TC-016718 → TD-TC-016718.step1.purchase.json, TD-TC-016718.step2.totals.json<br>TC-016738 → TD-TC-016738.step1.purchase.json, TD-TC-016738.step2.totals.json<br>TC-016757 → TD-TC-016757.step1.purchase.json, TD-TC-016757.step2.totals.json<br>TC-016778 → TD-TC-016778.step1.purchase.json, TD-TC-016778.step2.totals.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>**What the checker reports:** Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $0.00: count +1, amount +$0.00. Card Type Total Amount should be 00000000 ($0.00), the file has 00001500; Grand Total should be 00000000, the file has 00001500.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-016665.<br><br>**Fix:** Count 00001, amount 00000000, grand total 00000000<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016697** (BR13_TS4_TC12)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-016697.step1.purchase.json`, `TD-TC-016697.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-016697.step1.purchase.json`**<br>`ECA/TeleCheck Service Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 110, 111, 113). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5560931173060051`**<br>• **Card Discretionary Block Data** = **`27072017178246418310`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`166971`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Check Data Segment (Segment 110)**, Length **`112`**<br>• **MICR Data** = **`NH2C6N9YHJYY…`** (50 characters)<br>• **Check Type** = **`P`**<br>• **Customer Phone Number** = **`0281402566`**<br>• **Customer Last Name** = **`7LTXFFAZQ6BYJ455YIQS1V70`**<br>• **Check Issue Date** = **`06152025`**<br>• **Alternate MICRIND** = **`Y`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`911`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• **ECA/ TeleCheck Data Segment Format ® (Segment 113)**, Length **`051`**<br>• **ECA Tele Check Clerk ID** = **`1`**<br>• **ECA Tele Check Phone Number** = **`0550179824`**<br>• **Merchant Trace ID** = **`QTHKCADJL4FCGRW9N95X7C0S9`**<br><br>**Step 2 file: `TD-TC-016697.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`OAIU8UAG`**<br>• **Software Version** = **`SMU1CVDG`**<br>• **Firmware Version** = **`98G8ALBP`**<br>• **Sequence Number** = **`166972`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`** ⚠️<br>• **Card Label** = **`CK  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`** ⚠️<br><br>**The question.** Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $0.00: count +1, amount +$0.00. Card Type Total Amount should be 00000000 ($0.00), the file has 00001500; Grand Total should be 00000000, the file has 00001500. ⚠️<br>• **Actual** = `count 00001, amount 00001500, grand total 00001500` ⚠️<br>• **Expected** = Count 00001, amount 00000000, grand total 00000000<br><br>**Corrected version.** Count 00001, amount 00000000, grand total 00000000<br><br>**Check by hand:** step 2, [TD-TC-016697.step2.totals.json line 5](<../../../../30_11_11_full_run/eca_telecheck_service_check/test_data/TD-TC-016697.step2.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**113 TCs** (Main)<br>TC-016651 → TD-TC-016651.json<br>TC-016653 → TD-TC-016653.json<br>TC-016654 → TD-TC-016654.json<br>TC-016655 → TD-TC-016655.json<br>TC-016656 → TD-TC-016656.json<br>TC-016657 → TD-TC-016657.json<br>TC-016659 → TD-TC-016659.json<br>TC-016660 → TD-TC-016660.json<br>TC-016661 → TD-TC-016661.json<br>TC-016662 → TD-TC-016662.json<br>TC-016663 → TD-TC-016663.json<br>TC-016665 → TD-TC-016665.step1.purchase.json, TD-TC-016665.step2.totals.json<br>TC-016666 → TD-TC-016666.json<br>TC-016667 → TD-TC-016667.json<br>TC-016668 → TD-TC-016668.json<br>TC-016672 → TD-TC-016672.json<br>TC-016673 → TD-TC-016673.json<br>TC-016674 → TD-TC-016674.json<br>TC-016675 → TD-TC-016675.json<br>TC-016677 → TD-TC-016677.json<br>TC-016679 → TD-TC-016679.json<br>TC-016680 → TD-TC-016680.json<br>TC-016682 → TD-TC-016682.json<br>TC-016683 → TD-TC-016683.json<br>TC-016685 → TD-TC-016685.json<br>TC-016686 → TD-TC-016686.json<br>TC-016687 → TD-TC-016687.json<br>TC-016688 → TD-TC-016688.json<br>TC-016689 → TD-TC-016689.json<br>TC-016691 → TD-TC-016691.json<br>TC-016692 → TD-TC-016692.json<br>TC-016693 → TD-TC-016693.json<br>TC-016694 → TD-TC-016694.json<br>TC-016695 → TD-TC-016695.json<br>TC-016697 → TD-TC-016697.step1.purchase.json, TD-TC-016697.step2.totals.json<br>TC-016698 → TD-TC-016698.json<br>TC-016699 → TD-TC-016699.json<br>TC-016700 → TD-TC-016700.json<br>TC-016703 → TD-TC-016703.json<br>TC-016705 → TD-TC-016705.json<br>TC-016706 → TD-TC-016706.json<br>TC-016707 → TD-TC-016707.json<br>TC-016708 → TD-TC-016708.json<br>TC-016709 → TD-TC-016709.json<br>TC-016711 → TD-TC-016711.json<br>TC-016712 → TD-TC-016712.json<br>TC-016713 → TD-TC-016713.json<br>TC-016714 → TD-TC-016714.json<br>TC-016716 → TD-TC-016716.json<br>TC-016718 → TD-TC-016718.step1.purchase.json, TD-TC-016718.step2.totals.json<br>TC-016719 → TD-TC-016719.json<br>TC-016720 → TD-TC-016720.json<br>TC-016721 → TD-TC-016721.json<br>TC-016724 → TD-TC-016724.json<br>TC-016726 → TD-TC-016726.json<br>TC-016727 → TD-TC-016727.json<br>TC-016728 → TD-TC-016728.json<br>TC-016729 → TD-TC-016729.json<br>TC-016730 → TD-TC-016730.json<br>TC-016732 → TD-TC-016732.json<br>TC-016733 → TD-TC-016733.json<br>TC-016734 → TD-TC-016734.json<br>TC-016735 → TD-TC-016735.json<br>TC-016736 → TD-TC-016736.json<br>TC-016738 → TD-TC-016738.step1.purchase.json, TD-TC-016738.step2.totals.json<br>TC-016739 → TD-TC-016739.json<br>TC-016740 → TD-TC-016740.json<br>TC-016741 → TD-TC-016741.json<br>TC-016744 → TD-TC-016744.json<br>TC-016746 → TD-TC-016746.json<br>TC-016747 → TD-TC-016747.json<br>TC-016748 → TD-TC-016748.json<br>TC-016749 → TD-TC-016749.json<br>TC-016750 → TD-TC-016750.json<br>TC-016752 → TD-TC-016752.json<br>TC-016753 → TD-TC-016753.json<br>TC-016754 → TD-TC-016754.json<br>TC-016755 → TD-TC-016755.json<br>TC-016756 → TD-TC-016756.json<br>TC-016757 → TD-TC-016757.step1.purchase.json, TD-TC-016757.step2.totals.json<br>TC-016758 → TD-TC-016758.json<br>TC-016759 → TD-TC-016759.json<br>TC-016763 → TD-TC-016763.json<br>TC-016764 → TD-TC-016764.json<br>TC-016766 → TD-TC-016766.json<br>TC-016767 → TD-TC-016767.json<br>TC-016768 → TD-TC-016768.json<br>TC-016769 → TD-TC-016769.json<br>TC-016770 → TD-TC-016770.json<br>TC-016772 → TD-TC-016772.json<br>TC-016773 → TD-TC-016773.json<br>TC-016774 → TD-TC-016774.json<br>TC-016775 → TD-TC-016775.json<br>TC-016776 → TD-TC-016776.json<br>TC-016778 → TD-TC-016778.step1.purchase.json, TD-TC-016778.step2.totals.json<br>TC-016779 → TD-TC-016779.json<br>TC-016780 → TD-TC-016780.json<br>TC-016781 → TD-TC-016781.json<br>TC-016786 → TD-TC-016786.json<br>TC-016787 → TD-TC-016787.json<br>TC-016788 → TD-TC-016788.json<br>TC-016789 → TD-TC-016789.json<br>TC-016790 → TD-TC-016790.json<br>TC-016795 → TD-TC-016795.json<br>TC-016796 → TD-TC-016796.json<br>TC-016797 → TD-TC-016797.json<br>TC-016798 → TD-TC-016798.json<br>TC-016799 → TD-TC-016799.json<br>TC-016802 → TD-TC-016802.json<br>TC-016803 → TD-TC-016803.json<br>TC-016804 → TD-TC-016804.json<br>TC-016805 → TD-TC-016805.json<br>TC-016806 → TD-TC-016806.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The file is not a Financial Transaction Request (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**The file is not a Financial Transaction Request (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** The test data root must be 'Financial Transaction Request' or 'EMV Financial Transaction Request'.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Regenerate the test data file.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.164** (printed 11-4), Section 11.1 Financial Transactions (Data Section No. 1): "All Financial Transaction Requests contain Element Nos. 55 and 63." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=164>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016651** (BR13_TS3_TC2)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-016651.json`, status `pending_sme`<br><br>**Step 1: Message type.** `ECA/TeleCheck Service Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 110, 111, 113). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5568780988382206`**<br>• **Card Discretionary Block Data** = **`27031011607560218810`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`166511`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Check Data Segment (Segment 110), Length `112`.**<br>• **MICR Data** = **`0MP4WR7AXFW6…`** (50 characters)<br>• **Check Type** = **`P`**<br>• **Customer Phone Number** = **`6626119054`**<br>• **Customer Last Name** = **`CVP8RTLGL4H68HG5M0CFW6ZW`**<br>• **Check Issue Date** = **`06152025`**<br>• **Alternate MICRIND** = **`Y`**<br><br>**Step 4: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 5: ECA/ TeleCheck Data Segment Format ® (Segment 113), Length `051`.**<br>• **ECA Tele Check Clerk ID** = **`1`**<br>• **ECA Tele Check Phone Number** = **`3467671238`**<br>• **Merchant Trace ID** = **`UHM9C3P2RXEKAUFTQS8GQV5FE`**<br><br>**The question.** The test data root must be 'Financial Transaction Request' or 'EMV Financial Transaction Request'. ⚠️<br>• **Actual** = `ECA/TeleCheck Service Transaction Request` ⚠️<br>• **Expected** = Regenerate the test data file.<br><br>**Corrected version.** Regenerate the test data file.<br><br>**Check by hand:** TD-TC-016651.json

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**52 TCs** (Main)<br>TC-016605 → TD-TC-016605.json<br>TC-016606 → TD-TC-016606.json<br>TC-016607 → TD-TC-016607.json<br>TC-016608 → TD-TC-016608.json<br>TC-016609 → TD-TC-016609.json<br>TC-016610 → TD-TC-016610.json<br>TC-016611 → TD-TC-016611.json<br>TC-016612 → TD-TC-016612.json<br>TC-016613 → TD-TC-016613.json<br>TC-016614 → TD-TC-016614.json<br>TC-016615 → TD-TC-016615.json<br>TC-016616 → TD-TC-016616.json<br>TC-016617 → TD-TC-016617.json<br>TC-016618 → TD-TC-016618.json<br>TC-016619 → TD-TC-016619.step1.purchase.json, TD-TC-016619.step2.totals.json<br>TC-016620 → TD-TC-016620.json<br>TC-016621 → TD-TC-016621.json<br>TC-016622 → TD-TC-016622.json<br>TC-016623 → TD-TC-016623.json<br>TC-016624 → TD-TC-016624.json<br>TC-016625 → TD-TC-016625.json<br>TC-016627 → TD-TC-016627.json<br>TC-016628 → TD-TC-016628.json<br>TC-016629 → TD-TC-016629.json<br>TC-016630 → TD-TC-016630.json<br>TC-016631 → TD-TC-016631.json<br>TC-016632 → TD-TC-016632.json<br>TC-016633 → TD-TC-016633.json<br>TC-016634 → TD-TC-016634.json<br>TC-016635 → TD-TC-016635.json<br>TC-016636 → TD-TC-016636.json<br>TC-016637 → TD-TC-016637.json<br>TC-016638 → TD-TC-016638.json<br>TC-016639 → TD-TC-016639.json<br>TC-016640 → TD-TC-016640.json<br>TC-016641 → TD-TC-016641.json<br>TC-016642 → TD-TC-016642.json<br>TC-016643 → TD-TC-016643.json<br>TC-016644 → TD-TC-016644.step1.purchase.json, TD-TC-016644.step2.totals.json<br>TC-016645 → TD-TC-016645.json<br>TC-016646 → TD-TC-016646.json<br>TC-016647 → TD-TC-016647.json<br>TC-016648 → TD-TC-016648.json<br>TC-016650 → TD-TC-016650.json<br>TC-016784 → TD-TC-016784.json<br>TC-016785 → TD-TC-016785.json<br>TC-016791 → TD-TC-016791.json<br>TC-016792 → TD-TC-016792.json<br>TC-016793 → TD-TC-016793.json<br>TC-016794 → TD-TC-016794.json<br>TC-016800 → TD-TC-016800.json<br>TC-016801 → TD-TC-016801.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0041' has Card Type '041', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-016604.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016605** (BR13_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-016605.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041` ⚠️<br>• **Account Number** = **`5560964278540875`**<br>• **Card Discretionary Block Data** = **`27092015127333912110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`166051`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0041' has Card Type '041', not 020 (Credit). ⚠️<br>• **Actual** = `0041` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-016605.json line 10](<../../../../30_11_11_full_run/eca_telecheck_service_check/test_data/TD-TC-016605.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-016619 → TD-TC-016619.step1.purchase.json, TD-TC-016619.step2.totals.json<br>TC-016644 → TD-TC-016644.step1.purchase.json, TD-TC-016644.step2.totals.json<br>TC-016665 → TD-TC-016665.step1.purchase.json, TD-TC-016665.step2.totals.json<br>TC-016697 → TD-TC-016697.step1.purchase.json, TD-TC-016697.step2.totals.json<br>TC-016718 → TD-TC-016718.step1.purchase.json, TD-TC-016718.step2.totals.json<br>TC-016738 → TD-TC-016738.step1.purchase.json, TD-TC-016738.step2.totals.json<br>TC-016757 → TD-TC-016757.step1.purchase.json, TD-TC-016757.step2.totals.json<br>TC-016778 → TD-TC-016778.step1.purchase.json, TD-TC-016778.step2.totals.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** 'CK  ' is not the CC bucket of a MasterCard Credit card.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.365** (printed 13-32), Element 13 Card Label (Chapter 13): "Fixed length of four alphanumeric characters; left-aligned and space-filled" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=60>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016619** (BR13_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-016619.step1.purchase.json`, `TD-TC-016619.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-016619.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5533370431121476`**<br>• **Card Discretionary Block Data** = **`31122011016353045410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`166191`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-016619.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`L692CVBG`**<br>• **Software Version** = **`J6EXQRGV`**<br>• **Firmware Version** = **`M3JMLVG0`**<br>• **Sequence Number** = **`166192`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`CK  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'CK  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `CK  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-016619.step2.totals.json line 20](<../../../../30_11_11_full_run/eca_telecheck_service_check/test_data/TD-TC-016619.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**3 TCs** (Main)<br>TC-016807 → TD-TC-016807.json<br>TC-016808 → TD-TC-016808.json<br>TC-016812 → TD-TC-016812.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Negative tests whose premise is not in ATL105 - the expected decline is not justified)<br>`C-02`

</td>
<td align="left" valign="top">

**Negative tests whose premise is not in ATL105 - the expected decline is not justified.**<br><br>**What the checker reports:** PDF p.177 (printed 11-14) mentions the segment but does not make it required. The test case's own citation for p.177 (spec_basis, ATL105) reads "Data Section No. 3 The ECA/ TeleCheck Service Transaction Request contains the following segments in Field Nos. 4-6." - it says nothing about Check Data Segment. Section 11.1 lists Segment 110 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-016678.<br><br>**Fix:** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "All Financial Transaction Requests contain none, one, or more of the following data segments in Field Nos. 4–9." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016807** (BR13_TS3_TC1)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture Check Data Segment omitted where requires it → declined"*<br>**Goal:** Check Data Segment (segment 110) omitted where p.177 requires it<br>**File:** `TD-TC-016807.json`, status `pending_sme`<br><br>**Step 1: Message type.** `ECA/TeleCheck Service Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 113). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5564287423996412`**<br>• **Card Discretionary Block Data** = **`28081018203229320810`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`168071`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 4: ECA/ TeleCheck Data Segment Format ® (Segment 113), Length `051`.**<br>• **ECA Tele Check Clerk ID** = **`1`**<br>• **ECA Tele Check Phone Number** = **`3467671238`**<br>• **Merchant Trace ID** = **`UHM9C3P2RXEKAUFTQS8GQV5FE`**<br><br>**The question.** PDF p.177 (printed 11-14) mentions the segment but does not make it required. The test case's own citation for p.177 (spec_basis, ATL105) reads "Data Section No. 3 The ECA/ TeleCheck Service Transaction Request contains the following segments in Field Nos. 4-6." - it says nothing about Check Data Segment. Section 11.1 lists Segment 110 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. ⚠️<br>• **Actual** = `test_objective` = `Check Data Segment (segment 110) omitted where p.177 requires it`; expected Response Code `1`; `spec_basis[0]` = p.177: "Data Section No. 3 The ECA/ TeleCheck Service Transaction Request contains the following segments in Field Nos. 4-6." ⚠️<br>• **Expected** = Remove the test or rewrite it around a rule ATL105 states.<br><br>**Corrected version.** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 171](<../../../../30_11_11_full_run/eca_telecheck_service_check/test_cases/test_cases.jsonl#L171>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**4 TCs** (Main)<br>TC-016677 → TD-TC-016677.json<br>TC-016679 → TD-TC-016679.json<br>TC-016680 → TD-TC-016680.json<br>TC-016682 → TD-TC-016682.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-016675.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016677** (BR13_TS3_TC23)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-016677.json`, status `pending_sme`<br><br>**Step 1: Message type.** `ECA/TeleCheck Service Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 110, 111, 113). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `041`<br>• **Account Number** = **`5567636180031416`**<br>• **Card Discretionary Block Data** = **`3109`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`166771`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Check Data Segment (Segment 110), Length `112`.**<br>• **MICR Data** = **`0MP4WR7AXFW6…`** (50 characters)<br>• **Check Type** = **`P`**<br>• **Customer Phone Number** = **`6626119054`**<br>• **Customer Last Name** = **`CVP8RTLGL4H68HG5M0CFW6ZW`**<br>• **Check Issue Date** = **`06152025`**<br>• **Alternate MICRIND** = **`Y`**<br><br>**Step 4: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 5: ECA/ TeleCheck Data Segment Format ® (Segment 113), Length `051`.**<br>• **ECA Tele Check Clerk ID** = **`1`**<br>• **ECA Tele Check Phone Number** = **`3467671238`**<br>• **Merchant Trace ID** = **`UHM9C3P2RXEKAUFTQS8GQV5FE`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 1)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 67](<../../../../30_11_11_full_run/eca_telecheck_service_check/test_cases/test_cases.jsonl#L67>)) → `expected_response.response_code (step 1)`

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**30 TCs** (Main)<br>TC-016605 → TD-TC-016605.json<br>TC-016612 → TD-TC-016612.json<br>TC-016613 → TD-TC-016613.json<br>TC-016617 → TD-TC-016617.json<br>TC-016629 → TD-TC-016629.json<br>TC-016636 → TD-TC-016636.json<br>TC-016637 → TD-TC-016637.json<br>TC-016641 → TD-TC-016641.json<br>TC-016651 → TD-TC-016651.json<br>TC-016659 → TD-TC-016659.json<br>TC-016663 → TD-TC-016663.json<br>TC-016683 → TD-TC-016683.json<br>TC-016691 → TD-TC-016691.json<br>TC-016695 → TD-TC-016695.json<br>TC-016703 → TD-TC-016703.json<br>TC-016711 → TD-TC-016711.json<br>TC-016716 → TD-TC-016716.json<br>TC-016724 → TD-TC-016724.json<br>TC-016732 → TD-TC-016732.json<br>TC-016736 → TD-TC-016736.json<br>TC-016744 → TD-TC-016744.json<br>TC-016752 → TD-TC-016752.json<br>TC-016756 → TD-TC-016756.json<br>TC-016764 → TD-TC-016764.json<br>TC-016772 → TD-TC-016772.json<br>TC-016776 → TD-TC-016776.json<br>TC-016808 → TD-TC-016808.json<br>TC-016809 → TD-TC-016809.json<br>TC-016810 → TD-TC-016810.json<br>TC-016811 → TD-TC-016811.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016605** (BR13_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-016605.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5560964278540875`**<br>• **Card Discretionary Block Data** = **`27092015127333912110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`166051`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/eca_telecheck_service_check/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-016816 → TD-TC-016816.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016816** (BR13_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-016816.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5563554722881665`**<br>• **Card Discretionary Block Data** = **`27032016559677122610`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`168161`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 178](<../../../../30_11_11_full_run/eca_telecheck_service_check/test_cases/test_cases.jsonl#L178>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**Main**<br>`TC-016744`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A4 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `fe216139`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016744** (BR13_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-016744.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests send T049 '021C' (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A4 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-016746`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-016744: Worklist main A4 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `edbe9be6`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016746** (BR13_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-016746.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-016744: Worklist main A4 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-016747`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-016744: Worklist main A4 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `c7d01766`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016747** (BR13_TS7_TC4)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-016747.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-016744: Worklist main A4 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-016744`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A5 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `57638140`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016744** (BR13_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-016744.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests send T049 '021C' (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A5 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-016746`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-016744: Worklist main A5 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `c1f1c7ef`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016746** (BR13_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-016746.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-016744: Worklist main A5 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-016747`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-016744: Worklist main A5 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `bf26229c`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016747** (BR13_TS7_TC4)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-016747.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-016744: Worklist main A5 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-016744`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A6 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `56d3c5d5`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016744** (BR13_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-016744.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests send T049 '021C' (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A6 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-016746`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-016744: Worklist main A6 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `91c4f405`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016746** (BR13_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-016746.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-016744: Worklist main A6 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-016747`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-016744: Worklist main A6 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `9659ca1e`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016747** (BR13_TS7_TC4)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-016747.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-016744: Worklist main A6 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-016744`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A7 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `20fd51ad`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016744** (BR13_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-016744.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests send T049 '021C' (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-016746`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-016744: Worklist main A7 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `f04b00c9`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016746** (BR13_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-016746.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-016744: Worklist main A7 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-016747`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-016744: Worklist main A7 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `be4ccc1f`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016747** (BR13_TS7_TC4)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-016747.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-016744: Worklist main A7 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-016744`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A8 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `9d2a3ffc`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016744** (BR13_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-016744.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests send T049 '021C' (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-016746`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-016744: Worklist main A8 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `b0485169`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016746** (BR13_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-016746.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-016744: Worklist main A8 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-016747`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-016744: Worklist main A8 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `5e5535fc`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016747** (BR13_TS7_TC4)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-016747.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-016744: Worklist main A8 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-016744`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A9 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `6aaf9feb`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016744** (BR13_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-016744.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests send T049 '021C' (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-016746`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-016744: Worklist main A9 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `5b47cfc9`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016746** (BR13_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-016746.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-016744: Worklist main A9 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-016747`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-016744: Worklist main A9 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `b6bc15e7`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016747** (BR13_TS7_TC4)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-016747.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-016744: Worklist main A9 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

**Main**<br>`TC-016744`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A10 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `98f22709`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016744** (BR13_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-016744.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests send T049 '021C' (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

30

</td>
<td align="left" valign="top">

**Main**<br>`TC-016746`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-016744: Worklist main A10 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `878ca5a3`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016746** (BR13_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-016746.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-016744: Worklist main A10 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

31

</td>
<td align="left" valign="top">

**Main**<br>`TC-016747`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-016744: Worklist main A10 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `6c2542b8`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016747** (BR13_TS7_TC4)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-016747.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-016744: Worklist main A10 (30-11): opened TD-TC-016744/746/747 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

32

</td>
<td align="left" valign="top">

**Main**<br>`TC-016604`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C4 (30-11): opened TD-TC-016604.json (EMV Financial Transaction Request) and `code E-2b` (compendium p.274): Credit does not fit a check program, but 041 is Certegy while Appendix E lists 046 for ECA/TeleCheck Service - the finding's reason is wrong and the right card type for this EMV chip purchase is for BUYPASS to confirm<br><br>**Action:** validator expects card type 020 (Credit)<br><br>**Recorded review:** `f4b0f6ec`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016604** (BR13_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-016604.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0041 (card type 041 = Certegy (Formerly Telecredit) Check)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TD-TC-016604.json (EMV Financial Transaction Request) and `code E-2b` (compendium p.274): Credit does not fit a check program, but 041 is Certegy while Appendix E lists 046 for ECA/TeleCheck Service - the finding's reason is wrong and the right card type for this EMV chip purchase is for BUYPASS to confirm ⚠️<br><br>**Step 4: Action.** validator expects card type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

33

</td>
<td align="left" valign="top">

**Main**<br>`TC-016675`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C6 (30-11): opened TC-016675 and its test data (Merchandise Return, support to confirm, open SME question on check support); several acceptable codes without a stated host setup (precedent C-04: NEEDS_SME)<br><br>**Action:** one expected Response Code<br><br>**Recorded review:** `a1940e4f`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016675** (BR13_TS3_TC21)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → approved"*<br>**Goal:** Happy path: Merchandise Return as described on p.72 (support to confirm)<br>**File:** `TD-TC-016675.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TC-016675 and its test data (Merchandise Return, support to confirm, open SME question on check support); several acceptable codes without a stated host setup (precedent C-04: NEEDS_SME) ⚠️<br><br>**Step 4: Action.** one expected Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

34

</td>
<td align="left" valign="top">

**Main**<br>`TC-016671`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C1 (30-11): opened TD-TC-016671.json (segments 100, 110, 111, 113) and spec p.173: Section 11.3 defines the ECA/TeleCheck service transaction request as its own message format, so this root is a valid ATL105 message for an ECA/TeleCheck Service Check run and not a second broken rule<br><br>**Conclusion:** validator expects Financial Transaction Request<br><br>**Recorded review:** `a8f27018`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016671** (BR13_TS3_TC17)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture without Use Unique ID (Universal Unique Identifier not returned) → approved"*<br>**Goal:** Response / oracle check: Purchase/Capture without Table 028 Use Unique ID → Universal Unique Identifier not returned<br>**File:** `TD-TC-016671.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test data root (message type)`<br><br>**Step 2: What the test data sends / setup.** `ECA/TeleCheck Service Transaction Request` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C1 (30-11): opened TD-TC-016671.json (segments 100, 110, 111, 113) and spec p.173: Section 11.3 defines the ECA/TeleCheck service transaction request as its own message format, so this root is a valid ATL105 message for an ECA/TeleCheck Service Check run and not a second broken rule<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator expects Financial Transaction Request

</td>
</tr>
<tr>
<td align="left" valign="top">

35

</td>
<td align="left" valign="top">

**Main**<br>`TC-016678`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C3 (30-11): opened TD-TC-016678.json and spec p.130: Section 10.8.2 lists only Purchase as supported for check processing, so the 'not supported' premise has an ATL105 basis and the credit-list argument does not apply<br><br>**Conclusion:** validator premise relies on the credit list (10.1.2)<br><br>**Recorded review:** `709d37fc`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016678** (BR13_TS3_TC24)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 ECA/ TeleCheck Service Check card (transaction not supported) → declined<br>**File:** `TD-TC-016678.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective / Prompt Code C (Mail/Phone Reversal)`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (TT C) on ECA/TeleCheck Service Check, expected decline` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): opened TD-TC-016678.json and spec p.130: Section 10.8.2 lists only Purchase as supported for check processing, so the 'not supported' premise has an ATL105 basis and the credit-list argument does not apply<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator premise relies on the credit list (10.1.2)

</td>
</tr>
<tr>
<td align="left" valign="top">

36

</td>
<td align="left" valign="top">

**Main**<br>`TC-016665`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Totals Request: card bucket count/amount does not match the transactions of the flow.**<br><br>Worklist main C2 (30-11): opened TD-TC-016665 steps 1-2: step 1 is an approved purchase with NonfuelAmount 1500 (ECA/TeleCheck Service Transaction Request root), so CK count 1 / amount 1500 / grand total 1500 is exactly what the rule gives; the validator read the amount as $0.00<br><br>**Conclusion:** validator computed purchase amount $0.00<br><br>**Recorded review:** `537fada4`; **REJECTED**; confidence `high`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016665** (BR13_TS3_TC13)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-016665.step1.purchase.json`, `TD-TC-016665.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Seg 105 Totals`<br><br>**Step 2: What the test data sends / setup.** `CardLabel CK count 00001, amount 00001500, grand total 00001500` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TD-TC-016665 steps 1-2: step 1 is an approved purchase with NonfuelAmount 1500 (ECA/TeleCheck Service Transaction Request root), so CK count 1 / amount 1500 / grand total 1500 is exactly what the rule gives; the validator read the amount as $0.00<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator computed purchase amount $0.00

</td>
</tr>
<tr>
<td align="left" valign="top">

37

</td>
<td align="left" valign="top">

**Main**<br>`TC-016815`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C5 (30-11): opened TD-TC-016815.json: the negative test omits Standard Message Data Segment 100 (segments 111 and 130 only), so there is no 'different terminal' at all (precedent C-07 on Segment-100-omission tests)<br><br>**Conclusion:** n/a - test objective is omission of Segment 100<br><br>**Recorded review:** `a125572d`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_service_check/ECA__TeleCheck_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016815** (BR13_TS2_TC2)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture required Standard Message Data Segment omitted → declined"*<br>**Goal:** required segment 100 Standard Message Data Segment omitted<br>**File:** `TD-TC-016815.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 100 → Terminal Identifier`<br><br>**Step 2: What the test data sends / setup.** `Segment 100 omitted (None)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TD-TC-016815.json: the negative test omits Standard Message Data Segment 100 (segments 111 and 130 only), so there is no 'different terminal' at all (precedent C-07 on Segment-100-omission tests)<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** n/a - test objective is omission of Segment 100

</td>
</tr>
</tbody>
</table>
