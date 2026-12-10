# Run Set 27-11-2026: Defect Sheet (BR13 ECA/ TeleCheck Service Check, ATL105 2026-4)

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

[`65_BR_dump_27_11\eca_telecheck_service_check\test_cases\test_cases.jsonl`](<../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl>) (178 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

[`65_BR_dump_27_11\eca_telecheck_service_check\test_data`](<../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data>) (186 files)

</td>
</tr>
<tr>
<td align="left" valign="top">

Specification

</td>
<td align="left" valign="top">

BUYPASS Platform ATL105 Message Format Specifications **2026-4** (the build's spec version; the pages in this sheet are PDF pages as the knowledge base prints them, rules from the ATL105 v2026-5 compendium)

</td>
</tr>
<tr>
<td align="left" valign="top">

Build

</td>
<td align="left" valign="top">

`atl105-full-generated-afcbdad2d0` (business requirement **BR13**, Check card family; generator run `20261127T140204857886Z`, state `CANDIDATE`, dimension mapping `candidate`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

[ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md](<ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md>) (technical sheet) · [ECA_TeleCheck_Service_Check_Defect_Sheet_Easy_Read.md](<ECA_TeleCheck_Service_Check_Defect_Sheet_Easy_Read.md>) (easy-read sheet)

</td>
</tr>
<tr>
<td align="left" valign="top">

Validation

</td>
<td align="left" valign="top">

`atl105_kb.py validate-run`, run key `eca_telecheck_service_check:main:20261130-174118-cdc250`: FAIL 177 · REVIEW 1; AI review: 21 recorded results (NEEDS_SME 9 · REJECTED 6 · COMPLIANT 3 · CONFIRMED 2 · NEW_DEFECT 1); `finalize` citation problems: 0

</td>
</tr>
</tbody>
</table>

**How to read the example test data:** a test-data file is the request message sent to BUYPASS. It is built from **segments** (numbered blocks such as **Segment 100** Standard Message, **Segment 111** Variable Information and **Segment 130** EMV chip data). **Segment 111** holds small **tables**. Each table has a **Table ID** (`VariableInformationIndicator`), a **Length** (`VariableInformationLength`) and the **Data** (`VariableInformation`). The test data of this BR uses **Segment 100** Standard Message, **Segment 105** Totals, **Segment 110** Check, **Segment 111** Variable Information, **Segment 113** ECA/TeleCheck®, **Segment 130** EMV Request. The **Prompt Code** is the transaction type (Appendix G) plus the card type (Appendix E-2b); a **Totals Request** is **Segment 105** with one bucket per **Card Label**.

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

1-3

</td>
<td align="left" valign="top">

**Test data defects**: the message itself breaks the spec (confirmed by the AI review, or reported by the validator and still to be confirmed)

</td>
<td align="left" valign="top">

Generator team fixes the test data

</td>
</tr>
<tr>
<td align="left" valign="top">

4-5

</td>
<td align="left" valign="top">

**Test design / labelling defects**: the test case is built, labelled or cited wrongly

</td>
<td align="left" valign="top">

Generator team fixes the test case

</td>
</tr>
<tr>
<td align="left" valign="top">

6-8

</td>
<td align="left" valign="top">

**Coverage gaps**: spec codes, scenarios or rules that are not tested (the generator's own coverage report)

</td>
<td align="left" valign="top">

Generator team adds TCs, or SME records an exclusion

</td>
</tr>
<tr>
<td align="left" valign="top">

9-16

</td>
<td align="left" valign="top">

**Open items**: cannot be decided from the spec alone, or waiting for client values

</td>
<td align="left" valign="top">

SME / client

</td>
</tr>
<tr>
<td align="left" valign="top">

17-23

</td>
<td align="left" valign="top">

**Validator (framework) defects**: the checking tool wrongly flagged correct data (rejected by the AI review for the reviewed example)

</td>
<td align="left" valign="top">

Framework owners (no test-data change)

</td>
</tr>
</tbody>
</table>

**Coverage of the main report:** every section of [ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md](<ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md>) and every card of [ECA_TeleCheck_Service_Check_Defect_Sheet_Easy_Read.md](<ECA_TeleCheck_Service_Check_Defect_Sheet_Easy_Read.md>) has a row here.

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

§ Purpose and scope: readiness of the 178 TCs (178 `pending_sme`)

</td>
<td align="left" valign="top">

16

</td>
</tr>
<tr>
<td align="left" valign="top">

§ What changed since the 27-11 run

</td>
<td align="left" valign="top">

No defect row: this is the first recorded run of this BR; the section compares it with the 27-11 MasterCard Credit run as a cross-network reference only

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Declared stand-in values (sidecar `valueSubstitutions`)

</td>
<td align="left" valign="top">

15

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 1: Other negative tests that break a second rule besides the one under test (`D-09`; 11 TCs)

</td>
<td align="left" valign="top">

3, 20

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 2: Totals Request does not match the transactions of the flow (`D-01`; 6 TCs)

</td>
<td align="left" valign="top">

21

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 3: Negative tests whose premise is not in ATL105 - the expected decline is not justified (`C-02`; 4 TCs)

</td>
<td align="left" valign="top">

22

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 4: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready (`I-01`; 63 TCs)

</td>
<td align="left" valign="top">

12

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 5: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) (`D-11`; 166 TCs)

</td>
<td align="left" valign="top">

2, 18-19

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 6: 'Different terminal' negative tests use a terminal BUYPASS does not know (`C-07`; 1 TCs)

</td>
<td align="left" valign="top">

23

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 7: EMV chip data is generated, not captured from a card or simulator (`I-04`; 56 TCs)

</td>
<td align="left" valign="top">

13

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 8: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (`I-12`; 177 TCs)

</td>
<td align="left" valign="top">

15

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 9: Totals Request device versions are generated placeholders (`I-05`; 8 TCs)

</td>
<td align="left" valign="top">

14

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 10: Expected Response Code not stated for a step, or several codes accepted (`C-04`; 5 TCs)

</td>
<td align="left" valign="top">

10

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 11: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (`Q-03`; 31 TCs)

</td>
<td align="left" valign="top">

4-5

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Not defects (shown so they are not raised again)

</td>
<td align="left" valign="top">

No defect row: 1 × Information, 2 × Intended violation of a negative test (correct) in the sheet's examples; validator groups `INFO` 13 TC findings, `N-01` 5 TC findings (N-01 = intended violation of a negative test, INFO = information, V-01 = rule not applicable)

</td>
</tr>
<tr>
<td align="left" valign="top">

§ AI review (Copilot): 21 recorded results

</td>
<td align="left" valign="top">

NEEDS_SME 9 (rows 9-11); REJECTED 6 (rows 18-23); COMPLIANT 3 (no defect; listed in the technical sheet); CONFIRMED 2 (rows 15); NEW_DEFECT 1 (rows 1)

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 1: CardLabel - new defect found by the AI review (`NEW`)

</td>
<td align="left" valign="top">

1

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 2: The file is not a Financial Transaction Request (Other negative tests that break a second rule besides the one under test) (`D-09`)

</td>
<td align="left" valign="top">

20

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 3: Prompt Code is not valid (Other negative tests that break a second rule besides the one under test) (`D-09`)

</td>
<td align="left" valign="top">

3

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 4: Totals Request does not match the transactions of the flow (`D-01`)

</td>
<td align="left" valign="top">

21

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 5: Negative tests whose premise is not in ATL105 - the expected decline is not justified (`C-02`)

</td>
<td align="left" valign="top">

22

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 6: The file is not a Financial Transaction Request (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

2

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 7: Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

18

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 8: Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

19

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 9: Expected Response Code not stated for a step, or several codes accepted (`C-04`)

</td>
<td align="left" valign="top">

10

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 10: The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context) (`Q-03`)

</td>
<td align="left" valign="top">

4

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 11: The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context) (`Q-04`)

</td>
<td align="left" valign="top">

5

</td>
</tr>
<tr>
<td align="left" valign="top">

Generator coverage report (`test_cases\coverage_report.json`)

</td>
<td align="left" valign="top">

6-8

</td>
</tr>
<tr>
<td align="left" valign="top">

Scenario mapping and SME questions (`requirements_scenarios\`)

</td>
<td align="left" valign="top">

16

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope

</td>
<td align="left" valign="top">

A confirmed example does not confirm every other TC of its group; rows say which TCs were reviewed one by one. Negative-test target violations and declared awaiting values are not defects by themselves. This sheet is a readable view of the finalized reports; it does not change their verdicts.

</td>
</tr>
<tr>
<td align="left" valign="top">

Signs used in the examples

</td>
<td align="left" valign="top">

✅ = a stated check was verified, or an intended negative / documented setup is preserved; ❌ = a confirmed defect; ⚠️ = unconfirmed finding or SME / client evidence awaited; ❌→✅ = the recorded finding was rejected.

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

<a id="r1"></a>1

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-016665 → TD-TC-016665.step1.purchase.json, TD-TC-016665.step2.totals.json (NEW_DEFECT `91029688`)

</td>
<td align="left" valign="top">

**Test data defect found by the AI review**<br>(not a validator group)<br>`NEW`

</td>
<td align="left" valign="top">

**Totals put stored value and ECA/TeleCheck service transactions in the wrong category.**<br><br>The totals requests of the stored value networks use the CC (MasterCard / Visa) category for stored value purchases and reversals, and the ECA/TeleCheck service network uses CK; Section 9.2 lists SV2 and ECA. The validator checks only the arithmetic of the bucket, not its label.<br><br>**Fix:** 'ECA ' for the ECA TeleCheck Service Check transactions of this flow<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.69** (printed 9-7) [AI review]: "ECA ECA/ TeleCheck® service" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=69>)<br><br>
**Recorded reviews:** `91029688`; **NEW_DEFECT** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [easy-read card 1](<ECA_TeleCheck_Service_Check_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016665** (BR13_TS3_TC13)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-016665.step1.purchase.json`, `TD-TC-016665.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-016665.step1.purchase.json`**<br>`ECA/TeleCheck Service Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 110, 111, 113). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5565098271394629`**<br>• **Card Discretionary Block Data** = **`27071015465203149010`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Check Data Segment (Segment 110)**, Length **`112`**<br>• **MICRData** = **`Q3DP2734AE0B4Y6UVM49IPGIGQYVAVE26KWKZF2K0SEATVC0YH`**<br>• **Check Type** = **`P`**<br>• **Customer Phone Number** = **`6125271447`**<br>• **Customer Last Name** = **`WV1WRDAGDUDBA6FFPEZ71OUO`**<br>• **Check Issue Date** = **`06152025`**<br>• **Alternate MICRIND** = **`Y`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• **ECA/ TeleCheck Data Segment Format ® (Segment 113)**, Length **`051`**<br>• **ECATele Check Clerk ID** = **`1`**<br>• **ECATele Check Phone Number** = **`1880340947`**<br>• **Merchant Trace ID** = **`8WWA0Z86WWC5YKGYPJ67Q1V8G`**<br><br>**Step 2 file: `TD-TC-016665.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Card Label** = **`CK  `** ❌<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br>• **Grand Total** = **`00001500`**<br><br>**What is wrong.** Opened TD-TC-016665.step1.purchase.json, TD-TC-016665.step2.totals.json. The financial steps are ECA TeleCheck Service Check transactions (Prompt Code card type 041), but the totals request (line 20) puts them in the 'CK' category; Section 9.2 lists the 'ECA' category for them. The validator checks the arithmetic of the bucket only, not its label. ❌<br>• **Actual** = `'CK  '` ❌<br>• **Expected** = 'ECA ' for the ECA TeleCheck Service Check transactions of this flow<br><br>**Corrected version.** 'ECA ' for the ECA TeleCheck Service Check transactions of this flow

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r2"></a>2

</td>
<td align="left" valign="top">

**113 TCs**<br>TC-016651<br>TC-016653 to TC-016657 (5 TCs)<br>TC-016659 to TC-016663 (5 TCs)<br>TC-016665 to TC-016668 (4 TCs)<br>TC-016672 to TC-016675 (4 TCs)<br>TC-016677, TC-016679, TC-016680, TC-016682, TC-016683<br>TC-016685 to TC-016689 (5 TCs)<br>TC-016691 to TC-016695 (5 TCs)<br>TC-016697 to TC-016700 (4 TCs)<br>TC-016703<br>TC-016705 to TC-016709 (5 TCs)<br>TC-016711 to TC-016714 (4 TCs)<br>TC-016716<br>TC-016718 to TC-016721 (4 TCs)<br>TC-016724<br>TC-016726 to TC-016730 (5 TCs)<br>TC-016732 to TC-016736 (5 TCs)<br>TC-016738 to TC-016741 (4 TCs)<br>TC-016744<br>TC-016746 to TC-016750 (5 TCs)<br>TC-016752 to TC-016759 (8 TCs)<br>TC-016763, TC-016764<br>TC-016766 to TC-016770 (5 TCs)<br>TC-016772 to TC-016776 (5 TCs)<br>TC-016778 to TC-016781 (4 TCs)<br>TC-016786 to TC-016790 (5 TCs)<br>TC-016795 to TC-016799 (5 TCs)<br>TC-016802 to TC-016806 (5 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The checker expects a Financial Transaction Request, but the file is another request type)<br>`D-11`

</td>
<td align="left" valign="top">

**The checker expects a Financial Transaction Request, but the file is another request type.**<br><br>**What the checker reports:** The test data root must be 'Financial Transaction Request' or 'EMV Financial Transaction Request'.<br><br>**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Regenerate the test data file.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.164** (printed 11-4), Section 11.1 Financial Transactions (Data Section No. 1): "All Financial Transaction Requests contain Element Nos. 55 and 63." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=164)<br><br>
**Detailed report:** [easy-read card 6](<ECA_TeleCheck_Service_Check_Defect_Sheet_Easy_Read.md#p6>) · [technical sheet, Defect 5](<ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md#d5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016651** (BR13_TS3_TC2)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-016651.json`, status `pending_sme`<br><br>**Step 1: Message type.** `ECA/TeleCheck Service Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 110, 111, 113). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5568780988382206`**<br>• **Card Discretionary Block Data** = **`27031011607560218810`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 110 (Check), Length `112`.**<br>• **MICRData** = **`0MP4WR7AXFW6A4OJMGM61INGC1GUJGEZD6OZYERXH99OWV2AK8`**<br>• **Check Type** = **`P`**<br>• **Customer Phone Number** = **`6626119054`**<br>• **Customer Last Name** = **`CVP8RTLGL4H68HG5M0CFW6ZW`**<br>• **Check Issue Date** = **`06152025`**<br>• **Alternate MICRIND** = **`Y`**<br><br>**Step 4: Segment 111 (Variable Information), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 5: Segment 113 (ECA/ TeleCheck Format ®), Length `051`.**<br>• **ECATele Check Clerk ID** = **`1`**<br>• **ECATele Check Phone Number** = **`3467671238`**<br>• **Merchant Trace ID** = **`UHM9C3P2RXEKAUFTQS8GQV5FE`**<br><br>**What the checker reports.** The test data root must be 'Financial Transaction Request' or 'EMV Financial Transaction Request'. ⚠️<br>• **Actual** = `ECA/TeleCheck Service Transaction Request` ⚠️<br>• **Expected** = Regenerate the test data file.<br><br>**Check by hand:** TD-TC-016651.json

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r3"></a>3

</td>
<td align="left" valign="top">

**4 TCs**<br>TC-016809 → TD-TC-016809.json<br>TC-016810 → TD-TC-016810.json<br>TC-016811 → TD-TC-016811.json<br>TC-016816 → TD-TC-016816.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The checker reports the Prompt Code card type of a negative test)<br>`D-09`

</td>
<td align="left" valign="top">

**The checker reports the Prompt Code card type of a negative test.**<br><br>**What the checker reports:** '0041' has Card Type '041', not 020 (Credit).<br><br>**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=69)<br><br>
**Detailed report:** [easy-read card 3](<ECA_TeleCheck_Service_Check_Defect_Sheet_Easy_Read.md#p3>) · [technical sheet, Defect 1](<ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md#d1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016809** (BR13_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field EMV Chip Data Length omitted → declined"*<br>**Goal:** Required field EMV Chip Data Length omitted<br>**File:** `TD-TC-016809.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `041` ⚠️<br>• **Account Number** = **`5533501130721345`**<br>• **Card Discretionary Block Data** = **`32122019066819964710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0201`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What the checker reports.** '0041' has Card Type '041', not 020 (Credit). ⚠️<br>• **Actual** = `0041` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-016809.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016809.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r4"></a>4

</td>
<td align="left" valign="top">

**30 TCs**<br>TC-016605 → TD-TC-016605.json<br>TC-016612 → TD-TC-016612.json<br>TC-016613 → TD-TC-016613.json<br>TC-016617 → TD-TC-016617.json<br>TC-016629 → TD-TC-016629.json<br>TC-016636 → TD-TC-016636.json<br>TC-016637 → TD-TC-016637.json<br>TC-016641 → TD-TC-016641.json<br>TC-016651 → TD-TC-016651.json<br>TC-016659 → TD-TC-016659.json<br>TC-016663 → TD-TC-016663.json<br>TC-016683 → TD-TC-016683.json<br>TC-016691 → TD-TC-016691.json<br>TC-016695 → TD-TC-016695.json<br>TC-016703 → TD-TC-016703.json<br>TC-016711 → TD-TC-016711.json<br>TC-016716 → TD-TC-016716.json<br>TC-016724 → TD-TC-016724.json<br>TC-016732 → TD-TC-016732.json<br>TC-016736 → TD-TC-016736.json<br>TC-016744 → TD-TC-016744.json<br>TC-016752 → TD-TC-016752.json<br>TC-016756 → TD-TC-016756.json<br>TC-016764 → TD-TC-016764.json<br>TC-016772 → TD-TC-016772.json<br>TC-016776 → TD-TC-016776.json<br>TC-016808 → TD-TC-016808.json<br>TC-016809 → TD-TC-016809.json<br>TC-016810 → TD-TC-016810.json<br>TC-016811 → TD-TC-016811.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 quote cited in the test case is not word for word on its page)<br>`Q-03`

</td>
<td align="left" valign="top">

**The ATL105 quote cited in the test case is not word for word on its page.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [easy-read card 10](<ECA_TeleCheck_Service_Check_Defect_Sheet_Easy_Read.md#p10>) · [technical sheet, Defect 11](<ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md#d11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016605** (BR13_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-016605.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5560964278540875`**<br>• **Card Discretionary Block Data** = **`27092015127333912110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What the checker reports.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L2)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r5"></a>5

</td>
<td align="left" valign="top">

**1 TC**<br>TC-016816 → TD-TC-016816.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 rule exists, but the cited page does not state it)<br>`Q-04`

</td>
<td align="left" valign="top">

**The ATL105 rule exists, but the cited page does not state it.**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.96 (printed 10-17) does not say so.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203)<br><br>
**Detailed report:** [easy-read card 11](<ECA_TeleCheck_Service_Check_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016816** (BR13_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-016816.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5563554722881665`**<br>• **Card Discretionary Block Data** = **`27032016559677122610`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**What the checker reports.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 178](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L178)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r6"></a>6

</td>
<td align="left" valign="top">

**No TC exists** for these codes<br>Source: `eca_telecheck_service_check\test_cases\coverage_report.json` →<br>• `dimension_codes.transaction_type.missing` = `4`<br>• `dimension_codes.card_type.missing` = `045`, `046`<br>• `dimension_codes.entry_mode.missing` = `80`, `86`, `95`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(spec values never tested)

</td>
<td align="left" valign="top">

**Transaction type `4` and card types `045`, `046` and POS entry modes `80`, `86`, `95` are expected but never used by a positive test case.**<br><br>The generator's own coverage report lists, per dimension, the codes it **expects** for this BR and the codes that appear **in a positive** test:<br>• **Transaction types** (Appendix G, compendium p.276): expects 2, positive tests use 1; missing: **`4`** = *Customer-activated Purchase/Capture Customer-activated purchase completion*<br>• **Card types** (Appendix E-2b, compendium p.274): expects 3, positive tests use 1; missing: **`045`** = *Generic check Check*; **`046`** = *ECA/TeleCheck® Service (ECA and Paper Warranty/Verification) Check*<br>• **POS entry modes** (Appendix J, compendium p.280): expects 12, positive tests use 9; missing: **`80`** = *Chip card capable – unaltered track data read (contact EMV fallback to swiped)*; **`86`** = *Dual interface contactless chip to contact chip*; **`95`** = *ICC read – CVV data unreliable*<br><br>**Effect:** if the host mishandles these values, no positive test of this BR would catch it.<br><br>**Fix:** add at least one happy-path TC per missing code, or record an SME decision that the code is out of scope for this BR.

</td>
<td align="left" valign="top">

**Reference test case:** **TC-016604** (BR13_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Why this one:** it is the BR's first happy path; a test for a missing code would be this message with only that code changed.<br>**File:** `TD-TC-016604.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5560964278540875`**<br>• **Card Discretionary Block Data** = **`27092015127333912110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is missing.** no positive TC uses transaction types `4` (coverage report `in_a_positive` = `0`); no positive TC uses card types `045`, `046` (coverage report `in_a_positive` = `041`); no positive TC uses POS entry modes `80`, `86`, `95` (coverage report `in_a_positive` = `01`, `02`, `05`, `07`, `10`, `79`, `82`, `90`, `91`) ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r7"></a>7

</td>
<td align="left" valign="top">

**21 scenarios with no test cases** (no TD files exist)<br>• 7 × `@SUPERMARKET-ATTENDED`<br>• 7 × `@MAIL_ORDER-ATTENDED`<br>• 7 × `@UTILITIES-ATTENDED`<br>Source: `eca_telecheck_service_check\test_cases\coverage_report.json` → `scenarios.without_test_cases`; `skips_by_reason`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(scenarios deferred / skipped)

</td>
<td align="left" valign="top">

**21 of the 50 planned scenarios (42%) produced no test cases.**<br><br>A **scenario** is a combination of card program, transaction, entry mode and merchant context. The generator planned **50** for this BR and built test cases for **29**.<br><br>**Why the others are missing:**<br>• **7 scenarios**: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **7 scenarios**: *"deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **7 scenarios**: *"deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br><br>**Effect:** whole merchant contexts are untested until the SME decides.<br><br>**Fix:** get the SME decision on the deferred contexts, then regenerate.

</td>
<td align="left" valign="top">

**Example scenario (no test data):** **`TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED`**<br><br>**Step 1: Is there a TC?** No. The coverage report lists it under `scenarios.without_test_cases`, so no `TD-TC-…json` file exists.<br><br>**Step 2: Why not?** The coverage report gives the reason: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*.<br><br>**Step 3: Action.** The SME decides on the context → the generator regenerates → TCs and TDs are created.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r8"></a>8

</td>
<td align="left" valign="top">

**All 178 TCs** (rules are only checked inside other tests)<br>Source: `eca_telecheck_service_check\test_cases\coverage_report.json` → `rules`:<br>• `linked_request_rules` = **352**<br>• `tested_by_own_test_case` = **0**<br>• `referenced_on_happy_paths` = **352**<br>• `response_check_rules` = **11**

</td>
<td align="left" valign="top">

**Coverage gap**<br>(no dedicated test per spec rule)

</td>
<td align="left" valign="top">

**None of the 352 request rules has its own dedicated test case.**<br><br>The generator linked **352** spec rules to the request messages of this BR. `referenced_on_happy_paths` = 352: they are checked as side conditions inside happy-path tests, and `tested_by_own_test_case` = **0**. This BR has 12 negative / boundary TCs (`negative_share` = 0.067).<br><br>**Effect:** a happy path proves that a correct message is accepted; it does not prove that a wrong one is rejected.<br><br>**Fix:** treat the rule coverage as indirect only, and add focused negative TCs for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry), each breaking **one** rule.

</td>
<td align="left" valign="top">

**Example test case:** **TC-016604** (BR13_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**File:** `TD-TC-016604.json`<br><br>**Step 1: What the TC carries.** **8 `rule_checks`**, for example:<br>• **`LEG-TXN-TYPE`**: Prompt Code positions 1-1 must be in `0` (*Appendix G Transaction Type of the leg (element 78 p.400-401)*); sent `0` ✅<br>• **`LEG-CARD-TYPE`**: Prompt Code positions 2-4 must be in `041` (*Appendix E card type (element 78 p.400-401)*); sent `041` ✅<br>• **`LEG-ENTRY-MODE`**: Table 005 positions 1-2 must be in `05` (*Appendix J PAN Entry Mode (Table 005 positions 1-2, p.638; follow-on 90 → 02)*); sent `05` ✅<br><br>**Step 2: What this proves.** Only that a **correct** value is accepted.<br><br>**Step 3: What is missing.** The coverage report counts `tested_by_own_test_case` = 0: no TC was built to break one of these rules on its own and expect the decline.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r9"></a>9

</td>
<td align="left" valign="top">

**1 reviewed TC** (7 results)<br>TC-016744 → TD-TC-016744.json (NEEDS_SME `d292bd2f`, NEEDS_SME `db399b2d`, NEEDS_SME `bf0b38da`, NEEDS_SME `76fe2418`, NEEDS_SME `3e2625a3`, NEEDS_SME `dcdeafc3`, NEEDS_SME `2af392fa`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Response tables that depend on a request flag cannot be checked from the request alone.**<br><br>These v2026-5 rules describe tables the host returns (K-034, K-038, K-039, K-044, K-045, K-046, K-047) only when the request sets the matching Table 049 sub-table. The opened requests were checked for the flag, but no captured host response is delivered, so the returned table's presence, value and length cannot be certified from the test data.<br><br>**Action:** Check each returned table against its request flag once a captured host response is available<br><br>**Specification check:**<br>
**ADDINFO-RULE-046** (compendium p.264) [AI review]: "I-049/18 = 0/1 or absent → not returned" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=264>)<br>
**ADDINFO-RULE-051** (compendium p.264) [AI review]: "MasterCard/Maestro + I-049/22 = Y → Table 038 Transaction Link ID (ans, 22, special characters allowed); otherwise absent" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=264>)<br>
**ADDINFO-RULE-058** (compendium p.265) [AI review]: "Table 039 returned only when request had I-049/26" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=265>)<br>
**ADDINFO-RULE-060** (compendium p.265) [AI review]: "Table 044 Merchant Tran ID echoed only if I-049/25 = Y" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=265>)<br>
**ADDINFO-RULE-061** (compendium p.265) [AI review]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=265>)<br>
**ADDINFO-RULE-062** (compendium p.265) [AI review]: "Table 046 Voyager Restriction Code (length 001, N1) returned only if I-049/28 = Y" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=265>)<br>
**ADDINFO-RULE-063** (compendium p.265) [AI review]: "Table 047 Visa Category Code returned only for card type Visa with I-049/30 in request" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=265>)<br><br>
**Recorded reviews:** `d292bd2f` · `db399b2d` · `bf0b38da` · `76fe2418` · `3e2625a3` · `dcdeafc3` · `2af392fa`; **NEEDS_SME** 7; confidence `medium` 7<br>**Detailed report:** [technical sheet, AI review](<ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016744** (BR13_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-016744.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/18; response K-034`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; gating sub-table 18 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-016744.json and its sidecar. The request lacks Table 049 sub-table 18, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Check a returned Table 034 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r10"></a>10

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-016675 → TD-TC-016675.json (NEEDS_SME `f14e191a`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (4):**<br>TC-016677 → TD-TC-016677.json<br>TC-016679 → TD-TC-016679.json<br>TC-016680 → TD-TC-016680.json<br>TC-016682 → TD-TC-016682.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`C-04`

</td>
<td align="left" valign="top">

**The test case accepts several response codes or leaves the expected code open.**<br><br>The definition accepts more than one Response Code (or none) for a step. Without a verified single code the test cannot fail for the right reason; the code must come from BUYPASS or a reference run.<br><br>**Action:** An operation-specific Response Code oracle<br><br>
**Recorded reviews:** `f14e191a`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 10](<ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md#d10>) · [easy-read card 9](<ECA_TeleCheck_Service_Check_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016675** (BR13_TS3_TC21)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → approved"*<br>**Goal:** Happy path: Merchandise Return as described on p.72 (support to confirm)<br>**File:** `TD-TC-016675.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Expected Response Code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-016675.json. ⚠️<br><br>**Step 4: Action.** An operation-specific Response Code oracle

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r11"></a>11

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-016604 → TD-TC-016604.json (NEEDS_SME `497d0f9d`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`C-05`

</td>
<td align="left" valign="top">

**The requests use another brand's card type.**<br><br>The network's requests use the Appendix E-2b card type of a different program (for example Valero 050 for every proprietary network, BUYPASS fleet 001 for most fleet networks, Certegy 041 for both check networks, Phone 078 for gift cards). ATL105 does not map authorizers to card types, so BUYPASS must confirm the card type of each network.<br><br>**Action:** The Appendix E-2b card type BUYPASS uses for ECA TeleCheck Service Check (Appendix E-2b also lists 046 ECA/TeleCheck® Service)<br><br>**Specification check:**<br>
**compendium p.274** [AI review]: "041 Certegy (Formerly Telecredit) Check" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=274>)<br><br>
**Recorded reviews:** `497d0f9d`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016604** (BR13_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-016604.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 -> PromptCode -> CardType`<br><br>**Step 2: What the test data sends / setup.** `0041 (041 Certegy (Formerly Telecredit) Check); card type 041 in 177 of 177 test data files with a financial Prompt Code` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-016604.json and counted the card types of the network's test data. This is the ECA TeleCheck Service Check business requirement (Appendix C authorizer 09 ECA/TeleCheck® Service Check), but its requests use the card type that Appendix E-2b assigns to '041 Certegy (Formerly Telecredit) Check'. ATL105 does not map authorizers to card types, so the card type to use must be confirmed by BUYPASS; the validator's 'not 020' expectation is not the answer (reviewed separately). ⚠️<br><br>**Step 4: Action.** The Appendix E-2b card type BUYPASS uses for ECA TeleCheck Service Check (Appendix E-2b also lists 046 ECA/TeleCheck® Service)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r12"></a>12

</td>
<td align="left" valign="top">

**63 TCs** (validator rule `TERMINAL_PLACEHOLDER`)<br>TC-016604 to TC-016625 (22 TCs)<br>TC-016627 to TC-016648 (22 TCs)<br>TC-016650, TC-016665, TC-016697, TC-016718, TC-016738, TC-016757<br>TC-016778, TC-016784, TC-016785<br>TC-016791 to TC-016794 (4 TCs)<br>TC-016800, TC-016801<br>TC-016809 to TC-016811 (3 TCs)<br>TC-016816<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Terminal Identifier is a generated placeholder)<br>`I-01`

</td>
<td align="left" valign="top">

**The Terminal Identifier is a generated placeholder, yet the test cases are marked ready.**<br><br>**What the validator reports:**<br>• The Terminal Identifier is a placeholder: The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.<br><br>**BA explanation:** *"Every request uses a made-up terminal. BUYPASS only accepts terminals it has set up, so these tests cannot run until the real Terminal ID is supplied - and they should not be 'ready' until then."*<br><br>**Expected:** Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.<br><br>**How to check:** merchant_provenance = placeholder; flags MERCHANT_PLACEHOLDER.<br><br>**Action:**<br>• Client / BUYPASS supply the real Terminal Identifier of the merchant's terminal; every step uses it and the Segment 100 length is recalculated.<br>• A test case with a placeholder terminal has a status other than 'ready'.<br>• A regression check flags 'ready' test cases whose merchant is a placeholder.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "The Terminal Identifier must be assigned by and set up at BUYPASS." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code)." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br><br>
**Detailed report:** [technical sheet, Defect 4](<ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md#d4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016604** (BR13_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-016604.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5560964278540875`**<br>• **Card Discretionary Block Data** = **`27092015127333912110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`** ⚠️<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is awaited.** The Terminal Identifier is a placeholder ⚠️<br>• **Where** = `Standard Message Data Segment -> TerminalIdentifier (every step)`<br>• **Actual** = `JX41894821001` ⚠️<br>• **Expected** = Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location.<br><br>**Why:** The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r13"></a>13

</td>
<td align="left" valign="top">

**56 TCs** (validator rules: `EMV_CA_CHECKSUM_SAMPLE` 56, `EMV_PLACEHOLDER_CRYPTO` 56, `EMV_CONTACTLESS_TEMPLATE` 27)<br>TC-016604 to TC-016625 (22 TCs)<br>TC-016627 to TC-016648 (22 TCs)<br>TC-016650, TC-016784, TC-016785<br>TC-016791 to TC-016794 (4 TCs)<br>TC-016800, TC-016801<br>TC-016809 to TC-016811 (3 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(EMV chip data is generated, not from a card / simulator)<br>`I-04`

</td>
<td align="left" valign="top">

**EMV chip data is generated, not captured from a card or simulator.**<br><br>**What the validator reports:**<br>• The CA Public Key File Checksum is a sample value: The format is right (25 digits), but the value must be the checksum received in the device's last CA Public Key File Load; the test case marks it as a configured test-data value.<br>• Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders: ATL105 requires the exact values from the card-to-terminal interface; generated values cannot be authenticated by the issuer.<br>• Contactless chip data reuses the contact tag set: The contactless request carries the same tags as the contact requests and no contactless-specific tag (9F6E, 9F6D, 9F7C, 9F66). ATL105 Appendix R lists an example only, so this cannot be decided from the spec.<br><br>**BA explanation:** *"Cryptogram, counters and terminal results in the chip data are generated values. The issuer cannot validate them, so the test needs chip data from the client's test card or simulator."*<br><br>**Expected:** Confirm the checksum of the host's current CA Public Key file before execution. Produce the chip data with a card simulator / HSM before execution.<br><br>**How to check:** See the EMV finding text in the guide / sheet.<br><br>**Action:**<br>• Element 190 comes from the client's test card or simulator; the CA Public Key checksum comes from the current key load.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.470** (printed 13-137), Element 187 CA Public Key File Checksum (Chapter 13): "Once received, the checksum must be used for all subsequent EMV transaction requests from this device." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=470>)<br>
**ATL105 2026-3, PDF p.471** (printed 13-138), Element 190 EMV Chip Data (Chapter 13): "All data elements must contain the exact values that were present on the card to terminal interface." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=471>)<br><br>
**Detailed report:** [technical sheet, Defect 7](<ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md#d7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016604** (BR13_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-016604.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5560964278540875`**<br>• **Card Discretionary Block Data** = **`27092015127333912110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.** ⚠️<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is awaited.** The CA Public Key File Checksum is a sample value ⚠️<br>• **Where** = `EMV Request Data Segment -> CAPublicKeyFileChecksum (every EMV request)`<br>• **Actual** = `2012091700000100000102171` ⚠️<br>• **Expected** = Confirm the checksum of the host's current CA Public Key file before execution.<br><br>**Why:** The format is right (25 digits), but the value must be the checksum received in the device's last CA Public Key File Load; the test case marks it as a configured test-data value.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r14"></a>14

</td>
<td align="left" valign="top">

**8 TCs** (validator rule `TOTALS_VERSION_PLACEHOLDER`)<br>TC-016619 → TD-TC-016619.step1.purchase.json, TD-TC-016619.step2.totals.json<br>TC-016644 → TD-TC-016644.step1.purchase.json, TD-TC-016644.step2.totals.json<br>TC-016665 → TD-TC-016665.step1.purchase.json, TD-TC-016665.step2.totals.json<br>TC-016697 → TD-TC-016697.step1.purchase.json, TD-TC-016697.step2.totals.json<br>TC-016718 → TD-TC-016718.step1.purchase.json, TD-TC-016718.step2.totals.json<br>TC-016738 → TD-TC-016738.step1.purchase.json, TD-TC-016738.step2.totals.json<br>TC-016757 → TD-TC-016757.step1.purchase.json, TD-TC-016757.step2.totals.json<br>TC-016778 → TD-TC-016778.step1.purchase.json, TD-TC-016778.step2.totals.json

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Totals Request device versions are generated placeholders)<br>`I-05`

</td>
<td align="left" valign="top">

**Totals Request device versions are generated placeholders.**<br><br>**What the validator reports:**<br>• The device version fields of the Totals Request are generated values: ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.<br><br>**Expected:** Use the versions of the certified device that runs the test.<br><br>**How to check:** Hardware/Software/Firmware Version hold random strings.<br><br>**Action:**<br>• Client to supply the versions of the certified device.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.379** (printed 13-46), Element 43 Hardware Version (Chapter 13): "Fixed length of four or eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=379>)<br>
**ATL105 2026-3, PDF p.407** (printed 13-74), Element 96 Software Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=407>)<br>
**ATL105 2026-3, PDF p.377** (printed 13-44), Element 39 Firmware Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=377>)<br><br>
**Detailed report:** [technical sheet, Defect 9](<ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md#d9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016619** (BR13_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-016619.step1.purchase.json`, `TD-TC-016619.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-016619.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5533370431121476`**<br>• **Card Discretionary Block Data** = **`31122011016353045410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-016619.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`** ⚠️<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Card Label** = **`CK  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br>• **Grand Total** = **`00001500`**<br><br>**What is awaited.** The device version fields of the Totals Request are generated values ⚠️<br>• **Where** = `TD-TC-016619.step2.totals.json -> Totals Data Segment`<br>• **Actual** = `L692CVBG, J6EXQRGV, M3JMLVG0` ⚠️<br>• **Expected** = Use the versions of the certified device that runs the test.<br><br>**Why:** ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r15"></a>15

</td>
<td align="left" valign="top">

**177 TCs** (validator rule `KB_DECLARED_STAND_IN`)<br>Reviewed by the AI: TC-016604 (CONFIRMED `c2f0e84f`), TC-016671 (CONFIRMED `d68ab701`)<br>TC-016604 to TC-016625 (22 TCs)<br>TC-016627 to TC-016648 (22 TCs)<br>TC-016650, TC-016651<br>TC-016653 to TC-016657 (5 TCs)<br>TC-016659 to TC-016663 (5 TCs)<br>TC-016665 to TC-016668 (4 TCs)<br>TC-016671 to TC-016683 (13 TCs)<br>TC-016685 to TC-016689 (5 TCs)<br>TC-016691 to TC-016695 (5 TCs)<br>TC-016697 to TC-016700 (4 TCs)<br>TC-016703<br>TC-016705 to TC-016709 (5 TCs)<br>TC-016711 to TC-016714 (4 TCs)<br>TC-016716<br>TC-016718 to TC-016721 (4 TCs)<br>TC-016724<br>TC-016726 to TC-016730 (5 TCs)<br>TC-016732 to TC-016736 (5 TCs)<br>TC-016738 to TC-016741 (4 TCs)<br>TC-016744<br>TC-016746 to TC-016750 (5 TCs)<br>TC-016752 to TC-016759 (8 TCs)<br>TC-016763, TC-016764<br>TC-016766 to TC-016770 (5 TCs)<br>TC-016772 to TC-016776 (5 TCs)<br>TC-016778 to TC-016781 (4 TCs)<br>TC-016784 to TC-016812 (29 TCs)<br>TC-016816<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value))<br>`I-12`

