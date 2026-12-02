# Run Set 27-11-2026: Defect Sheet (BR14 Moneris (Canada) Credit, ATL105 2026-4)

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

[`65_BR_dump_27_11\moneris_canada_credit\test_cases\test_cases.jsonl`](<../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl>) (476 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

[`65_BR_dump_27_11\moneris_canada_credit\test_data`](<../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data>) (836 files)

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

`atl105-full-generated-1d0704b14a` (business requirement **BR14**, Credit card family; generator run `20261127T140204857886Z`, state `CANDIDATE`, dimension mapping `candidate`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

[Moneris_(Canada)_Credit_Defect_Demo_Sheet.md](<Moneris_(Canada)_Credit_Defect_Demo_Sheet.md>) (technical sheet) · [Moneris_(Canada)_Credit_Defect_Sheet_Easy_Read.md](<Moneris_(Canada)_Credit_Defect_Sheet_Easy_Read.md>) (easy-read sheet)

</td>
</tr>
<tr>
<td align="left" valign="top">

Validation

</td>
<td align="left" valign="top">

`atl105_kb.py validate-run`, run key `moneris_canada_credit:main:20261130-171101-775568`: BLOCKED 129 · FAIL 347; AI review: 18 recorded results (CONFIRMED 8 · NEEDS_SME 6 · COMPLIANT 2 · REJECTED 2); `finalize` citation problems: 0

</td>
</tr>
</tbody>
</table>

**How to read the example test data:** a test-data file is the request message sent to BUYPASS. It is built from **segments** (numbered blocks such as **Segment 100** Standard Message, **Segment 111** Variable Information and **Segment 130** EMV chip data). **Segment 111** holds small **tables**. Each table has a **Table ID** (`VariableInformationIndicator`), a **Length** (`VariableInformationLength`) and the **Data** (`VariableInformation`). The test data of this BR uses **Segment 100** Standard Message, **Segment 102** Product Code, **Segment 105** Totals, **Segment 111** Variable Information, **Segment 135** Moneris Data (Request). The **Prompt Code** is the transaction type (Appendix G) plus the card type (Appendix E-2b); a **Totals Request** is **Segment 105** with one bucket per **Card Label**.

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

**Test data defects**: the message itself breaks the spec (confirmed by the AI review, or reported by the validator and still to be confirmed)

</td>
<td align="left" valign="top">

Generator team fixes the test data

</td>
</tr>
<tr>
<td align="left" valign="top">

5-6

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

7-9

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

10-20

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

21-23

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

**Coverage of the main report:** every section of [Moneris_(Canada)_Credit_Defect_Demo_Sheet.md](<Moneris_(Canada)_Credit_Defect_Demo_Sheet.md>) and every card of [Moneris_(Canada)_Credit_Defect_Sheet_Easy_Read.md](<Moneris_(Canada)_Credit_Defect_Sheet_Easy_Read.md>) has a row here.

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

§ Purpose and scope: readiness of the 476 TCs (327 `needs_client_input`, 90 `pending_sme`, 46 `requires_review`, 13 `blocked_verification`)

</td>
<td align="left" valign="top">

20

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

19

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 1: Follow-on steps send the keyed card's expiry as MMYY instead of YYMM (`D-16`; 196 TCs)

</td>
<td align="left" valign="top">

2

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 2: Other negative tests that break a second rule besides the one under test (`D-09`; 5 TCs)

</td>
<td align="left" valign="top">

11

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 3: Card read from the chip or stripe, but the card data is only an MMYY expiry (`D-13`; 262 TCs)

</td>
<td align="left" valign="top">

1

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 4: Totals Request does not match the transactions of the flow (`D-01`; 17 TCs)

</td>
<td align="left" valign="top">

3

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 5: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready (`I-01`; 475 TCs)

</td>
<td align="left" valign="top">

17

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 6: Test data does not meet a rule check written in its own test case (`D-07`; 13 TCs)

</td>
<td align="left" valign="top">

4

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 7: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) (`D-11`; 6 TCs)

</td>
<td align="left" valign="top">

22

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 8: 'Different terminal' negative tests use a terminal BUYPASS does not know (`C-07`; 30 TCs)

</td>
<td align="left" valign="top">

23

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 9: Mail/Phone Authorization Only completed with Transaction Type 6 - the code is to be confirmed (`S-05`; 5 TCs)

</td>
<td align="left" valign="top">

15

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 10: Expected Response Code not stated for a step, or several codes accepted (`C-04`; 175 TCs)

</td>
<td align="left" valign="top">

10

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 11: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (`I-12`; 476 TCs)

</td>
<td align="left" valign="top">

19

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 12: Totals Request device versions are generated placeholders (`I-05`; 45 TCs)

</td>
<td align="left" valign="top">

18

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 13: Totals: Authorization Only (AO) bucket after the flow (`S-02`; 6 TCs)

</td>
<td align="left" valign="top">

14

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 14: Other points to confirm (`S-05`; 26 TCs)

</td>
<td align="left" valign="top">

12

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 15: Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts (`S-06`; 5 TCs)

</td>
<td align="left" valign="top">

16

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 16: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (`Q-03, Q-04`; 55 TCs)

</td>
<td align="left" valign="top">

5-6

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Not defects (shown so they are not raised again)

</td>
<td align="left" valign="top">

No defect row: 1 × Information, 3 × Intended violation of a negative test (correct), 1 × AI validator rule not applicable - value checked and correct in the sheet's examples; validator groups `INFO` 257 TC findings, `N-01` 71 TC findings, `V-01` 74 TC findings (N-01 = intended violation of a negative test, INFO = information, V-01 = rule not applicable)

</td>
</tr>
<tr>
<td align="left" valign="top">

§ AI review (Copilot): 18 recorded results

</td>
<td align="left" valign="top">

CONFIRMED 8 (rows 1-4, 12, 19); NEEDS_SME 6 (rows 10-11, 13-16); COMPLIANT 2 (no defect; listed in the technical sheet); REJECTED 2 (rows 22-23)

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 1: Follow-on steps send the keyed card's expiry as MMYY instead of YYMM (`D-16`)

</td>
<td align="left" valign="top">

2

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 2: Card read from the chip or stripe, but the card data is only an MMYY expiry (`D-13`)

</td>
<td align="left" valign="top">

1

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 3: Totals Request does not match the transactions of the flow (`D-01`)

</td>
<td align="left" valign="top">

3

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 4: Test data does not meet a rule check written in its own test case (`D-07`)

</td>
<td align="left" valign="top">

4

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 5: Other negative tests that break a second rule besides the one under test (`D-09`)

</td>
<td align="left" valign="top">

11

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 6: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) (`D-11`)

</td>
<td align="left" valign="top">

22

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 7: Other points to confirm (`S-05`)

</td>
<td align="left" valign="top">

12

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 8: Expected Response Code not stated for a step, or several codes accepted (`C-04`)

</td>
<td align="left" valign="top">

10

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 9: The quote cited for p.87 comes from an unrelated section (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context) (`Q-04`)

</td>
<td align="left" valign="top">

5

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 10: The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context) (`Q-03`)

</td>
<td align="left" valign="top">

6

</td>
</tr>
<tr>
<td align="left" valign="top">

Generator coverage report (`test_cases\coverage_report.json`)

</td>
<td align="left" valign="top">

7-9

</td>
</tr>
<tr>
<td align="left" valign="top">