</td>
<td align="left" valign="top">

**Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value).**<br><br>**What the validator reports:**<br>• Declared stand-in (awaiting_client_value): Account Number: Declared stand-in: test_data_meta/TD-TC-016604.meta.json lists AccountNumber = '5560964278540875' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560964278540875'.<br><br>**Why it matters:** Declared stand-in: test_data_meta/TD-TC-016671.meta.json lists AccountNumber = '5568780988382206' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5568780988382206'.<br><br>**Expected:** Client to supply the value; recalculate the segment length when it is filled in.<br><br>**How to check:** Open the step's test_data_meta/&lt;file&gt;.meta.json: valueSubstitutions lists the field with kind awaiting_client_value; the test case lists it in awaiting_inputs.<br><br>**Action:**<br>• Client to supply the value; recalculate the segment length when it is filled in.<br><br>**AI review:** **CONFIRMED** for TC-016604 (`c2f0e84f`): Opened TD-TC-016604.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.; **CONFIRMED** for TC-016671 (`d68ab701`): Opened TD-TC-016671.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.<br><br>
**Detailed report:** [technical sheet, Defect 8](<ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md#d8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016604** (BR13_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-016604.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5560964278540875`** ⚠️<br>• **Card Discretionary Block Data** = **`27092015127333912110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is awaited.** Declared stand-in (awaiting_client_value): Account Number ⚠️<br>• **Where** = `TD-TC-016604.json -> Standard Message Data Segment -> AccountNumber`<br>• **Actual** = `5560964278540875` ⚠️<br>• **Expected** = Client to supply the value; recalculate the segment length when it is filled in.<br><br>**Why:** Declared stand-in: test_data_meta/TD-TC-016604.meta.json lists AccountNumber = '5560964278540875' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560964278540875'.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r16"></a>16

</td>
<td align="left" valign="top">

**All 178 TCs** by status (`status` field in `test_cases.jsonl`):<br>• **`pending_sme`**: **178**<br><br>Scenario mapping (`requirements_scenarios\business_scenarios.json`): `unconfirmed` 50; open SME questions: 13<br><br>Validator result: FAIL 177 · REVIEW 1

</td>
<td align="left" valign="top">

**Execution readiness blocker**

</td>
<td align="left" valign="top">

**None of the 178 test cases is marked ready to run; every test case waits for an SME decision on the scenario mapping.**<br><br>The generator gives every TC a **status**:<br>• **`pending_sme`** (178): the TC's scenario is not confirmed (`scenario_status` = `unconfirmed` on 178 TCs, `requires_sme` = true on 178). The generator's mapping of this BR's dimension pairs waits for an SME answer: `open_pair_questions.json` lists **13** questions (`program-entry_mode` 8, `txn_category-entry_mode` 5).<br><br>**Client inputs named in the TCs** (`awaiting_inputs`, TCs that name them):<br>• Segment 100 Account Number - awaiting a client-supplied value: 177<br>• Segment 100 Card Discretionary Block Data - data read from the card (p.371) of the client's test card, together with its Account Number: 177<br>• Terminal Identifier registered with BUYPASS (the merchant is a placeholder): 154<br>• Segment 111 Variable Information Length [3] - Table 006 length follows its awaited data: 45<br>• Segment 111 Variable Information [3] - Table 006: Table 006 Currency Code Information data from the client's test data (the layout gives no single spec value) - p.555…: 45<br>• Segment 111 Variable Information Length [4] - Table 006 length follows its awaited data: 20<br><br>**SME notes in the TCs** (`conformance_notes`): *"EMV AID for ECA_TELECHECK_SERVICE CHECK pending SME (SME-EMV-01)"* (57 TCs)<br><br>**Effect:** the run set is generated and validated, but almost none of it can be executed yet.<br><br>**Action:** the SME answers the open mapping questions (unblocks the `pending_sme` TCs), the client supplies the awaited values (rows 12-15), and the generator rechecks the blocked TCs.

</td>
<td align="left" valign="top">

**Test case:** **TC-016604** (BR13_TS1_TC4), the BR's first happy path<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-016604.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5560964278540875`**<br>• **Card Discretionary Block Data** = **`27092015127333912110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Why it cannot run yet.**<br>• `status` = `pending_sme`; `scenario_status` = `unconfirmed`; `requires_sme` = `true` ⚠️<br>• Open SME question for scenario `BR13_TS1`: `Q-program-entry_mode-CHECK-EMV_CONTACT` (pair `program-entry_mode`: *Check* × *EMV Contact Chip*) ⚠️<br>• Awaiting: *"Terminal Identifier of merchant M01 registered with the host (merchants.json terminal_id); JX41894821001 is a same-layout generated value"* ⚠️<br>• Awaiting: *"step 1: 100 Account Number - awaiting a client-supplied value"* ⚠️<br>• Awaiting: *"step 1: 100 Card Discretionary Block Data - data read from the card (p.371) of the client's test card, together with its Account Number"* ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r17"></a>17

</td>
<td align="left" valign="top">

**177 TCs** affected; **189 findings** (no test-data change for the rejected examples)<br>Validator rule → findings / TCs:<br>• `FIELD_78` (D-09/D-11) → 57 / 57<br>• `FIELD_105_13` (D-11) → 8 / 8<br>• `X_NEG_PREMISE` (C-02) → 4 / 4<br>• `MESSAGE_TYPE` (D-09/D-11) → 120 / 120

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(rules written for MasterCard Credit)

</td>
<td align="left" valign="top">

**The validator applies MasterCard Credit rules to this check BR, so these findings do not fit the card family under test.**<br><br>Validator result of this BR: FAIL 177 of 178 TCs (MasterCard Credit itself: FAIL 34 of 839). The rules concerned:<br>• **`FIELD_78`** expects Prompt Code card type 020 (Credit) on every request (row 18)<br>• **`FIELD_105_13`** expects the CC (MasterCard / Visa) bucket on every Totals Request (row 19)<br>• **`X_NEG_PREMISE`** checks the 'not supported' premise of negative tests against the credit card list (row 22)<br>• **`MESSAGE_TYPE`** accepts only Financial / EMV Financial Transaction Requests (row 20)<br><br>**Review:** the AI review rejected the reviewed example of each rule (rows named above). The other findings of the same rules were not reviewed one by one; they stay listed in the easy-read sheet. This is a validator limitation, not proof that every listed request is correct.<br><br>**Action (framework owners):** make these rules network-aware before the next run. **Don't raise them as test-data defects** without checking the card family's own rules.

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** network-specific validation<br><br>**Step 1: Which rules?** The 4 validator rules in column 2. ⚠️<br><br>**Step 2: What was checked.** One reviewed example per rule, rejected with the evidence in its own row.<br><br>**Step 3: What is missing.** The other findings of those rules were not reviewed one by one.<br><br>**Step 4: Action.** Read the rows named in the description, then check the remaining TCs of a rule only if the rule is made network-aware.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r18"></a>18

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-016604 → TD-TC-016604.json (REJECTED `abaed23e`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (52):**<br>TC-016605 to TC-016625 (21 TCs)<br>TC-016627 to TC-016648 (22 TCs)<br>TC-016650, TC-016784, TC-016785<br>TC-016791 to TC-016794 (4 TCs)<br>TC-016800, TC-016801<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-11`

</td>
<td align="left" valign="top">

**The card type belongs to this card family; 020 Credit is not required.**<br><br>The validator expects Prompt Code card type 020 (Credit) on every request; Appendix E-2b lists the sent card type in the network's own card family (debit, EBT, fleet, proprietary, stored value, check, loyalty).<br><br>**Conclusion:** An Appendix E-2b financial card type of the check family (041 is listed as '041 Certegy (Formerly Telecredit) Check'); not 020 Credit<br><br>**Specification check:**<br>
**compendium p.274** [AI review]: "041 Certegy (Formerly Telecredit) Check" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=274>)<br><br>
**Recorded reviews:** `abaed23e`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 5](<ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md#d5>) · [easy-read card 7](<ECA_TeleCheck_Service_Check_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016604** (BR13_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-016604.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 -> PromptCode -> CardType`<br><br>**Step 2: What the test data sends / setup.** `0041 (card type 041)` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-016604.json. The validator expects card type 020 (Credit) on every request, but this is an ECA TeleCheck Service Check test and Appendix E-2b lists 041 as a financial Prompt Code card type of the check family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** An Appendix E-2b financial card type of the check family (041 is listed as '041 Certegy (Formerly Telecredit) Check'); not 020 Credit

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r19"></a>19

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-016619 → TD-TC-016619.step1.purchase.json, TD-TC-016619.step2.totals.json (REJECTED `2cec9606`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (7):**<br>TC-016644 → TD-TC-016644.step1.purchase.json, TD-TC-016644.step2.totals.json<br>TC-016665 → TD-TC-016665.step1.purchase.json, TD-TC-016665.step2.totals.json<br>TC-016697 → TD-TC-016697.step1.purchase.json, TD-TC-016697.step2.totals.json<br>TC-016718 → TD-TC-016718.step1.purchase.json, TD-TC-016718.step2.totals.json<br>TC-016738 → TD-TC-016738.step1.purchase.json, TD-TC-016738.step2.totals.json<br>TC-016757 → TD-TC-016757.step1.purchase.json, TD-TC-016757.step2.totals.json<br>TC-016778 → TD-TC-016778.step1.purchase.json, TD-TC-016778.step2.totals.json

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-11`

</td>
<td align="left" valign="top">

**The totals card label matches this card family; the CC bucket does not apply.**<br><br>The validator expects the CC bucket of a MasterCard Credit card on every Totals Request; Section 9.2 lists the category that the reviewed label names (AO, TE, DS, DB, FL, PR, CK, EF).<br><br>**Conclusion:** 'CK' (Section 9.2 category of this flow), as sent<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.69** (printed 9-7) [AI review]: "CK Check" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=69>)<br><br>
**Recorded reviews:** `2cec9606`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 5](<ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md#d5>) · [easy-read card 8](<ECA_TeleCheck_Service_Check_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016619** (BR13_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-016619.step1.purchase.json`, `TD-TC-016619.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 105 -> CardLabel`<br><br>**Step 2: What the test data sends / setup.** `'CK'` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-016619.step1.purchase.json, TD-TC-016619.step2.totals.json. The totals request (line 20) uses the 'CK' category and check transactions, which Section 9.2 groups under 'CK'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** 'CK' (Section 9.2 category of this flow), as sent

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r20"></a>20

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-016671 → TD-TC-016671.json (REJECTED `c83c4235`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (6):**<br>TC-016676 → TD-TC-016676.json<br>TC-016678 → TD-TC-016678.json<br>TC-016681 → TD-TC-016681.json<br>TC-016807 → TD-TC-016807.json<br>TC-016808 → TD-TC-016808.json<br>TC-016812 → TD-TC-016812.json

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-09`

</td>
<td align="left" valign="top">

**ECA/TeleCheck service requests use their own message type.**<br><br>The validator accepts only Financial / EMV Financial Transaction Requests; Section 11.3 defines the ECA/TeleCheck service transaction request.<br><br>**Conclusion:** ECA/TeleCheck Service Transaction Request (as sent)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.173** (printed 11-13) [AI review]: "The ECA/ TeleCheck® Service Transaction Request contains three data sections" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=173>)<br><br>
**Recorded reviews:** `c83c4235`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 1](<ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md#d1>) · [easy-read card 2](<ECA_TeleCheck_Service_Check_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016671** (BR13_TS3_TC17)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture without Use Unique ID (Universal Unique Identifier not returned) → approved"*<br>**Goal:** Response / oracle check: Purchase/Capture without Table 028 Use Unique ID → Universal Unique Identifier not returned<br>**File:** `TD-TC-016671.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Message type (test data root)`<br><br>**Step 2: What the test data sends / setup.** `ECA/TeleCheck Service Transaction Request` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-016671.json. The validator accepts only 'Financial Transaction Request' or 'EMV Financial Transaction Request', but this is a test of ECA TeleCheck Service Check and Section 11.3 defines a separate ECA/TeleCheck service transaction request for it, so the message type is right and is not a second violation.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** ECA/TeleCheck Service Transaction Request (as sent)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r21"></a>21

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-016665 → TD-TC-016665.step1.purchase.json, TD-TC-016665.step2.totals.json (REJECTED `e290cebe`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (5):**<br>TC-016697 → TD-TC-016697.step1.purchase.json, TD-TC-016697.step2.totals.json<br>TC-016718 → TD-TC-016718.step1.purchase.json, TD-TC-016718.step2.totals.json<br>TC-016738 → TD-TC-016738.step1.purchase.json, TD-TC-016738.step2.totals.json<br>TC-016757 → TD-TC-016757.step1.purchase.json, TD-TC-016757.step2.totals.json<br>TC-016778 → TD-TC-016778.step1.purchase.json, TD-TC-016778.step2.totals.json

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-01`

</td>
<td align="left" valign="top">

**A check-service purchase adds its amount to the totals.**<br><br>The validator counts the ECA/TeleCheck service purchase as $0.00; Section 9.2 adds a purchase's dollar amount to its category and the grand total, which is what the file sends.<br><br>**Conclusion:** Count 00001, amount 00001500, grand total 00001500 for this flow (as sent)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.70** (printed 9-8) [AI review]: "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br><br>
**Recorded reviews:** `e290cebe`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 2](<ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md#d2>) · [easy-read card 4](<ECA_TeleCheck_Service_Check_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016665** (BR13_TS3_TC13)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-016665.step1.purchase.json`, `TD-TC-016665.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 105 -> totals`<br><br>**Step 2: What the test data sends / setup.** `CK count 00001, amount 00001500, grand total 00001500` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened all 2 requests and sidecars and recomputed the Section 9.2 effect (step1 type 0 purchase 1500): the file's totals (count 00001, amount 00001500, grand total 00001500) match it. The validator counts the ECA/TeleCheck Service Transaction Request as $0.00, but a Purchase/Capture adds its dollar amount to its category and the grand total.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** Count 00001, amount 00001500, grand total 00001500 for this flow (as sent)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r22"></a>22

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-016678 → TD-TC-016678.json (REJECTED `7393cf83`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (3):**<br>TC-016807 → TD-TC-016807.json<br>TC-016808 → TD-TC-016808.json<br>TC-016812 → TD-TC-016812.json

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`C-02`

</td>
<td align="left" valign="top">

**The 'not supported' premise of the negative test is grounded for this card family.**<br><br>The validator checks the premise against the credit card list of Section 10.1.2; the card family's own list of supported transactions does not include the transaction under test.<br><br>**Conclusion:** Keep the negative test: Mail/Phone Reversal is not a supported check transaction<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.130** (printed 10-53) [AI review]: "The following transaction is supported for check processing:" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=130>)<br><br>
**Recorded reviews:** `7393cf83`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 3](<ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md#d3>) · [easy-read card 5](<ECA_TeleCheck_Service_Check_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016678** (BR13_TS3_TC24)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 ECA/ TeleCheck Service Check card (transaction not supported) → declined<br>**File:** `TD-TC-016678.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Test objective (negative premise)`<br><br>**Step 2: What the test data sends / setup.** `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 ECA/ TeleCheck Service Check card (transaction not supp` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened TD-TC-016678.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of ECA TeleCheck Service Check: the check list of supported transactions does not include Mail/Phone Reversal, so the negative premise is grounded.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** Keep the negative test: Mail/Phone Reversal is not a supported check transaction

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r23"></a>23

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-016815 → TD-TC-016815.json (REJECTED `90b49cdf`)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`C-07`

</td>
<td align="left" valign="top">

**The 'different terminal' is an environment value, not a test-data defect.**<br><br>The second terminal of a different-terminal test is generated; the recorded BA/dev decision classes it as an environment value assigned by BUYPASS. Where Segment 100 is deliberately omitted there is no terminal at all.<br><br>**Conclusion:** Do not infer a different generated terminal from an omitted segment<br><br>
**Recorded reviews:** `90b49cdf`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 6](<ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md#d6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016815** (BR13_TS2_TC2)<br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture required Standard Message Data Segment omitted → declined"*<br>**Goal:** required segment 100 Standard Message Data Segment omitted<br>**File:** `TD-TC-016815.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 -> TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `Segment 100 omitted; no TerminalIdentifier` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened TD-TC-016815.json. The negative objective (required segment 100 Standard Message Data Segment omitted) omits Segment 100; the finding's empty value comes from that design, not from an unregistered terminal. The recorded C-07 filter also treats the generated terminal as an environment value, not a test-data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** Do not infer a different generated terminal from an omitted segment

</td>
</tr>
</tbody>
</table>