Scenario mapping and SME questions (`requirements_scenarios\`)

</td>
<td align="left" valign="top">

20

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

**262 TCs**<br>TC-016817, TC-016818<br>TC-016820 to TC-016824 (5 TCs)<br>TC-016826 to TC-016829 (4 TCs)<br>TC-016832 to TC-016836 (5 TCs)<br>TC-016838, TC-016839<br>TC-016841 to TC-016854 (14 TCs)<br>TC-016857 to TC-016859 (3 TCs)<br>TC-016861 to TC-016865 (5 TCs)<br>TC-016867 to TC-016870 (4 TCs)<br>TC-016873 to TC-016877 (5 TCs)<br>TC-016879 to TC-016894 (16 TCs)<br>TC-016897, TC-016977<br>TC-016979 to TC-016983 (5 TCs)<br>TC-016985 to TC-016988 (4 TCs)<br>TC-016991 to TC-016995 (5 TCs)<br>TC-016997 to TC-017012 (16 TCs)<br>TC-017015<br>TC-017032 to TC-017051 (20 TCs)<br>TC-017055 to TC-017072 (18 TCs)<br>TC-017118 to TC-017135 (18 TCs)<br>TC-017154, TC-017155<br>TC-017157 to TC-017164 (8 TCs)<br>TC-017167 to TC-017174 (8 TCs)<br>TC-017195 to TC-017201 (7 TCs)<br>TC-017204, TC-017205, TC-017208, TC-017209, TC-017220, TC-017221<br>TC-017224, TC-017226, TC-017232, TC-017234, TC-017236, TC-017242<br>TC-017244, TC-017245, TC-017247, TC-017248, TC-017256, TC-017257<br>TC-017259, TC-017261, TC-017267, TC-017269, TC-017270<br>TC-017273 to TC-017277 (5 TCs)<br>TC-017279 to TC-017282 (4 TCs)<br>TC-017284 to TC-017287 (4 TCs)<br>TC-017289 to TC-017299 (11 TCs)<br>TC-017301 to TC-017309 (9 TCs)<br>TC-017311 to TC-017319 (9 TCs)<br>TC-017321 to TC-017324 (4 TCs)<br>TC-017326 to TC-017329 (4 TCs)<br>TC-017331 to TC-017334 (4 TCs)<br>TC-017336, TC-017338, TC-017339, TC-017341, TC-017342, TC-017346<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(The card data of a card-read request is only a 4-digit expiry instead of the Track 2 data)<br>`D-13`

</td>
<td align="left" valign="top">

**The card data of a card-read request is only a 4-digit expiry instead of the Track 2 data.**<br><br>'0629' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.<br><br>**Why (AI review):** Opened TD-TC-016817.step1.purchase.json (line 15). Entry mode 90 declares a magnetic-stripe read with full track data, so Card Discretionary Block Data must hold the Track 2 data after the separator; the file sends only the 4 digits 0629, with no service code, and the value is not declared as a stand-in.<br><br>**Review:** ❌ confirmed by the AI review on TC-016817 (result `9393ad5e`, high confidence); the other 261 listed TCs carry the same validator finding and were not reviewed one by one.<br><br>**Fix:** The Track 2 data after the separator: expiry YYMM, service code and discretionary data of the swiped card<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)<br>
**ELEM-A-RULE-010** (compendium p.79) [AI review]: "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=79)<br>
**ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=79)<br>
**ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=80)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=59)<br><br>
**Detailed report:** [easy-read card 2](<Moneris_(Canada)_Credit_Defect_Sheet_Easy_Read.md#p2>) · [technical sheet, Defect 3](<Moneris_(Canada)_Credit_Defect_Demo_Sheet.md#d3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016817** (BR14_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-016817.step1.purchase.json`, `TD-TC-016817.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-016817.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 135). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5568560259207989`**<br>• **Card Discretionary Block Data** = **`0629`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`033`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br>• **Moneris Data Segment (Request) (Segment 135)**, Length **empty**<br>• **Segment Length Indicator** = **`012`**<br>• **Moneris Data** = **`001`**<br><br>**Step 2 file: `TD-TC-016817.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 135). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `020`<br>• **Account Number** = **`5568560259207989`**<br>• **Card Discretionary Block Data** = **`0629`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`MNG7MV`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br>• **Moneris Data Segment (Request) (Segment 135)**, Length **empty**<br>• **Segment Length Indicator** = **`012`**<br>• **Moneris Data** = **`001`**<br><br>**What is wrong.** '0629' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. ❌<br>• **Actual** = `0629` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.<br><br>**Check by hand:** step 1, [TD-TC-016817.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step1.purchase.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r2"></a>2

</td>
<td align="left" valign="top">

**196 TCs**<br>TC-016817<br>TC-016832 to TC-016835 (4 TCs)<br>TC-016841 to TC-016843 (3 TCs)<br>TC-016845 to TC-016851 (7 TCs)<br>TC-016873 to TC-016876 (4 TCs)<br>TC-016881 to TC-016883 (3 TCs)<br>TC-016885 to TC-016891 (7 TCs)<br>TC-016912 to TC-016915 (4 TCs)<br>TC-016921 to TC-016923 (3 TCs)<br>TC-016925 to TC-016931 (7 TCs)<br>TC-016952 to TC-016955 (4 TCs)<br>TC-016960 to TC-016962 (3 TCs)<br>TC-016964 to TC-016970 (7 TCs)<br>TC-016991 to TC-016994 (4 TCs)<br>TC-016999 to TC-017001 (3 TCs)<br>TC-017003 to TC-017009 (7 TCs)<br>TC-017016<br>TC-017018 to TC-017021 (4 TCs)<br>TC-017023 to TC-017028 (6 TCs)<br>TC-017032, TC-017035, TC-017036, TC-017039, TC-017041, TC-017042<br>TC-017045<br>TC-017047 to TC-017049 (3 TCs)<br>TC-017056, TC-017057, TC-017060, TC-017062, TC-017063, TC-017066<br>TC-017068 to TC-017070 (3 TCs)<br>TC-017077, TC-017078, TC-017081, TC-017083, TC-017084, TC-017087<br>TC-017089 to TC-017091 (3 TCs)<br>TC-017098, TC-017099, TC-017102, TC-017104, TC-017105, TC-017108<br>TC-017110 to TC-017112 (3 TCs)<br>TC-017119, TC-017120, TC-017123, TC-017125, TC-017126, TC-017129<br>TC-017131 to TC-017133 (3 TCs)<br>TC-017140, TC-017141, TC-017144<br>TC-017146 to TC-017148 (3 TCs)<br>TC-017159 to TC-017163 (5 TCs)<br>TC-017167<br>TC-017169 to TC-017173 (5 TCs)<br>TC-017178 to TC-017182 (5 TCs)<br>TC-017187 to TC-017191 (5 TCs)<br>TC-017196 to TC-017200 (5 TCs)<br>TC-017245, TC-017248, TC-017251, TC-017254, TC-017257<br>TC-017275 to TC-017277 (3 TCs)<br>TC-017280 to TC-017282 (3 TCs)<br>TC-017285 to TC-017287 (3 TCs)<br>TC-017289, TC-017292, TC-017294, TC-017297, TC-017299, TC-017302<br>TC-017304, TC-017307, TC-017309, TC-017312, TC-017314, TC-017317<br>TC-017319<br>TC-017322 to TC-017324 (3 TCs)<br>TC-017327 to TC-017329 (3 TCs)<br>TC-017332 to TC-017334 (3 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(A follow-on step repeats the keyed expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**A follow-on step repeats the keyed expiry as MMYY instead of YYMM.**<br><br>Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0629' (June 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2906'; the file repeats '0629', which read as YYMM is month '29' - not a valid month.<br><br>**Why (AI review):** Opened TD-TC-016817.step1.purchase.json and TD-TC-016817.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0629) and repeats 0629, which read in the storage format YYMM is month 29 - not a valid month. The credit card track support requirements give follow-on card data as the Account Number and the expiry in YYMM; the sidecar itself asks for the expiry as YYMM, and a declared stand-in must still be format-valid.<br><br>**Review:** ❌ confirmed by the AI review on TC-016817 (result `55a77e61`, high confidence); the other 195 listed TCs carry the same validator finding and were not reviewed one by one.<br><br>**Fix:** 2906 (expiry as YYMM in the follow-on)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)<br>
**ATL105 2026-3, PDF p.92** [AI review]: "followed by the 4 digit Expiration Date (Storage format – YYMM)" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=59)<br><br>
**Detailed report:** [easy-read card 1](<Moneris_(Canada)_Credit_Defect_Sheet_Easy_Read.md#p1>) · [technical sheet, Defect 1](<Moneris_(Canada)_Credit_Defect_Demo_Sheet.md#d1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016817** (BR14_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-016817.step1.purchase.json`, `TD-TC-016817.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-016817.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 135). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5568560259207989`**<br>• **Card Discretionary Block Data** = **`0629`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`033`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br>• **Moneris Data Segment (Request) (Segment 135)**, Length **empty**<br>• **Segment Length Indicator** = **`012`**<br>• **Moneris Data** = **`001`**<br><br>**Step 2 file: `TD-TC-016817.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 135). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `020`<br>• **Account Number** = **`5568560259207989`**<br>• **Card Discretionary Block Data** = **`0629`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`MNG7MV`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br>• **Moneris Data Segment (Request) (Segment 135)**, Length **empty**<br>• **Segment Length Indicator** = **`012`**<br>• **Moneris Data** = **`001`**<br><br>**What is wrong.** Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0629' (June 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2906'; the file repeats '0629', which read as YYMM is month '29' - not a valid month. ❌<br>• **Actual** = `0629` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `2906` - the expiry as YYMM (the original's MMYY `0629` with month and year swapped), as every follow-on transaction sends it.<br><br>**Check by hand:** step 2, [TD-TC-016817.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step2.reversal.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r3"></a>3

</td>
<td align="left" valign="top">

**17 TCs**<br>TC-017050 → TD-TC-017050.step1.auth-only.json, TD-TC-017050.step2.completion.json, TD-TC-017050.step3.totals.json<br>TC-017051 → TD-TC-017051.step1.auth-only.json, TD-TC-017051.step2.totals.json<br>TC-017071 → TD-TC-017071.step1.auth-only.json, TD-TC-017071.step2.completion.json, TD-TC-017071.step3.totals.json<br>TC-017072 → TD-TC-017072.step1.auth-only.json, TD-TC-017072.step2.totals.json<br>TC-017092 → TD-TC-017092.step1.auth-only.json, TD-TC-017092.step2.completion.json, TD-TC-017092.step3.totals.json<br>TC-017093 → TD-TC-017093.step1.auth-only.json, TD-TC-017093.step2.totals.json<br>TC-017113 → TD-TC-017113.step1.auth-only.json, TD-TC-017113.step2.completion.json, TD-TC-017113.step3.totals.json<br>TC-017114 → TD-TC-017114.step1.auth-only.json, TD-TC-017114.step2.totals.json<br>TC-017134 → TD-TC-017134.step1.auth-only.json, TD-TC-017134.step2.completion.json, TD-TC-017134.step3.totals.json<br>TC-017135 → TD-TC-017135.step1.auth-only.json, TD-TC-017135.step2.totals.json<br>TC-017149 → TD-TC-017149.step1.moto-auth-only.json, TD-TC-017149.step2.completion.json, TD-TC-017149.step3.totals.json<br>TC-017150 → TD-TC-017150.step1.moto-auth-only.json, TD-TC-017150.step2.totals.json<br>TC-017163 → TD-TC-017163.step1.return.json, TD-TC-017163.step2.void-return.json, TD-TC-017163.step3.totals.json<br>TC-017173 → TD-TC-017173.step1.return.json, TD-TC-017173.step2.void-return.json, TD-TC-017173.step3.totals.json<br>TC-017182 → TD-TC-017182.step1.return.json, TD-TC-017182.step2.void-return.json, TD-TC-017182.step3.totals.json<br>TC-017191 → TD-TC-017191.step1.return.json, TD-TC-017191.step2.void-return.json, TD-TC-017191.step3.totals.json<br>TC-017200 → TD-TC-017200.step1.return.json, TD-TC-017200.step2.void-return.json, TD-TC-017200.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(The final totals do not add up the approved transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**The final totals do not add up the approved transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Why (AI review):** Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation.<br><br>**Review:** ❌ confirmed by the AI review on TC-017050 (result `fea98f20`, high confidence); the other 16 listed TCs carry the same validator finding and were not reviewed one by one.<br><br>**Fix:** count 00001, amount 00001500, grand total 00001500 for this flow<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234)<br>
**ATL105 2026-3, PDF p.232** (printed 12-18): definition of Segment 105 12.6 Totals Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=232)<br>
**CODE-RULE-052** (compendium p.292) [AI review]: "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=292)<br>
**CODE-RULE-052** (compendium p.292): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=292)<br>
**CODE-RULE-053** (compendium p.292): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=292)<br>
**SEG-RULE-058** (compendium p.39): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=39)<br>
**SEG-RULE-059** (compendium p.39): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=39)<br><br>
**Detailed report:** [easy-read card 3](<Moneris_(Canada)_Credit_Defect_Sheet_Easy_Read.md#p3>) · [technical sheet, Defect 4](<Moneris_(Canada)_Credit_Defect_Demo_Sheet.md#d4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017050** (BR14_TS7_TC21)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-017050.step1.auth-only.json`, `TD-TC-017050.step2.completion.json`, `TD-TC-017050.step3.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-017050.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 135). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `3` + `020`<br>• **Account Number** = **`5568872320821429`**<br>• **Card Discretionary Block Data** = **`0327`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• **Moneris Data Segment (Request) (Segment 135)**, Length **empty**<br>• **Segment Length Indicator** = **`012`**<br>• **Moneris Data** = **`001`**<br><br>**Step 2 file: `TD-TC-017050.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 135). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5568872320821429`**<br>• **Card Discretionary Block Data** = **`0327`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`AJO2UF`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• **Moneris Data Segment (Request) (Segment 135)**, Length **empty**<br>• **Segment Length Indicator** = **`012`**<br>• **Moneris Data** = **`001`**<br><br>**Step 3 file: `TD-TC-017050.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Card Label** = **`CC  `**<br>• **Card Type Total Count** = **`00001`** ✅ (matches the expected value)<br>• **Card Type Total Amount** = **`00000000`** ❌<br>• **Grand Total** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-017050.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step3.totals.json#L5) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r4"></a>4

</td>
<td align="left" valign="top">

**13 TCs**<br>TC-016844 → TD-TC-016844.step1.purchase.json, TD-TC-016844.step2.split-tender.json<br>TC-016884 → TD-TC-016884.step1.purchase.json, TD-TC-016884.step2.split-tender.json<br>TC-016924 → TD-TC-016924.step1.purchase.json, TD-TC-016924.step2.split-tender.json<br>TC-016963 → TD-TC-016963.step1.purchase.json, TD-TC-016963.step2.split-tender.json<br>TC-017002 → TD-TC-017002.step1.purchase.json, TD-TC-017002.step2.split-tender.json<br>TC-017046 → TD-TC-017046.step1.auth-only.json, TD-TC-017046.step2.split-tender.json<br>TC-017067 → TD-TC-017067.step1.auth-only.json, TD-TC-017067.step2.split-tender.json<br>TC-017088 → TD-TC-017088.step1.auth-only.json, TD-TC-017088.step2.split-tender.json<br>TC-017109 → TD-TC-017109.step1.auth-only.json, TD-TC-017109.step2.split-tender.json<br>TC-017130 → TD-TC-017130.step1.auth-only.json, TD-TC-017130.step2.split-tender.json<br>TC-017298 → TD-TC-017298.step1.auth-only.json, TD-TC-017298.step2.split-tender.json<br>TC-017308 → TD-TC-017308.step1.auth-only.json, TD-TC-017308.step2.split-tender.json<br>TC-017318 → TD-TC-017318.step1.auth-only.json, TD-TC-017318.step2.split-tender.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(The test data contradicts the test case's own rule check)<br>`D-07`

</td>
<td align="left" valign="top">

**The test data contradicts the test case's own rule check.**<br><br>The test case asserts 'split tender: a different form of payment pays the remaining balance (p.84, p.87)' (value_differs_from_step, expect hold), but in the test data: Account Number step 2 '5533053771255365' vs step 1 '5533053771255365'.<br><br>**Why (AI review):** Opened TD-TC-016844.step1.purchase.json, TD-TC-016844.step2.split-tender.json. The test case's own rule check says a different form of payment pays the remaining balance, but step 2 sends the same Account Number as step 1.<br><br>**Review:** ❌ confirmed by the AI review on TC-016844 (result `67565e21`, high confidence); the other 12 listed TCs carry the same validator finding and were not reviewed one by one.<br><br>**Fix:** A different card (form of payment) for the remaining balance<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [easy-read card 4](<Moneris_(Canada)_Credit_Defect_Sheet_Easy_Read.md#p4>) · [technical sheet, Defect 6](<Moneris_(Canada)_Credit_Defect_Demo_Sheet.md#d6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016844** (BR14_TS1_TC22)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved"*<br>**Goal:** Valid flow: Purchase/Capture partly paid → remaining balance on a second card (split payment)<br>**File:** `TD-TC-016844.step1.purchase.json`, `TD-TC-016844.step2.split-tender.json`, status `blocked_verification`<br><br>**Step 1 file: `TD-TC-016844.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 135). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5533053771255365`**<br>• **Card Discretionary Block Data** = **`0928`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• **Moneris Data Segment (Request) (Segment 135)**, Length **empty**<br>• **Segment Length Indicator** = **`012`**<br>• **Moneris Data** = **`001`**<br><br>**Step 2 file: `TD-TC-016844.step2.split-tender.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 135). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`071`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5533053771255365`**<br>• **Card Discretionary Block Data** = **`0928`**<br>• **Nonfuel Amount** = **`750`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• **Moneris Data Segment (Request) (Segment 135)**, Length **empty**<br>• **Segment Length Indicator** = **`012`**<br>• **Moneris Data** = **`001`**<br><br>**What is wrong.** The test case asserts 'split tender: a different form of payment pays the remaining balance (p.84, p.87)' (value_differs_from_step, expect hold), but in the test data: Account Number step 2 '5533053771255365' vs step 1 '5533053771255365'. ❌<br>• **Actual** = `rule_checks SPLIT-TENDER-CARD-B (step 2)` = `null` ❌<br>• **Expected** = Correct the test data (or the rule check) so that the assertion holds.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 22](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L22)) → `rule_checks SPLIT-TENDER-CARD-B (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r5"></a>5

</td>
<td align="left" valign="top">

**31 TCs**<br>TC-016843, TC-016844, TC-016848, TC-016883, TC-016884, TC-016888<br>TC-016923, TC-016924, TC-016928, TC-016962, TC-016963, TC-016967<br>TC-017001, TC-017002, TC-017006, TC-017045, TC-017046, TC-017066<br>TC-017067, TC-017087, TC-017088, TC-017108, TC-017109, TC-017129<br>TC-017130, TC-017297, TC-017298, TC-017307, TC-017308, TC-017317<br>TC-017318<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 quote cited in the test case comes from an unrelated section)<br>`Q-04`

</td>
<td align="left" valign="top">

**The ATL105 quote cited in the test case comes from an unrelated section.**<br><br>**What the checker reports:** The quote is word-for-word, but it comes from Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service), 2026-4 PDF p.87 (printed 10-8); that section is about FSA/HRA healthcare benefit cards.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Cite Section 10.1.2.1 Partial Approval Transaction, 2026-4 PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.85** (printed 10-8), Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service): "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=85)<br>
**ATL105 2026-3, PDF p.82** (printed 10-5), Section 10.1.2.1 Partial Approval Transaction: "Approved Amount (Element No. 6) contains the approved partial amount, and the POS device must prompt for payment of the remaining balance due on the sale." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=82)<br><br>
**Detailed report:** [easy-read card 9](<Moneris_(Canada)_Credit_Defect_Sheet_Easy_Read.md#p9>) · [technical sheet, Defect 16](<Moneris_(Canada)_Credit_Defect_Demo_Sheet.md#d16>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016843** (BR14_TS1_TC21)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved"*<br>**Goal:** Valid flow: Purchase/Capture partially approved → Purchase Reversal for the approved amount<br>**File:** `TD-TC-016843.step1.purchase.json`, `TD-TC-016843.step2.void.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-016843.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 135). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5532784631262933`**<br>• **Card Discretionary Block Data** = **`0927`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• **Moneris Data Segment (Request) (Segment 135)**, Length **empty**<br>• **Segment Length Indicator** = **`012`**<br>• **Moneris Data** = **`001`**<br><br>**Step 2 file: `TD-TC-016843.step2.void.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 135). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`077`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `020`<br>• **Account Number** = **`5532784631262933`**<br>• **Card Discretionary Block Data** = **`0927`**<br>• **Nonfuel Amount** = **`750`**<br>• **Approval Number** = **`PT9Q5E`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• **Moneris Data Segment (Request) (Segment 135)**, Length **empty**<br>• **Segment Length Indicator** = **`012`**<br>• **Moneris Data** = **`001`**<br><br>**What the checker reports.** The quote is word-for-word, but it comes from Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service), 2026-4 PDF p.87 (printed 10-8); that section is about FSA/HRA healthcare benefit cards. ⚠️<br>• **Actual** = `spec_basis[1]` = p.87: "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." ⚠️<br>• **Expected** = Cite Section 10.1.2.1 Partial Approval Transaction, 2026-4 PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 21](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L21)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r6"></a>6

</td>
<td align="left" valign="top">

**24 TCs**<br>TC-016818 → TD-TC-016818.json<br>TC-016826 → TD-TC-016826.json<br>TC-016836 → TD-TC-016836.json<br>TC-016859 → TD-TC-016859.json<br>TC-016867 → TD-TC-016867.json<br>TC-016877 → TD-TC-016877.json<br>TC-016898 → TD-TC-016898.json<br>TC-016906 → TD-TC-016906.json<br>TC-016916 → TD-TC-016916.json<br>TC-016938 → TD-TC-016938.json<br>TC-016946 → TD-TC-016946.json<br>TC-016956 → TD-TC-016956.json<br>TC-016977 → TD-TC-016977.json<br>TC-016985 → TD-TC-016985.json<br>TC-016995 → TD-TC-016995.json<br>TC-017336 → TD-TC-017336.json<br>TC-017337 → TD-TC-017337.json<br>TC-017338 → TD-TC-017338.json<br>TC-017339 → TD-TC-017339.json<br>TC-017340 → TD-TC-017340.json<br>TC-017341 → TD-TC-017341.json<br>TC-017342 → TD-TC-017342.json<br>TC-017344 → TD-TC-017344.json<br>TC-017346 → TD-TC-017346.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 quote cited in the test case is not word for word on its page)<br>`Q-03`

</td>
<td align="left" valign="top">

**The ATL105 quote cited in the test case is not word for word on its page.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [easy-read card 10](<Moneris_(Canada)_Credit_Defect_Sheet_Easy_Read.md#p10>) · [technical sheet, Defect 16](<Moneris_(Canada)_Credit_Defect_Demo_Sheet.md#d16>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016818** (BR14_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-016818.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 135). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5560936746036165`**<br>• **Card Discretionary Block Data** = **`0627`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 4: Segment 135 (Moneris (Request)), Length (empty).**<br>• **Segment Length Indicator** = **`012`**<br>• **Moneris Data** = **`001`**<br><br>**What the checker reports.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[11]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L2)) → `spec_basis[11]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r7"></a>7

</td>
<td align="left" valign="top">

**No TC exists** for these codes<br>Source: `moneris_canada_credit\test_cases\coverage_report.json` →<br>• `dimension_codes.entry_mode.missing` = `80`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(spec values never tested)

</td>
<td align="left" valign="top">

**POS entry mode `80` is expected but never used by a positive test case.**<br><br>The generator's own coverage report lists, per dimension, the codes it **expects** for this BR and the codes that appear **in a positive** test:<br>• **POS entry modes** (Appendix J, compendium p.280): expects 7, positive tests use 6; missing: **`80`** = *Chip card capable – unaltered track data read (contact EMV fallback to swiped)*<br><br>**Effect:** if the host mishandles these values, no positive test of this BR would catch it.<br><br>**Fix:** add at least one happy-path TC per missing code, or record an SME decision that the code is out of scope for this BR.

</td>
<td align="left" valign="top">

**Reference test case:** **TC-016817** (BR14_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Why this one:** it is the BR's first happy path; a test for a missing code would be this message with only that code changed.<br>**File:** `TD-TC-016817.step1.purchase.json`, `TD-TC-016817.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-016817.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 135). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5568560259207989`**<br>• **Card Discretionary Block Data** = **`0629`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`033`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br>• **Moneris Data Segment (Request) (Segment 135)**, Length **empty**<br>• **Segment Length Indicator** = **`012`**<br>• **Moneris Data** = **`001`**<br><br>**Step 2 file: `TD-TC-016817.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 135). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `020`<br>• **Account Number** = **`5568560259207989`**<br>• **Card Discretionary Block Data** = **`0629`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`MNG7MV`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br>• **Moneris Data Segment (Request) (Segment 135)**, Length **empty**<br>• **Segment Length Indicator** = **`012`**<br>• **Moneris Data** = **`001`**<br><br>**What is missing.** no positive TC uses POS entry modes `80` (coverage report `in_a_positive` = `01`, `02`, `79`, `82`, `90`, `91`) ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r8"></a>8

</td>
<td align="left" valign="top">

**64 scenarios with no test cases** (no TD files exist)<br>• 20 × `@SUPERMARKET-ATTENDED`<br>• 20 × `@UTILITIES-ATTENDED`<br>• 6 × `@GENERAL_RETAIL-UNATTENDED`<br>• 6 × `@HOSPITALITY-UNATTENDED`<br>• 6 × `@SUPERMARKET-UNATTENDED`<br>• 6 × `@UTILITIES-UNATTENDED`<br>Plus **14 skipped templates** whose leg is not allowed for the context<br>Source: `moneris_canada_credit\test_cases\coverage_report.json` → `scenarios.without_test_cases`; `skips_by_reason`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(scenarios deferred / skipped)

</td>
<td align="left" valign="top">

**64 of the 120 planned scenarios (53%) produced no test cases.**<br><br>A **scenario** is a combination of card program, transaction, entry mode and merchant context. The generator planned **120** for this BR and built test cases for **56**.<br><br>**Why the others are missing:**<br>• **20 scenarios**: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **20 scenarios**: *"deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **6 scenarios**: *"deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **6 scenarios**: *"deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **6 scenarios**: *"deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **6 scenarios**: *"deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br><br>**Skipped templates** (spec-based exclusions, not gaps):<br>• 10 × *"S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)"*<br>• 4 × *"S-MCC_5542-01: a leg category is not CAT-allowed (p.83)"*<br><br>**Effect:** whole merchant contexts are untested until the SME decides.<br><br>**Fix:** get the SME decision on the deferred contexts, then regenerate.

</td>
<td align="left" valign="top">

**Example scenario (no test data):** **`TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED`**<br><br>**Step 1: Is there a TC?** No. The coverage report lists it under `scenarios.without_test_cases`, so no `TD-TC-…json` file exists.<br><br>**Step 2: Why not?** The coverage report gives the reason: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*.<br><br>**Step 3: Action.** The SME decides on the context → the generator regenerates → TCs and TDs are created.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r9"></a>9

</td>
<td align="left" valign="top">

**All 476 TCs** (rules are only checked inside other tests)<br>Source: `moneris_canada_credit\test_cases\coverage_report.json` → `rules`:<br>• `linked_request_rules` = **240**<br>• `tested_by_own_test_case` = **0**<br>• `referenced_on_happy_paths` = **240**<br>• `response_check_rules` = **8**

</td>
<td align="left" valign="top">

**Coverage gap**<br>(no dedicated test per spec rule)

</td>
<td align="left" valign="top">

**None of the 240 request rules has its own dedicated test case.**<br><br>The generator linked **240** spec rules to the request messages of this BR. `referenced_on_happy_paths` = 240: they are checked as side conditions inside happy-path tests, and `tested_by_own_test_case` = **0**. This BR has 168 negative / boundary TCs (`negative_share` = 0.353).<br><br>**Effect:** a happy path proves that a correct message is accepted; it does not prove that a wrong one is rejected.<br><br>**Fix:** treat the rule coverage as indirect only, and add focused negative TCs for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry), each breaking **one** rule.

</td>
<td align="left" valign="top">

**Example test case:** **TC-016817** (BR14_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**File:** `TD-TC-016817.step1.purchase.json`, `TD-TC-016817.step2.reversal.json`<br><br>**Step 1: What the TC carries.** **15 `rule_checks`**, for example:<br>• **`LEG-TXN-TYPE`**: Prompt Code positions 1-1 must be in `0` (*Appendix G Transaction Type of the leg (element 78 p.400-401)*); sent `0` ✅<br>• **`LEG-CARD-TYPE`**: Prompt Code positions 2-4 must be in `020` (*Appendix E card type (element 78 p.400-401)*); sent `020` ✅<br>• **`LEG-ENTRY-MODE`**: Table 005 positions 1-2 must be in `90` (*Appendix J PAN Entry Mode (Table 005 positions 1-2, p.638; follow-on 90 → 02)*); sent `90` ✅<br><br>**Step 2: What this proves.** Only that a **correct** value is accepted.<br><br>**Step 3: What is missing.** The coverage report counts `tested_by_own_test_case` = 0: no TC was built to break one of these rules on its own and expect the decline.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r10"></a>10

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-016817 → TD-TC-016817.step1.purchase.json, TD-TC-016817.step2.reversal.json (NEEDS_SME `7bfe0cc5`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (174):**<br>TC-016841 to TC-016843 (3 TCs)<br>TC-016845<br>TC-016847 to TC-016851 (5 TCs)<br>TC-016858<br>TC-016881 to TC-016883 (3 TCs)<br>TC-016885<br>TC-016887 to TC-016891 (5 TCs)<br>TC-016921 to TC-016923 (3 TCs)<br>TC-016925<br>TC-016927 to TC-016931 (5 TCs)<br>TC-016960 to TC-016962 (3 TCs)<br>TC-016964<br>TC-016966 to TC-016970 (5 TCs)<br>TC-016999 to TC-017001 (3 TCs)<br>TC-017003<br>TC-017005 to TC-017009 (5 TCs)<br>TC-017016<br>TC-017023 to TC-017028 (6 TCs)<br>TC-017032, TC-017039, TC-017041, TC-017042, TC-017045<br>TC-017047 to TC-017049 (3 TCs)<br>TC-017060, TC-017062, TC-017063, TC-017066<br>TC-017068 to TC-017070 (3 TCs)<br>TC-017081, TC-017083, TC-017084, TC-017087<br>TC-017089 to TC-017091 (3 TCs)<br>TC-017102, TC-017104, TC-017105, TC-017108<br>TC-017110 to TC-017112 (3 TCs)<br>TC-017123, TC-017125, TC-017126, TC-017129<br>TC-017131 to TC-017133 (3 TCs)<br>TC-017144<br>TC-017146 to TC-017148 (3 TCs)<br>TC-017158 to TC-017164 (7 TCs)<br>TC-017167 to TC-017174 (8 TCs)<br>TC-017177 to TC-017183 (7 TCs)<br>TC-017186 to TC-017192 (7 TCs)<br>TC-017195 to TC-017201 (7 TCs)<br>TC-017204, TC-017205, TC-017208, TC-017209, TC-017212, TC-017213<br>TC-017216, TC-017217, TC-017220, TC-017221, TC-017245, TC-017248<br>TC-017251, TC-017254, TC-017257<br>TC-017269 to TC-017273 (5 TCs)<br>TC-017275, TC-017276, TC-017280, TC-017281, TC-017285, TC-017286<br>TC-017289, TC-017292, TC-017294, TC-017297, TC-017299, TC-017302<br>TC-017304, TC-017307, TC-017309, TC-017312, TC-017314, TC-017317<br>TC-017319, TC-017322, TC-017323, TC-017327, TC-017328, TC-017332<br>TC-017333<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`C-04`

</td>
<td align="left" valign="top">

**The test case accepts several response codes or leaves the expected code open.**<br><br>The definition accepts more than one Response Code (or none) for a step. Without a verified single code the test cannot fail for the right reason; the code must come from BUYPASS or a reference run.<br><br>**Action:** An operation-specific Response Code oracle<br><br>
**Recorded reviews:** `7bfe0cc5`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Moneris_(Canada)_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 10](<Moneris_(Canada)_Credit_Defect_Demo_Sheet.md#d10>) · [easy-read card 8](<Moneris_(Canada)_Credit_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016817** (BR14_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-016817.step1.purchase.json`, `TD-TC-016817.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Expected Response Code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-016817.step1.purchase.json, TD-TC-016817.step2.reversal.json. ⚠️<br><br>**Step 4: Action.** An operation-specific Response Code oracle

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r11"></a>11

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-017336 → TD-TC-017336.json (NEEDS_SME `94ebe12a`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (4):**<br>TC-017338 → TD-TC-017338.json<br>TC-017339 → TD-TC-017339.json<br>TC-017342 → TD-TC-017342.json<br>TC-017346 → TD-TC-017346.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`D-09`

</td>
<td align="left" valign="top">

**A magnetic-stripe negative test uses the partial-track entry mode.**<br><br>Appendix J lists 02 as magnetic stripe with partial track data and 90 as full track; the evidence does not establish that the test needs full track data, so this is not confidently a second violation.<br><br>**Action:** Resolve whether this scenario requires full rather than partial track data<br><br>**Specification check:**<br>
**VARINFO-RULE-013** (compendium p.257) [AI review]: "Table 005 POS Entry Mode populated, 3 digits (Appendix J)" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=257>)<br><br>
**Recorded reviews:** `94ebe12a`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Moneris_(Canada)_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 2](<Moneris_(Canada)_Credit_Defect_Demo_Sheet.md#d2>) · [easy-read card 5](<Moneris_(Canada)_Credit_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017336** (BR14_TS18_TC1)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Partial Approval Indicator omitted → declined"*<br>**Goal:** Required field Partial Approval Indicator omitted<br>**File:** `TD-TC-017336.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 111 -> Table 005`<br><br>**Step 2: What the test data sends / setup.** `021` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-017336.json. The negative objective is 'Required field Partial Approval Indicator omitted'. Appendix J lists 02 as magnetic stripe with partial track data and 90 as full track; the finding assumes a magnetic-stripe test always means 90, which the evidence does not establish, so this is not confidently a second violation. ⚠️<br><br>**Step 4: Action.** Resolve whether this scenario requires full rather than partial track data

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r12"></a>12

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-016844 → TD-TC-016844.step1.purchase.json, TD-TC-016844.step2.split-tender.json (CONFIRMED `eba4f3f5`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (25):**<br>TC-016843 → TD-TC-016843.step1.purchase.json, TD-TC-016843.step2.void.json<br>TC-016883 → TD-TC-016883.step1.purchase.json, TD-TC-016883.step2.void.json<br>TC-016884 → TD-TC-016884.step1.purchase.json, TD-TC-016884.step2.split-tender.json<br>TC-016923 → TD-TC-016923.step1.purchase.json, TD-TC-016923.step2.void.json<br>TC-016924 → TD-TC-016924.step1.purchase.json, TD-TC-016924.step2.split-tender.json<br>TC-016962 → TD-TC-016962.step1.purchase.json, TD-TC-016962.step2.void.json<br>TC-016963 → TD-TC-016963.step1.purchase.json, TD-TC-016963.step2.split-tender.json<br>TC-017001 → TD-TC-017001.step1.purchase.json, TD-TC-017001.step2.void.json<br>TC-017002 → TD-TC-017002.step1.purchase.json, TD-TC-017002.step2.split-tender.json<br>TC-017045 → TD-TC-017045.step1.auth-only.json, TD-TC-017045.step2.cancellation.json<br>TC-017046 → TD-TC-017046.step1.auth-only.json, TD-TC-017046.step2.split-tender.json<br>TC-017066 → TD-TC-017066.step1.auth-only.json, TD-TC-017066.step2.cancellation.json<br>TC-017067 → TD-TC-017067.step1.auth-only.json, TD-TC-017067.step2.split-tender.json<br>TC-017087 → TD-TC-017087.step1.auth-only.json, TD-TC-017087.step2.cancellation.json<br>TC-017088 → TD-TC-017088.step1.auth-only.json, TD-TC-017088.step2.split-tender.json<br>TC-017108 → TD-TC-017108.step1.auth-only.json, TD-TC-017108.step2.cancellation.json<br>TC-017109 → TD-TC-017109.step1.auth-only.json, TD-TC-017109.step2.split-tender.json<br>TC-017129 → TD-TC-017129.step1.auth-only.json, TD-TC-017129.step2.cancellation.json<br>TC-017130 → TD-TC-017130.step1.auth-only.json, TD-TC-017130.step2.split-tender.json<br>TC-017297 → TD-TC-017297.step1.auth-only.json, TD-TC-017297.step2.cancellation.json<br>TC-017298 → TD-TC-017298.step1.auth-only.json, TD-TC-017298.step2.split-tender.json<br>TC-017307 → TD-TC-017307.step1.auth-only.json, TD-TC-017307.step2.cancellation.json<br>TC-017308 → TD-TC-017308.step1.auth-only.json, TD-TC-017308.step2.split-tender.json<br>TC-017317 → TD-TC-017317.step1.auth-only.json, TD-TC-017317.step2.cancellation.json<br>TC-017318 → TD-TC-017318.step1.auth-only.json, TD-TC-017318.step2.split-tender.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-05`

</td>
<td align="left" valign="top">

**A partial approval needs a client test card with a balance below the amount.**<br><br>Response Code F is returned only when the network approves less than requested; only a client test card or simulator rule can produce it. The point to confirm was confirmed for the reviewed example.<br><br>**Action:** A client test card (or simulator rule) whose available balance is below the requested amount<br><br>
**Recorded reviews:** `eba4f3f5`; **CONFIRMED** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Moneris_(Canada)_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 14](<Moneris_(Canada)_Credit_Defect_Demo_Sheet.md#d14>) · [easy-read card 7](<Moneris_(Canada)_Credit_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016844** (BR14_TS1_TC22)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved"*<br>**Goal:** Valid flow: Purchase/Capture partly paid → remaining balance on a second card (split payment)<br>**File:** `TD-TC-016844.step1.purchase.json`, `TD-TC-016844.step2.split-tender.json`, status `blocked_verification`<br><br>**Step 1: What the TC carries.** `Step 1 expected Response Code`<br><br>**Step 2: What the test data sends / setup.** `F` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-016844.step1.purchase.json, TD-TC-016844.step2.split-tender.json. Step 1 sends Partial Approval Indicator 1 for 1500 and expects Response Code F, which needs the network to approve less than requested - only a client test card or simulator rule can produce that, so the point to confirm stands. ⚠️<br><br>**Step 4: Action.** A client test card (or simulator rule) whose available balance is below the requested amount

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r13"></a>13

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-016839 → TD-TC-016839.json (NEEDS_SME `36cd37c0`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The Incremental Authorization transaction number is still a client / simulator value.**<br><br>Table 082 carries an awaited client value. A single original request with a provisional value cannot show that the number is unique per terminal or that it is repeated on every follow-on of the series.<br><br>**Action:** Unique TTN per open original IA; retained across its series<br><br>**Specification check:**<br>
**VARINFO-RULE-196** (compendium p.263) [AI review]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=263>)<br><br>
**Recorded reviews:** `36cd37c0`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Moneris_(Canada)_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016839** (BR14_TS1_TC18)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-016839.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 111 -> Table 082`<br><br>**Step 2: What the test data sends / setup.** `3659; awaiting_client_value` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-016839.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. ⚠️<br><br>**Step 4: Action.** Unique TTN per open original IA; retained across its series

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r14"></a>14

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-017050 → TD-TC-017050.step1.auth-only.json, TD-TC-017050.step2.completion.json, TD-TC-017050.step3.totals.json (NEEDS_SME `c735b475`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (5):**<br>TC-017071 → TD-TC-017071.step1.auth-only.json, TD-TC-017071.step2.completion.json, TD-TC-017071.step3.totals.json<br>TC-017092 → TD-TC-017092.step1.auth-only.json, TD-TC-017092.step2.completion.json, TD-TC-017092.step3.totals.json<br>TC-017113 → TD-TC-017113.step1.auth-only.json, TD-TC-017113.step2.completion.json, TD-TC-017113.step3.totals.json<br>TC-017134 → TD-TC-017134.step1.auth-only.json, TD-TC-017134.step2.completion.json, TD-TC-017134.step3.totals.json<br>TC-017149 → TD-TC-017149.step1.moto-auth-only.json, TD-TC-017149.step2.completion.json, TD-TC-017149.step3.totals.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-02`

</td>
<td align="left" valign="top">

**The AO bucket after an Authorization Only flow is not settled.**<br><br>The grand total excludes the AO category, but the rules read do not settle a separate AO bucket after the flow; the arithmetic finding of the same flow is reviewed separately.<br><br>**Action:** Clarify the AO bucket treatment after the flow<br><br>**Specification check:**<br>
**CODE-RULE-053** (compendium p.292) [AI review]: "Grand total excludes AO, SV1, SV3, SV4, HD" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=292>)<br><br>
**Recorded reviews:** `c735b475`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Moneris_(Canada)_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 13](<Moneris_(Canada)_Credit_Defect_Demo_Sheet.md#d13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017050** (BR14_TS7_TC21)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-017050.step1.auth-only.json`, `TD-TC-017050.step2.completion.json`, `TD-TC-017050.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Segment 105 -> AO bucket`<br><br>**Step 2: What the test data sends / setup.** `CC  ` ⚠️<br><br>**Step 3: Conclusion.** Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-017050.step1.auth-only.json, TD-TC-017050.step2.completion.json, TD-TC-017050.step3.totals.json. ⚠️<br><br>**Step 4: Action.** Clarify the AO bucket treatment after the flow

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r15"></a>15

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-017142 → TD-TC-017142.step1.moto-auth-only.json, TD-TC-017142.step2.completion.json (NEEDS_SME `e2da8c64`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (4):**<br>TC-017143 → TD-TC-017143.step1.moto-auth-only.json, TD-TC-017143.step2.completion.json<br>TC-017145 → TD-TC-017145.step1.moto-auth-only.json, TD-TC-017145.step2.completion.json<br>TC-017149 → TD-TC-017149.step1.moto-auth-only.json, TD-TC-017149.step2.completion.json, TD-TC-017149.step3.totals.json<br>TC-017152 → TD-TC-017152.step1.moto-auth-only.json, TD-TC-017152.step2.completion.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-05`

</td>
<td align="left" valign="top">

**The Mail/Phone completion transaction type needs BUYPASS confirmation.**<br><br>The completion of a Mail/Phone Authorization Only is sent with Transaction Type 6; no rule read decides the completion code, so no other code is substituted.<br><br>**Action:** BUYPASS-confirmed Mail/Phone completion Transaction Type<br><br>
**Recorded reviews:** `e2da8c64`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Moneris_(Canada)_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 9](<Moneris_(Canada)_Credit_Defect_Demo_Sheet.md#d9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017142** (BR14_TS12_TC5)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Authorization Only → Mail/Phone Purchase with Sequence Number not matching the original → declined<br>**File:** `TD-TC-017142.step1.moto-auth-only.json`, `TD-TC-017142.step2.completion.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 -> PromptCode`<br><br>**Step 2: What the test data sends / setup.** `6020` ⚠️<br><br>**Step 3: Conclusion.** Opened both Mail/Phone requests and sidecars. The completion step sends Transaction Type 6; the worklist names the completion-code choice as unresolved and no compendium rule read here decides it, so no other code is substituted. Files opened: TD-TC-017142.step1.moto-auth-only.json, TD-TC-017142.step2.completion.json. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed Mail/Phone completion Transaction Type

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r16"></a>16

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-017164 → TD-TC-017164.step1.return.json, TD-TC-017164.step2.totals.json (NEEDS_SME `ea3ceb36`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (4):**<br>TC-017174 → TD-TC-017174.step1.return.json, TD-TC-017174.step2.totals.json<br>TC-017183 → TD-TC-017183.step1.return.json, TD-TC-017183.step2.totals.json<br>TC-017192 → TD-TC-017192.step1.return.json, TD-TC-017192.step2.totals.json<br>TC-017201 → TD-TC-017201.step1.return.json, TD-TC-017201.step2.totals.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-06`

</td>
<td align="left" valign="top">

**ATL105 does not define the sign of a negative totals amount after a return.**<br><br>A Merchandise Return reduces the dollar total; no signed representation of a negative amount is defined and the sidecars await the device totals.<br><br>**Action:** BUYPASS-confirmed encoding of a negative amount after the return<br><br>**Specification check:**<br>
**CODE-RULE-052** (compendium p.292) [AI review]: "Merchandise Return +count/−amount" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=292>)<br><br>
**Recorded reviews:** `ea3ceb36`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Moneris_(Canada)_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 15](<Moneris_(Canada)_Credit_Defect_Demo_Sheet.md#d15>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017164** (BR14_TS13_TC7)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-017164.step1.return.json`, `TD-TC-017164.step2.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Segment 105 -> totals`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-017164.step1.return.json, TD-TC-017164.step2.totals.json. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed encoding of a negative amount after the return

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r17"></a>17

</td>
<td align="left" valign="top">

**475 TCs** (validator rule `TERMINAL_PLACEHOLDER`)<br>TC-016817, TC-016818<br>TC-016820 to TC-016824 (5 TCs)<br>TC-016826 to TC-016829 (4 TCs)<br>TC-016832 to TC-016836 (5 TCs)<br>TC-016838, TC-016839<br>TC-016841 to TC-016855 (15 TCs)<br>TC-016857 to TC-016859 (3 TCs)<br>TC-016861 to TC-016865 (5 TCs)<br>TC-016867 to TC-016870 (4 TCs)<br>TC-016873 to TC-016877 (5 TCs)<br>TC-016879 to TC-016895 (17 TCs)<br>TC-016897, TC-016898<br>TC-016900 to TC-016904 (5 TCs)<br>TC-016906 to TC-016909 (4 TCs)<br>TC-016912 to TC-016916 (5 TCs)<br>TC-016918, TC-016919<br>TC-016921 to TC-016935 (15 TCs)<br>TC-016937, TC-016938<br>TC-016940 to TC-016944 (5 TCs)<br>TC-016946 to TC-016949 (4 TCs)<br>TC-016952 to TC-016956 (5 TCs)<br>TC-016958 to TC-016974 (17 TCs)<br>TC-016976, TC-016977<br>TC-016979 to TC-016983 (5 TCs)<br>TC-016985 to TC-016988 (4 TCs)<br>TC-016991 to TC-016995 (5 TCs)<br>TC-016997 to TC-017013 (17 TCs)<br>TC-017015 to TC-017029 (15 TCs)<br>TC-017031 to TC-017051 (21 TCs)<br>TC-017053 to TC-017072 (20 TCs)<br>TC-017074 to TC-017093 (20 TCs)<br>TC-017095 to TC-017114 (20 TCs)<br>TC-017116 to TC-017135 (20 TCs)<br>TC-017137 to TC-017150 (14 TCs)<br>TC-017152 to TC-017164 (13 TCs)<br>TC-017166 to TC-017174 (9 TCs)<br>TC-017176 to TC-017183 (8 TCs)<br>TC-017185 to TC-017192 (8 TCs)<br>TC-017194 to TC-017201 (8 TCs)<br>TC-017203 to TC-017205 (3 TCs)<br>TC-017207 to TC-017209 (3 TCs)<br>TC-017211 to TC-017213 (3 TCs)<br>TC-017215 to TC-017217 (3 TCs)<br>TC-017219 to TC-017221 (3 TCs)<br>TC-017223 to TC-017324 (102 TCs)<br>TC-017326 to TC-017329 (4 TCs)<br>TC-017331 to TC-017334 (4 TCs)<br>TC-017336 to TC-017340 (5 TCs)<br>TC-017342, TC-017344, TC-017346<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Terminal Identifier is a generated placeholder)<br>`I-01`

</td>
<td align="left" valign="top">

**The Terminal Identifier is a generated placeholder, yet the test cases are marked ready.**<br><br>**What the validator reports:**<br>• The Terminal Identifier is a placeholder: The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.<br><br>**BA explanation:** *"Every request uses a made-up terminal. BUYPASS only accepts terminals it has set up, so these tests cannot run until the real Terminal ID is supplied - and they should not be 'ready' until then."*<br><br>**Expected:** Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.<br><br>**How to check:** merchant_provenance = placeholder; flags MERCHANT_PLACEHOLDER.<br><br>**Action:**<br>• Client / BUYPASS supply the real Terminal Identifier of the merchant's terminal; every step uses it and the Segment 100 length is recalculated.<br>• A test case with a placeholder terminal has a status other than 'ready'.<br>• A regression check flags 'ready' test cases whose merchant is a placeholder.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "The Terminal Identifier must be assigned by and set up at BUYPASS." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code)." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br><br>
**Detailed report:** [technical sheet, Defect 5](<Moneris_(Canada)_Credit_Defect_Demo_Sheet.md#d5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016817** (BR14_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-016817.step1.purchase.json`, `TD-TC-016817.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-016817.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 135). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5568560259207989`**<br>• **Card Discretionary Block Data** = **`0629`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`** ⚠️<br>• **Variable Information Data Segment (Segment 111)**, Length **`033`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br>• **Moneris Data Segment (Request) (Segment 135)**, Length **empty**<br>• **Segment Length Indicator** = **`012`**<br>• **Moneris Data** = **`001`**<br><br>**Step 2 file: `TD-TC-016817.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 135). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `020`<br>• **Account Number** = **`5568560259207989`**<br>• **Card Discretionary Block Data** = **`0629`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`MNG7MV`**<br>• **Terminal Identifier** = **`JX41894821001`** ⚠️<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br>• **Moneris Data Segment (Request) (Segment 135)**, Length **empty**<br>• **Segment Length Indicator** = **`012`**<br>• **Moneris Data** = **`001`**<br><br>**What is awaited.** The Terminal Identifier is a placeholder ⚠️<br>• **Where** = `Standard Message Data Segment -> TerminalIdentifier (every step)`<br>• **Actual** = `JX41894821001` ⚠️<br>• **Expected** = Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location.<br><br>**Why:** The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r18"></a>18

</td>
<td align="left" valign="top">

**45 TCs** (validator rule `TOTALS_VERSION_PLACEHOLDER`)<br>TC-016851, TC-016852, TC-016891, TC-016892, TC-016931, TC-016932<br>TC-016970, TC-016971, TC-017009, TC-017010, TC-017028, TC-017029<br>TC-017049 to TC-017051 (3 TCs)<br>TC-017070 to TC-017072 (3 TCs)<br>TC-017091 to TC-017093 (3 TCs)<br>TC-017112 to TC-017114 (3 TCs)<br>TC-017133 to TC-017135 (3 TCs)<br>TC-017148 to TC-017150 (3 TCs)<br>TC-017163, TC-017164, TC-017173, TC-017174, TC-017182, TC-017183<br>TC-017191, TC-017192, TC-017200, TC-017201, TC-017205, TC-017209<br>TC-017213, TC-017217, TC-017221<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Totals Request device versions are generated placeholders)<br>`I-05`

</td>
<td align="left" valign="top">

**Totals Request device versions are generated placeholders.**<br><br>**What the validator reports:**<br>• The device version fields of the Totals Request are generated values: ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.<br><br>**Expected:** Use the versions of the certified device that runs the test.<br><br>**How to check:** Hardware/Software/Firmware Version hold random strings.<br><br>**Action:**<br>• Client to supply the versions of the certified device.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.379** (printed 13-46), Element 43 Hardware Version (Chapter 13): "Fixed length of four or eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=379>)<br>
**ATL105 2026-3, PDF p.407** (printed 13-74), Element 96 Software Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=407>)<br>
**ATL105 2026-3, PDF p.377** (printed 13-44), Element 39 Firmware Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=377>)<br><br>
**Detailed report:** [technical sheet, Defect 12](<Moneris_(Canada)_Credit_Defect_Demo_Sheet.md#d12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016851** (BR14_TS1_TC29)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-016851.step1.purchase.json`, `TD-TC-016851.step2.reversal.json`, `TD-TC-016851.step3.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-016851.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 135). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5567140638808467`**<br>• **Card Discretionary Block Data** = **`0730`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• **Moneris Data Segment (Request) (Segment 135)**, Length **empty**<br>• **Segment Length Indicator** = **`012`**<br>• **Moneris Data** = **`001`**<br><br>**Step 2 file: `TD-TC-016851.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 135). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `020`<br>• **Account Number** = **`5567140638808467`**<br>• **Card Discretionary Block Data** = **`0730`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`DT1FZW`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• **Moneris Data Segment (Request) (Segment 135)**, Length **empty**<br>• **Segment Length Indicator** = **`012`**<br>• **Moneris Data** = **`001`**<br><br>**Step 3 file: `TD-TC-016851.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`084`** ⚠️<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br><br>**What is awaited.** The device version fields of the Totals Request are generated values ⚠️<br>• **Where** = `TD-TC-016851.step3.totals.json -> Totals Data Segment`<br>• **Actual** = `YXPQYMZW, H53C3751, Y5MRBB99` ⚠️<br>• **Expected** = Use the versions of the certified device that runs the test.<br><br>**Why:** ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r19"></a>19

</td>
<td align="left" valign="top">

**476 TCs** (validator rule `KB_DECLARED_STAND_IN`)<br>Reviewed by the AI: TC-016817 (CONFIRMED `06389294`), TC-016832 (CONFIRMED `b8ba703b`), TC-016844 (CONFIRMED `daf00f18`)<br>TC-016817, TC-016818<br>TC-016820 to TC-016824 (5 TCs)<br>TC-016826 to TC-016829 (4 TCs)<br>TC-016832 to TC-016836 (5 TCs)<br>TC-016838, TC-016839<br>TC-016841 to TC-016855 (15 TCs)<br>TC-016857 to TC-016859 (3 TCs)<br>TC-016861 to TC-016865 (5 TCs)<br>TC-016867 to TC-016870 (4 TCs)<br>TC-016873 to TC-016877 (5 TCs)<br>TC-016879 to TC-016895 (17 TCs)<br>TC-016897, TC-016898<br>TC-016900 to TC-016904 (5 TCs)<br>TC-016906 to TC-016909 (4 TCs)<br>TC-016912 to TC-016916 (5 TCs)<br>TC-016918, TC-016919<br>TC-016921 to TC-016935 (15 TCs)<br>TC-016937, TC-016938<br>TC-016940 to TC-016944 (5 TCs)<br>TC-016946 to TC-016949 (4 TCs)<br>TC-016952 to TC-016956 (5 TCs)<br>TC-016958 to TC-016974 (17 TCs)<br>TC-016976, TC-016977<br>TC-016979 to TC-016983 (5 TCs)<br>TC-016985 to TC-016988 (4 TCs)<br>TC-016991 to TC-016995 (5 TCs)<br>TC-016997 to TC-017013 (17 TCs)<br>TC-017015 to TC-017029 (15 TCs)<br>TC-017031 to TC-017051 (21 TCs)<br>TC-017053 to TC-017072 (20 TCs)<br>TC-017074 to TC-017093 (20 TCs)<br>TC-017095 to TC-017114 (20 TCs)<br>TC-017116 to TC-017135 (20 TCs)<br>TC-017137 to TC-017150 (14 TCs)<br>TC-017152 to TC-017164 (13 TCs)<br>TC-017166 to TC-017174 (9 TCs)<br>TC-017176 to TC-017183 (8 TCs)<br>TC-017185 to TC-017192 (8 TCs)<br>TC-017194 to TC-017201 (8 TCs)<br>TC-017203 to TC-017205 (3 TCs)<br>TC-017207 to TC-017209 (3 TCs)<br>TC-017211 to TC-017213 (3 TCs)<br>TC-017215 to TC-017217 (3 TCs)<br>TC-017219 to TC-017221 (3 TCs)<br>TC-017223 to TC-017324 (102 TCs)<br>TC-017326 to TC-017329 (4 TCs)<br>TC-017331 to TC-017334 (4 TCs)<br>TC-017336 to TC-017342 (7 TCs)<br>TC-017344, TC-017346<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value))<br>`I-12`

</td>
<td align="left" valign="top">

**Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value).**<br><br>**What the validator reports:**<br>• Declared stand-in (awaiting_client_value): Account Number: Declared stand-in: test_data_meta/TD-TC-016817.step1.purchase.meta.json lists AccountNumber = '5568560259207989' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5568560259207989'.<br><br>**Why it matters:** Declared stand-in: test_data_meta/TD-TC-016817.step2.reversal.meta.json lists AccountNumber = '5568560259207989' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5568560259207989'.<br><br>**Expected:** Client to supply the value; recalculate the segment length when it is filled in.<br><br>**How to check:** Open the step's test_data_meta/&lt;file&gt;.meta.json: valueSubstitutions lists the field with kind awaiting_client_value; the test case lists it in awaiting_inputs.<br><br>**Action:**<br>• Client to supply the value; recalculate the segment length when it is filled in.<br><br>**AI review:** **CONFIRMED** for TC-016817 (`06389294`): Opened TD-TC-016817.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.; **CONFIRMED** for TC-016832 (`b8ba703b`): Opened TD-TC-016832.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.; **CONFIRMED** for TC-016844 (`daf00f18`): Opened TD-TC-016844.step2.split-tender.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.82** (printed 10-5), Section 10.1.2.1 Partial Approval Transaction: "Approved Amount (Element No. 6) contains the approved partial amount, and the POS device must prompt for payment of the remaining balance due on the sale." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=82>)<br><br>
**Detailed report:** [technical sheet, Defect 11](<Moneris_(Canada)_Credit_Defect_Demo_Sheet.md#d11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016817** (BR14_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-016817.step1.purchase.json`, `TD-TC-016817.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-016817.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 135). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5568560259207989`** ⚠️<br>• **Card Discretionary Block Data** = **`0629`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`033`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br>• **Moneris Data Segment (Request) (Segment 135)**, Length **empty**<br>• **Segment Length Indicator** = **`012`**<br>• **Moneris Data** = **`001`**<br><br>**Step 2 file: `TD-TC-016817.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 135). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `020`<br>• **Account Number** = **`5568560259207989`**<br>• **Card Discretionary Block Data** = **`0629`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`MNG7MV`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br>• **Moneris Data Segment (Request) (Segment 135)**, Length **empty**<br>• **Segment Length Indicator** = **`012`**<br>• **Moneris Data** = **`001`**<br><br>**What is awaited.** Declared stand-in (awaiting_client_value): Account Number ⚠️<br>• **Where** = `TD-TC-016817.step1.purchase.json -> Standard Message Data Segment -> AccountNumber`<br>• **Actual** = `5568560259207989` ⚠️<br>• **Expected** = Client to supply the value; recalculate the segment length when it is filled in.<br><br>**Why:** Declared stand-in: test_data_meta/TD-TC-016817.step1.purchase.meta.json lists AccountNumber = '5568560259207989' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5568560259207989'.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r20"></a>20

</td>
<td align="left" valign="top">

**All 476 TCs** by status (`status` field in `test_cases.jsonl`):<br>• **`pending_sme`**: **90**<br>• **`needs_client_input`**: **327**<br>• **`requires_review`**: **46**<br>• **`blocked_verification`**: **13** (TC-016844, TC-016884, TC-016924, TC-016963, TC-017002, TC-017046, TC-017067, TC-017088, TC-017109, TC-017130, TC-017298, TC-017308, TC-017318)<br><br>Scenario mapping (`requirements_scenarios\business_scenarios.json`): `valid` 85, `unconfirmed` 28, `spec_implied` 7; open SME questions: 5<br><br>Validator result: BLOCKED 129 · FAIL 347

</td>
<td align="left" valign="top">

**Execution readiness blocker**

</td>
<td align="left" valign="top">

**None of the 476 test cases is marked ready to run.**<br><br>The generator gives every TC a **status**:<br>• **`pending_sme`** (90): the TC's scenario is not confirmed (`scenario_status` = `unconfirmed` on 93 TCs, `requires_sme` = true on 93). The generator's mapping of this BR's dimension pairs waits for an SME answer: `open_pair_questions.json` lists **5** questions (`txn_category-entry_mode` 4, `program-entry_mode` 1).<br>• **`needs_client_input`** (327): waiting for client values (rows 17-19).<br>• **`requires_review`** (46): a reviewer must check the TC before it runs.<br>• **`blocked_verification`** (13): the generator's own verification failed, e.g. TC-016844: *"RULE_CHECK_UNEVALUABLE: SPLIT-TENDER-CARD-B (value_differs_from_step) could not be read from the composed message"*.<br><br>**Client inputs named in the TCs** (`awaiting_inputs`, TCs that name them):<br>• Segment 100 Account Number - awaiting a client-supplied value: 476<br>• Terminal Identifier registered with BUYPASS (the merchant is a placeholder): 363<br>• Segment 114 client capability: Does the merchant send SKU data?: 112<br>• Segment 153 client capability: Is the merchant entitled to First Data provisioned Network Tokens?: 112<br>• Segment 123 SME decision: SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized' (MasterCard Token / DSRP / Visa TAVV), making Segment 123 re…: 93<br>• Segment 104 client capability: Purchase-card (commercial) test card and the merchant's purchase-card data (Purchase Code, tax/freight/duty, ship-to).: 80<br><br>**Effect:** the run set is generated and validated, but almost none of it can be executed yet.<br><br>**Action:** the SME answers the open mapping questions (unblocks the `pending_sme` TCs), the client supplies the awaited values (rows 17-19), and the generator rechecks the blocked TCs.

</td>
<td align="left" valign="top">

**Test case:** **TC-016817** (BR14_TS1_TC1), the BR's first happy path<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-016817.step1.purchase.json`, `TD-TC-016817.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-016817.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 135). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5568560259207989`**<br>• **Card Discretionary Block Data** = **`0629`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`033`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br>• **Moneris Data Segment (Request) (Segment 135)**, Length **empty**<br>• **Segment Length Indicator** = **`012`**<br>• **Moneris Data** = **`001`**<br><br>**Step 2 file: `TD-TC-016817.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 135). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `020`<br>• **Account Number** = **`5568560259207989`**<br>• **Card Discretionary Block Data** = **`0629`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`MNG7MV`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br>• **Moneris Data Segment (Request) (Segment 135)**, Length **empty**<br>• **Segment Length Indicator** = **`012`**<br>• **Moneris Data** = **`001`**<br><br>**Why it cannot run yet.**<br>• `status` = `needs_client_input`; `scenario_status` = `valid`; `requires_sme` = `false` ⚠️<br>• Awaiting: *"Terminal Identifier of merchant M01 registered with the host (merchants.json terminal_id); JX41894821001 is a same-layout generated value"* ⚠️<br>• Awaiting: *"step 1: 100 Account Number - awaiting a client-supplied value"* ⚠️<br>• Awaiting: *"step 2: 100 Account Number - awaiting a client-supplied value"* ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r21"></a>21

</td>
<td align="left" valign="top">

**6 TCs** affected; **6 findings** (no test-data change for the rejected examples)<br>Validator rule → findings / TCs:<br>• `FIELD_105_13` (D-11) → 6 / 6

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(rules written for MasterCard Credit)

</td>
<td align="left" valign="top">

**The validator applies MasterCard Credit rules to this credit BR, so these findings do not fit the card family under test.**<br><br>Validator result of this BR: FAIL 347 of 476 TCs (MasterCard Credit itself: FAIL 34 of 839). The rules concerned:<br>• **`FIELD_105_13`** expects the CC (MasterCard / Visa) bucket on every Totals Request (row 22)<br><br>**Review:** the AI review rejected the reviewed example of each rule (rows named above). The other findings of the same rules were not reviewed one by one; they stay listed in the easy-read sheet. This is a validator limitation, not proof that every listed request is correct.<br><br>**Action (framework owners):** make these rules network-aware before the next run. **Don't raise them as test-data defects** without checking the card family's own rules.

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** network-specific validation<br><br>**Step 1: Which rules?** The 1 validator rule in column 2. ⚠️<br><br>**Step 2: What was checked.** One reviewed example per rule, rejected with the evidence in its own row.<br><br>**Step 3: What is missing.** The other findings of those rules were not reviewed one by one.<br><br>**Step 4: Action.** Read the rows named in the description, then check the remaining TCs of a rule only if the rule is made network-aware.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r22"></a>22

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-017051 → TD-TC-017051.step1.auth-only.json, TD-TC-017051.step2.totals.json (REJECTED `412b2a5b`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (5):**<br>TC-017072 → TD-TC-017072.step1.auth-only.json, TD-TC-017072.step2.totals.json<br>TC-017093 → TD-TC-017093.step1.auth-only.json, TD-TC-017093.step2.totals.json<br>TC-017114 → TD-TC-017114.step1.auth-only.json, TD-TC-017114.step2.totals.json<br>TC-017135 → TD-TC-017135.step1.auth-only.json, TD-TC-017135.step2.totals.json<br>TC-017150 → TD-TC-017150.step1.moto-auth-only.json, TD-TC-017150.step2.totals.json

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-11`

</td>
<td align="left" valign="top">

**The totals card label matches this card family; the CC bucket does not apply.**<br><br>The validator expects the CC bucket of a MasterCard Credit card on every Totals Request; Section 9.2 lists the category that the reviewed label names (AO, TE, DS, DB, FL, PR, CK, EF).<br><br>**Conclusion:** AO (Authorization only category), as sent<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.69** (printed 9-7) [AI review]: "AO Authorization only" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=69>)<br><br>
**Recorded reviews:** `412b2a5b`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<Moneris_(Canada)_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 7](<Moneris_(Canada)_Credit_Defect_Demo_Sheet.md#d7>) · [easy-read card 6](<Moneris_(Canada)_Credit_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017051** (BR14_TS7_TC22)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only approved → Totals Request<br>**File:** `TD-TC-017051.step1.auth-only.json`, `TD-TC-017051.step2.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 105 -> CardLabel`<br><br>**Step 2: What the test data sends / setup.** `AO` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-017051.step1.auth-only.json, TD-TC-017051.step2.totals.json. The only financial step is an Authorization Only (Transaction Type 3), so its totals belong to the Authorization only category; the validator expects the CC bucket of a MasterCard Credit card, which does not apply to an Authorization Only.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** AO (Authorization only category), as sent

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r23"></a>23

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-016833 → TD-TC-016833.step1.purchase.json, TD-TC-016833.step2.reversal.json (REJECTED `240e0cab`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (29):**<br>TC-016835 → TD-TC-016835.step1.purchase.json, TD-TC-016835.step2.timeout-reversal.json<br>TC-016874 → TD-TC-016874.step1.purchase.json, TD-TC-016874.step2.reversal.json<br>TC-016876 → TD-TC-016876.step1.purchase.json, TD-TC-016876.step2.timeout-reversal.json<br>TC-016913 → TD-TC-016913.step1.purchase.json, TD-TC-016913.step2.reversal.json<br>TC-016915 → TD-TC-016915.step1.purchase.json, TD-TC-016915.step2.timeout-reversal.json<br>TC-016953 → TD-TC-016953.step1.purchase.json, TD-TC-016953.step2.reversal.json<br>TC-016955 → TD-TC-016955.step1.purchase.json, TD-TC-016955.step2.timeout-reversal.json<br>TC-016992 → TD-TC-016992.step1.purchase.json, TD-TC-016992.step2.reversal.json<br>TC-016994 → TD-TC-016994.step1.purchase.json, TD-TC-016994.step2.timeout-reversal.json<br>TC-017019 → TD-TC-017019.step1.moto-purchase.json, TD-TC-017019.step2.moto-reversal.json<br>TC-017021 → TD-TC-017021.step1.moto-purchase.json, TD-TC-017021.step2.timeout-reversal.json<br>TC-017036 → TD-TC-017036.step1.auth-only.json, TD-TC-017036.step2.cancellation.json<br>TC-017038 → TD-TC-017038.step1.auth-only.json, TD-TC-017038.step2.completion.json<br>TC-017057 → TD-TC-017057.step1.auth-only.json, TD-TC-017057.step2.cancellation.json<br>TC-017059 → TD-TC-017059.step1.auth-only.json, TD-TC-017059.step2.completion.json<br>TC-017078 → TD-TC-017078.step1.auth-only.json, TD-TC-017078.step2.cancellation.json<br>TC-017080 → TD-TC-017080.step1.auth-only.json, TD-TC-017080.step2.completion.json<br>TC-017099 → TD-TC-017099.step1.auth-only.json, TD-TC-017099.step2.cancellation.json<br>TC-017101 → TD-TC-017101.step1.auth-only.json, TD-TC-017101.step2.completion.json<br>TC-017120 → TD-TC-017120.step1.auth-only.json, TD-TC-017120.step2.cancellation.json<br>TC-017122 → TD-TC-017122.step1.auth-only.json, TD-TC-017122.step2.completion.json<br>TC-017141 → TD-TC-017141.step1.moto-auth-only.json, TD-TC-017141.step2.cancellation.json<br>TC-017143 → TD-TC-017143.step1.moto-auth-only.json, TD-TC-017143.step2.completion.json<br>TC-017160 → TD-TC-017160.step1.return.json, TD-TC-017160.step2.void-return.json<br>TC-017170 → TD-TC-017170.step1.return.json, TD-TC-017170.step2.void-return.json<br>TC-017179 → TD-TC-017179.step1.return.json, TD-TC-017179.step2.void-return.json<br>TC-017188 → TD-TC-017188.step1.return.json, TD-TC-017188.step2.void-return.json<br>TC-017197 → TD-TC-017197.step1.return.json, TD-TC-017197.step2.void-return.json<br>TC-017341 → TD-TC-017341.json

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`C-07`

</td>
<td align="left" valign="top">

**The 'different terminal' is an environment value, not a test-data defect.**<br><br>The second terminal of a different-terminal test is generated; the recorded BA/dev decision classes it as an environment value assigned by BUYPASS. Where Segment 100 is deliberately omitted there is no terminal at all.<br><br>**Conclusion:** A second terminal assigned and set up by BUYPASS for execution<br><br>
**Recorded reviews:** `240e0cab`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<Moneris_(Canada)_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 8](<Moneris_(Canada)_Credit_Defect_Demo_Sheet.md#d8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016833** (BR14_TS1_TC13)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-016833.step1.purchase.json`, `TD-TC-016833.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 -> TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1 JX41894821001)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened TD-TC-016833.step1.purchase.json, TD-TC-016833.step2.reversal.json and their sidecars. The different-terminal step deliberately uses a second generated Terminal Identifier (JX41894821002); the recorded BA/dev decision for C-07 classes this generated terminal as an environment value that BUYPASS assigns at execution, not a test-data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** A second terminal assigned and set up by BUYPASS for execution

</td>
</tr>
</tbody>
</table>
