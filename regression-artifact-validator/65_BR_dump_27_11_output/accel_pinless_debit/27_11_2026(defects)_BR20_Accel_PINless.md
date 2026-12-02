# Run Set 27-11-2026: Defect Sheet (BR20 Accel PINless, ATL105 2026-4)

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

[`65_BR_dump_27_11\accel_pinless_debit\test_cases\test_cases.jsonl`](<../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl>) (279 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

[`65_BR_dump_27_11\accel_pinless_debit\test_data`](<../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_data>) (383 files)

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

`atl105-full-generated-78ea30b40d` (business requirement **BR20**, PINless debit card family; generator run `20261127T140204857886Z`, state `CANDIDATE`, dimension mapping `candidate`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

[Accel_PINless_Defect_Demo_Sheet.md](<Accel_PINless_Defect_Demo_Sheet.md>) (technical sheet) · [Accel_PINless_Defect_Sheet_Easy_Read.md](<Accel_PINless_Defect_Sheet_Easy_Read.md>) (easy-read sheet)

</td>
</tr>
<tr>
<td align="left" valign="top">

Validation

</td>
<td align="left" valign="top">

`atl105_kb.py validate-run`, run key `accel_pinless_debit:main:20261130-173706-439654`: BLOCKED 4 · FAIL 274 · REVIEW 1; AI review: 18 recorded results (NEEDS_SME 8 · CONFIRMED 4 · REJECTED 4 · COMPLIANT 2); `finalize` citation problems: 0

</td>
</tr>
</tbody>
</table>

**How to read the example test data:** a test-data file is the request message sent to BUYPASS. It is built from **segments** (numbered blocks such as **Segment 100** Standard Message, **Segment 111** Variable Information and **Segment 130** EMV chip data). **Segment 111** holds small **tables**. Each table has a **Table ID** (`VariableInformationIndicator`), a **Length** (`VariableInformationLength`) and the **Data** (`VariableInformation`). The test data of this BR uses **Segment 100** Standard Message, **Segment 101** Fleet, **Segment 102** Product Code, **Segment 105** Totals, **Segment 111** Variable Information, **Segment 130** EMV Request. The **Prompt Code** is the transaction type (Appendix G) plus the card type (Appendix E-2b); a **Totals Request** is **Segment 105** with one bucket per **Card Label**.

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

9-20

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

21-24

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

**Coverage of the main report:** every section of [Accel_PINless_Defect_Demo_Sheet.md](<Accel_PINless_Defect_Demo_Sheet.md>) and every card of [Accel_PINless_Defect_Sheet_Easy_Read.md](<Accel_PINless_Defect_Sheet_Easy_Read.md>) has a row here.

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

§ Purpose and scope: readiness of the 279 TCs (279 `pending_sme`)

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

§ Defect 1: Follow-on steps send the keyed card's expiry as MMYY instead of YYMM (`D-16`; 64 TCs)

</td>
<td align="left" valign="top">

10

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 2: Other negative tests that break a second rule besides the one under test (`D-09`; 24 TCs)

</td>
<td align="left" valign="top">

2, 22

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 3: Card read from the chip or stripe, but the card data is only an MMYY expiry (`D-13`; 55 TCs)

</td>
<td align="left" valign="top">

11

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 4: Negative tests whose premise is not in ATL105 - the expected decline is not justified (`C-02`; 1 TCs)

</td>
<td align="left" valign="top">

24

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 5: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready (`I-01`; 278 TCs)

</td>
<td align="left" valign="top">

16

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 6: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) (`D-11`; 179 TCs)

</td>
<td align="left" valign="top">

1, 3, 22

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 7: 'Different terminal' negative tests use a terminal BUYPASS does not know (`C-07`; 9 TCs)

</td>
<td align="left" valign="top">

23

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 8: EMV chip data is generated, not captured from a card or simulator (`I-04`; 86 TCs)

</td>
<td align="left" valign="top">

17

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 9: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (`I-12`; 108 TCs)

</td>
<td align="left" valign="top">

19

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 10: Expiry format for stored credentials (entry mode 10) not stated (`S-01`; 27 TCs)

</td>
<td align="left" valign="top">

14

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 11: Expected Response Code not stated for a step, or several codes accepted (`C-04`; 68 TCs)

</td>
<td align="left" valign="top">

9

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 12: Totals Request device versions are generated placeholders (`I-05`; 16 TCs)

</td>
<td align="left" valign="top">

18

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 13: Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts (`S-06`; 8 TCs)

</td>
<td align="left" valign="top">

15

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 14: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (`Q-03`; 32 TCs)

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

No defect row: 1 × Information, 3 × Intended violation of a negative test (correct) in the sheet's examples; validator groups `INFO` 80 TC findings, `N-01` 25 TC findings (N-01 = intended violation of a negative test, INFO = information, V-01 = rule not applicable)

</td>
</tr>
<tr>
<td align="left" valign="top">

§ AI review (Copilot): 18 recorded results

</td>
<td align="left" valign="top">

NEEDS_SME 8 (rows 9-15); CONFIRMED 4 (rows 1-2, 19); REJECTED 4 (rows 22-24); COMPLIANT 2 (no defect; listed in the technical sheet)

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 1: Prompt Code is not valid (Other negative tests that break a second rule besides the one under test) (`D-09`)

</td>
<td align="left" valign="top">

2

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 2: Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

1

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 3: Follow-on steps send the keyed card's expiry as MMYY instead of YYMM (`D-16`)

</td>
<td align="left" valign="top">

10

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 4: The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test) (`D-09`)

</td>
<td align="left" valign="top">

22

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 5: Card read from the chip or stripe, but the card data is only an MMYY expiry (`D-13`)

</td>
<td align="left" valign="top">

11

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 6: The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

22

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 7: Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

3

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 8: Expected Response Code not stated for a step, or several codes accepted (`C-04`)

</td>
<td align="left" valign="top">

9

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 9: The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context) (`Q-03`)

</td>
<td align="left" valign="top">

4

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 10: The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context) (`Q-04`)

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

**173 TCs**<br>TC-019975 to TC-019986 (12 TCs)<br>TC-019989 to TC-019991 (3 TCs)<br>TC-019999 to TC-020004 (6 TCs)<br>TC-020006 to TC-020018 (13 TCs)<br>TC-020021 to TC-020024 (4 TCs)<br>TC-020032 to TC-020035 (4 TCs)<br>TC-020037, TC-020038<br>TC-020040 to TC-020043 (4 TCs)<br>TC-020045 to TC-020048 (4 TCs)<br>TC-020051, TC-020053<br>TC-020061 to TC-020063 (3 TCs)<br>TC-020066 to TC-020068 (3 TCs)<br>TC-020070, TC-020072, TC-020074, TC-020075<br>TC-020077 to TC-020080 (4 TCs)<br>TC-020082 to TC-020085 (4 TCs)<br>TC-020088, TC-020090<br>TC-020098 to TC-020100 (3 TCs)<br>TC-020103<br>TC-020105 to TC-020108 (4 TCs)<br>TC-020110 to TC-020113 (4 TCs)<br>TC-020116, TC-020118<br>TC-020126 to TC-020128 (3 TCs)<br>TC-020131<br>TC-020133 to TC-020136 (4 TCs)<br>TC-020138 to TC-020141 (4 TCs)<br>TC-020144, TC-020146<br>TC-020154 to TC-020156 (3 TCs)<br>TC-020159<br>TC-020161 to TC-020164 (4 TCs)<br>TC-020166 to TC-020169 (4 TCs)<br>TC-020172, TC-020173, TC-020181, TC-020182, TC-020186, TC-020187<br>TC-020189 to TC-020192 (4 TCs)<br>TC-020194 to TC-020197 (4 TCs)<br>TC-020200, TC-020202<br>TC-020210 to TC-020212 (3 TCs)<br>TC-020215, TC-020217, TC-020219, TC-020221, TC-020223, TC-020226<br>TC-020229, TC-020232, TC-020235, TC-020238<br>TC-020241 to TC-020270 (30 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(PINless debit requests send the BUYPASS fleet card type 001)<br>`D-11`

</td>
<td align="left" valign="top">

**PINless debit requests send the BUYPASS fleet card type 001.**<br><br>'0001' has Card Type '001', not 020 (Credit).<br><br>**Why (AI review):** Opened TD-TC-019975.json. This test of Accel PINless sends Prompt Code 0001; Appendix E-2b lists 001 as the BUYPASS fleet card type, and the request also carries fleet data. A PINless POS Debit card must be issued by a debit network, so 001 does not describe this card. The network's test data files use card type 020 in 171 and 001 in 193 files.<br><br>**Review:** ❌ confirmed by the AI review on TC-019975 (result `ad6252f5`, medium confidence); the other 172 listed TCs carry the same validator finding and were not reviewed one by one.<br><br>**Fix:** The card type a PINless POS Debit card is presented with (the validator proposes 020; BUYPASS to confirm), not the BUYPASS fleet card type<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)<br>
**ATL105 2026-3, PDF p.104** [AI review]: "Card must be issued by a supported Debit network" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=104)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=69)<br><br>
**Detailed report:** [easy-read card 2](<Accel_PINless_Defect_Sheet_Easy_Read.md#p2>) · [technical sheet, Defect 6](<Accel_PINless_Defect_Demo_Sheet.md#d6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019975** (BR20_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-019975.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `001` ❌<br>• **Account Number** = **`5532405945153473`**<br>• **Card Discretionary Block Data** = **`27112010510471945712`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 101 (Fleet), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Segment 102 (Product Code), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** '0001' has Card Type '001', not 020 (Credit). ❌<br>• **Actual** = `0001` ❌<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-019975.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_data/TD-TC-019975.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r2"></a>2

</td>
<td align="left" valign="top">

**20 TCs**<br>TC-020005 → TD-TC-020005.json<br>TC-020036 → TD-TC-020036.json<br>TC-020064 → TD-TC-020064.json<br>TC-020069 → TD-TC-020069.json<br>TC-020071 → TD-TC-020071.json<br>TC-020073 → TD-TC-020073.json<br>TC-020101 → TD-TC-020101.json<br>TC-020129 → TD-TC-020129.json<br>TC-020157 → TD-TC-020157.json<br>TC-020184 → TD-TC-020184.json<br>TC-020213 → TD-TC-020213.json<br>TC-020218 → TD-TC-020218.json<br>TC-020222 → TD-TC-020222.json<br>TC-020225 → TD-TC-020225.json<br>TC-020228 → TD-TC-020228.json<br>TC-020231 → TD-TC-020231.json<br>TC-020234 → TD-TC-020234.json<br>TC-020237 → TD-TC-020237.json<br>TC-020240 → TD-TC-020240.json<br>TC-020280 → TD-TC-020280.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(PINless debit negative tests also send the BUYPASS fleet card type 001)<br>`D-09`

</td>
<td align="left" valign="top">

**PINless debit negative tests also send the BUYPASS fleet card type 001.**<br><br>'0001' has Card Type '001', not 020 (Credit).<br><br>**Why (AI review):** Opened TD-TC-020005.json. This test of Accel PINless sends Prompt Code 0001; Appendix E-2b lists 001 as the BUYPASS fleet card type, and the request also carries fleet data. A PINless POS Debit card must be issued by a debit network, so 001 does not describe this card. The network's test data files use card type 020 in 171 and 001 in 193 files.<br><br>**Review:** ❌ confirmed by the AI review on TC-020005 (result `8ad364dd`, medium confidence); the other 19 listed TCs carry the same validator finding and were not reviewed one by one.<br><br>**Fix:** The card type a PINless POS Debit card is presented with (the validator proposes 020; BUYPASS to confirm), not the BUYPASS fleet card type<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)<br>
**ATL105 2026-3, PDF p.104** [AI review]: "Card must be issued by a supported Debit network" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=104)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=69)<br><br>
**Detailed report:** [easy-read card 1](<Accel_PINless_Defect_Sheet_Easy_Read.md#p1>) · [technical sheet, Defect 2](<Accel_PINless_Defect_Demo_Sheet.md#d2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020005** (BR20_TS1_TC33)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** Response / oracle check: Purchase/Capture → declined (issuer decline)<br>**File:** `TD-TC-020005.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `001` ❌<br>• **Account Number** = **`5128362933502478`**<br>• **Card Discretionary Block Data** = **`290220158236171`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 101 (Fleet), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Segment 102 (Product Code), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** '0001' has Card Type '001', not 020 (Credit). ❌<br>• **Actual** = `0001` ❌<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-020005.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_data/TD-TC-020005.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r3"></a>3

</td>
<td align="left" valign="top">

**2 TCs**<br>TC-020070 → TD-TC-020070.json<br>TC-020072 → TD-TC-020072.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The Approval Number is empty where the checker expects one)<br>`D-11`

</td>
<td align="left" valign="top">

**The Approval Number is empty where the checker expects one.**<br><br>**What the checker reports:** The field is empty, but the Approval Number is required on a reversal.<br><br>**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Populate Approval Number.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.361** (printed 13-28), Element 5 Approval Number (Chapter 13): "Required on reversals for matching information to the original purchase." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=361)<br>
**ATL105 2026-3, PDF p.361** (printed 13-28), Element 5 Approval Number (Chapter 13): "Fixed length of six alphanumeric characters; space-filled" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=361)<br>
**ATL105 2026-3, PDF p.361** (printed 13-28): definition of Element 5 Approval Number (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=361)<br>
**Compendium p.58**: Element 5 Approval Number, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=58)<br><br>
**Detailed report:** [easy-read card 7](<Accel_PINless_Defect_Sheet_Easy_Read.md#p7>) · [technical sheet, Defect 6](<Accel_PINless_Defect_Demo_Sheet.md#d6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020070** (BR20_TS3_TC29)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-020070.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5569955783211284`**<br>• **Card Discretionary Block Data** = **`3111`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **empty** ⚠️<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 101 (Fleet), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Segment 102 (Product Code), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Segment 111 (Variable Information), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What the checker reports.** The field is empty, but the Approval Number is required on a reversal. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-020070.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_data/TD-TC-020070.json#L23) → Standard Message Data Segment (Segment 100) → `ApprovalNumber`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r4"></a>4

</td>
<td align="left" valign="top">

**31 TCs**<br>TC-019976, TC-019982, TC-019983, TC-019989, TC-020008, TC-020014<br>TC-020015, TC-020021, TC-020038, TC-020045, TC-020051, TC-020075<br>TC-020082, TC-020088, TC-020103, TC-020110, TC-020116, TC-020131<br>TC-020138, TC-020144, TC-020159, TC-020166, TC-020172, TC-020187<br>TC-020194, TC-020200<br>TC-020271 to TC-020273 (3 TCs)<br>TC-020276, TC-020277<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 quote cited in the test case is not word for word on its page)<br>`Q-03`

</td>
<td align="left" valign="top">

**The ATL105 quote cited in the test case is not word for word on its page.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [easy-read card 9](<Accel_PINless_Defect_Sheet_Easy_Read.md#p9>) · [technical sheet, Defect 14](<Accel_PINless_Defect_Demo_Sheet.md#d14>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019976** (BR20_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-019976.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5532405945153473`**<br>• **Card Discretionary Block Data** = **`27112010510471945712`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 101 (Fleet), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Segment 102 (Product Code), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What the checker reports.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L2)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r5"></a>5

</td>
<td align="left" valign="top">

**1 TC**<br>TC-020280 → TD-TC-020280.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 rule exists, but the cited page does not state it)<br>`Q-04`

</td>
<td align="left" valign="top">

**The ATL105 rule exists, but the cited page does not state it.**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.96 (printed 10-17) does not say so.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203)<br><br>
**Detailed report:** [easy-read card 10](<Accel_PINless_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020280** (BR20_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-020280.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5568837298550706`**<br>• **Card Discretionary Block Data** = **`30052019022715688312`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 101 (Fleet), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Segment 102 (Product Code), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**What the checker reports.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 279](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L279)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r6"></a>6

</td>
<td align="left" valign="top">

**No TC exists** for these codes<br>Source: `accel_pinless_debit\test_cases\coverage_report.json` →<br>• `dimension_codes.transaction_type.missing` = `4`<br>• `dimension_codes.entry_mode.missing` = `80`, `86`, `95`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(spec values never tested)

</td>
<td align="left" valign="top">

**Transaction type `4` and POS entry modes `80`, `86`, `95` are expected but never used by a positive test case.**<br><br>The generator's own coverage report lists, per dimension, the codes it **expects** for this BR and the codes that appear **in a positive** test:<br>• **Transaction types** (Appendix G, compendium p.276): expects 3, positive tests use 2; missing: **`4`** = *Customer-activated Purchase/Capture Customer-activated purchase completion*<br>• **POS entry modes** (Appendix J, compendium p.280): expects 12, positive tests use 9; missing: **`80`** = *Chip card capable – unaltered track data read (contact EMV fallback to swiped)*; **`86`** = *Dual interface contactless chip to contact chip*; **`95`** = *ICC read – CVV data unreliable*<br><br>**Effect:** if the host mishandles these values, no positive test of this BR would catch it.<br><br>**Fix:** add at least one happy-path TC per missing code, or record an SME decision that the code is out of scope for this BR.

</td>
<td align="left" valign="top">

**Reference test case:** **TC-019975** (BR20_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Why this one:** it is the BR's first happy path; a test for a missing code would be this message with only that code changed.<br>**File:** `TD-TC-019975.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5532405945153473`**<br>• **Card Discretionary Block Data** = **`27112010510471945712`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 101 (Fleet), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Segment 102 (Product Code), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is missing.** no positive TC uses transaction types `4` (coverage report `in_a_positive` = `0`, `7`); no positive TC uses POS entry modes `80`, `86`, `95` (coverage report `in_a_positive` = `01`, `02`, `05`, `07`, `10`, `79`, `82`, `90`, `91`) ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r7"></a>7

</td>
<td align="left" valign="top">

**42 scenarios with no test cases** (no TD files exist)<br>• 14 × `@SUPERMARKET-ATTENDED`<br>• 14 × `@MAIL_ORDER-ATTENDED`<br>• 14 × `@UTILITIES-ATTENDED`<br>Source: `accel_pinless_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`; `skips_by_reason`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(scenarios deferred / skipped)

</td>
<td align="left" valign="top">

**42 of the 86 planned scenarios (49%) produced no test cases.**<br><br>A **scenario** is a combination of card program, transaction, entry mode and merchant context. The generator planned **86** for this BR and built test cases for **44**.<br><br>**Why the others are missing:**<br>• **14 scenarios**: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **14 scenarios**: *"deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **14 scenarios**: *"deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br><br>**Effect:** whole merchant contexts are untested until the SME decides.<br><br>**Fix:** get the SME decision on the deferred contexts, then regenerate.

</td>
<td align="left" valign="top">

**Example scenario (no test data):** **`TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED`**<br><br>**Step 1: Is there a TC?** No. The coverage report lists it under `scenarios.without_test_cases`, so no `TD-TC-…json` file exists.<br><br>**Step 2: Why not?** The coverage report gives the reason: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*.<br><br>**Step 3: Action.** The SME decides on the context → the generator regenerates → TCs and TDs are created.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r8"></a>8

</td>
<td align="left" valign="top">

**All 279 TCs** (rules are only checked inside other tests)<br>Source: `accel_pinless_debit\test_cases\coverage_report.json` → `rules`:<br>• `linked_request_rules` = **367**<br>• `tested_by_own_test_case` = **0**<br>• `referenced_on_happy_paths` = **367**<br>• `response_check_rules` = **11**

</td>
<td align="left" valign="top">

**Coverage gap**<br>(no dedicated test per spec rule)

</td>
<td align="left" valign="top">

**None of the 367 request rules has its own dedicated test case.**<br><br>The generator linked **367** spec rules to the request messages of this BR. `referenced_on_happy_paths` = 367: they are checked as side conditions inside happy-path tests, and `tested_by_own_test_case` = **0**. This BR has 58 negative / boundary TCs (`negative_share` = 0.208).<br><br>**Effect:** a happy path proves that a correct message is accepted; it does not prove that a wrong one is rejected.<br><br>**Fix:** treat the rule coverage as indirect only, and add focused negative TCs for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry), each breaking **one** rule.

</td>
<td align="left" valign="top">

**Example test case:** **TC-019975** (BR20_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**File:** `TD-TC-019975.json`<br><br>**Step 1: What the TC carries.** **12 `rule_checks`**, for example:<br>• **`LEG-TXN-TYPE`**: Prompt Code positions 1-1 must be in `0` (*Appendix G Transaction Type of the leg (element 78 p.400-401)*); sent `0` ✅<br>• **`LEG-ENTRY-MODE`**: Table 005 positions 1-2 must be in `05` (*Appendix J PAN Entry Mode (Table 005 positions 1-2, p.638; follow-on 90 → 02)*); sent `05` ✅<br>• **`LEG-EMV-SEGMENT`**: Table None positions None-None must be in  (*Segment 130 required for EMV (p.203/206)*)<br><br>**Step 2: What this proves.** Only that a **correct** value is accepted.<br><br>**Step 3: What is missing.** The coverage report counts `tested_by_own_test_case` = 0: no TC was built to break one of these rules on its own and expect the decline.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r9"></a>9

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-020070 → TD-TC-020070.json (NEEDS_SME `99991e96`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (67):**<br>TC-019992, TC-019993<br>TC-019995 to TC-019997 (3 TCs)<br>TC-020025, TC-020026<br>TC-020028 to TC-020030 (3 TCs)<br>TC-020054, TC-020055<br>TC-020057 to TC-020059 (3 TCs)<br>TC-020072, TC-020074, TC-020091, TC-020092<br>TC-020094 to TC-020096 (3 TCs)<br>TC-020119, TC-020120<br>TC-020122 to TC-020124 (3 TCs)<br>TC-020147, TC-020148<br>TC-020150 to TC-020152 (3 TCs)<br>TC-020174, TC-020175<br>TC-020177 to TC-020179 (3 TCs)<br>TC-020203, TC-020204<br>TC-020206 to TC-020208 (3 TCs)<br>TC-020215 to TC-020217 (3 TCs)<br>TC-020219 to TC-020221 (3 TCs)<br>TC-020223, TC-020224, TC-020226, TC-020227, TC-020229, TC-020230<br>TC-020232, TC-020233, TC-020235, TC-020236, TC-020238, TC-020239<br>TC-020257 to TC-020263 (7 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`C-04`

</td>
<td align="left" valign="top">

**The test case accepts several response codes or leaves the expected code open.**<br><br>The definition accepts more than one Response Code (or none) for a step. Without a verified single code the test cannot fail for the right reason; the code must come from BUYPASS or a reference run.<br><br>**Action:** An operation-specific Response Code oracle<br><br>
**Recorded reviews:** `99991e96`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Accel_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 11](<Accel_PINless_Defect_Demo_Sheet.md#d11>) · [easy-read card 8](<Accel_PINless_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020070** (BR20_TS3_TC29)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-020070.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Expected Response Code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-020070.json. ⚠️<br><br>**Step 4: Action.** An operation-specific Response Code oracle

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r10"></a>10

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-019987 → TD-TC-019987.step1.purchase.json, TD-TC-019987.step2.timeout-reversal.json (NEEDS_SME `4fa4b580`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (63):**<br>TC-019988<br>TC-019992 to TC-019997 (6 TCs)<br>TC-020019, TC-020020<br>TC-020025 to TC-020030 (6 TCs)<br>TC-020049, TC-020050<br>TC-020054 to TC-020059 (6 TCs)<br>TC-020086, TC-020087<br>TC-020091 to TC-020096 (6 TCs)<br>TC-020114, TC-020115<br>TC-020119 to TC-020124 (6 TCs)<br>TC-020142, TC-020143<br>TC-020147 to TC-020152 (6 TCs)<br>TC-020170, TC-020171<br>TC-020174 to TC-020179 (6 TCs)<br>TC-020198, TC-020199<br>TC-020203 to TC-020208 (6 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`D-16`

</td>
<td align="left" valign="top">

**The follow-on expiry format is stated only for credit, debit and stored value cards.**<br><br>The follow-on step repeats the keyed MMYY expiry, which read as YYMM is not a valid month. ATL105 states the YYMM follow-on format for credit, debit and stored value processing, but not for these card families; the statement is not generalized.<br><br>**Action:** BUYPASS-confirmed follow-on card data format for Accel PINless (if YYMM as for credit, debit and stored value: 3201)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15) [AI review]: "followed by the 4 digit Expiration Date (Storage format – YYMM)" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br><br>
**Recorded reviews:** `4fa4b580`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Accel_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 1](<Accel_PINless_Defect_Demo_Sheet.md#d1>) · [easy-read card 3](<Accel_PINless_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019987** (BR20_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-019987.step1.purchase.json`, `TD-TC-019987.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 -> CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0132 (step 1 keyed MMYY 0132; Table 005=051)` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-019987.step1.purchase.json and TD-TC-019987.step2.timeout-reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0132) and repeats 0132, which read in the storage format YYMM is month 32 - not a valid month. ATL105 states the YYMM follow-on storage format for credit, debit and stored value processing, but not for PINless POS Debit card processing; that statement is not generalized to Accel PINless. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed follow-on card data format for Accel PINless (if YYMM as for credit, debit and stored value: 3201)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r11"></a>11

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-019987 → TD-TC-019987.step1.purchase.json, TD-TC-019987.step2.timeout-reversal.json (NEEDS_SME `a29c0038`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (54):**<br>TC-019988<br>TC-019992 to TC-019998 (7 TCs)<br>TC-020019, TC-020020<br>TC-020025 to TC-020031 (7 TCs)<br>TC-020049, TC-020050<br>TC-020054 to TC-020060 (7 TCs)<br>TC-020086, TC-020087<br>TC-020091 to TC-020097 (7 TCs)<br>TC-020198, TC-020199<br>TC-020203 to TC-020209 (7 TCs)<br>TC-020216, TC-020220, TC-020224, TC-020227, TC-020239<br>TC-020271 to TC-020273 (3 TCs)<br>TC-020276, TC-020277<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`D-13`

</td>
<td align="left" valign="top">

**Chip-read requests carry only a 4-digit expiry, and the compendium does not define chip card data.**<br><br>The requests are chip, contactless or partial-track reads whose card data is only 4 digits. The basis rules describe Track 2 parsing of a swipe and the keyed expiry, so no chip card-data layout is invented.<br><br>**Action:** Resolve the card-data layout against the actual source card data<br><br>**Specification check:**<br>
**ELEM-A-RULE-010** (compendium p.79) [AI review]: "Track 2 swipe → data between sentinels split at =" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=79>)<br><br>
**Recorded reviews:** `a29c0038`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Accel_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 3](<Accel_PINless_Defect_Demo_Sheet.md#d3>) · [easy-read card 5](<Accel_PINless_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019987** (BR20_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-019987.step1.purchase.json`, `TD-TC-019987.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 1 Segment 100 -> CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0132; Table 005=051` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-019987.step1.purchase.json (line 15) and the sidecar. The request is a contact chip test (Table 005 = 051, a negative test: Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined). The basis rules describe Track 2 parsing of a swipe and the keyed expiry; they do not directly define this card-data content, so no layout is invented. ⚠️<br><br>**Step 4: Action.** Resolve the card-data layout against the actual source card data

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r12"></a>12

</td>
<td align="left" valign="top">

**1 reviewed TC** (2 results)<br>TC-020159 → TD-TC-020159.json (NEEDS_SME `0c540459`, NEEDS_SME `72b25a90`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Response tables that depend on a request flag cannot be checked from the request alone.**<br><br>These v2026-5 rules describe tables the host returns (K-034, K-038, K-039, K-044, K-045, K-046, K-047) only when the request sets the matching Table 049 sub-table. The opened requests were checked for the flag, but no captured host response is delivered, so the returned table's presence, value and length cannot be certified from the test data.<br><br>**Action:** Check each returned table against its request flag once a captured host response is available<br><br>**Specification check:**<br>
**ADDINFO-RULE-058** (compendium p.265) [AI review]: "Table 039 returned only when request had I-049/26" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=265>)<br>
**ADDINFO-RULE-061** (compendium p.265) [AI review]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=265>)<br><br>
**Recorded reviews:** `0c540459` · `72b25a90`; **NEEDS_SME** 2; confidence `medium` 2<br>**Detailed report:** [technical sheet, AI review](<Accel_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020159** (BR20_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-020159.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/26; response K-039`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; gating sub-table 26 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-020159.json and its sidecar. The request lacks Table 049 sub-table 26, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Check a returned Table 039 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r13"></a>13

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-019991 → TD-TC-019991.json (NEEDS_SME `43d14513`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The Incremental Authorization transaction number is still a client / simulator value.**<br><br>Table 082 carries an awaited client value. A single original request with a provisional value cannot show that the number is unique per terminal or that it is repeated on every follow-on of the series.<br><br>**Action:** Unique TTN per open original IA; retained across its series<br><br>**Specification check:**<br>
**VARINFO-RULE-196** (compendium p.263) [AI review]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=263>)<br><br>
**Recorded reviews:** `43d14513`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Accel_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019991** (BR20_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-019991.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 -> Table 082`<br><br>**Step 2: What the test data sends / setup.** `0830; awaiting_client_value` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-019991.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. ⚠️<br><br>**Step 4: Action.** Unique TTN per open original IA; retained across its series

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r14"></a>14

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-020159 → TD-TC-020159.json (NEEDS_SME `387866e4`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (26):**<br>TC-020161 → TD-TC-020161.json<br>TC-020162 → TD-TC-020162.json<br>TC-020163 → TD-TC-020163.json<br>TC-020164 → TD-TC-020164.json<br>TC-020166 → TD-TC-020166.json<br>TC-020167 → TD-TC-020167.json<br>TC-020168 → TD-TC-020168.json<br>TC-020169 → TD-TC-020169.json<br>TC-020170 → TD-TC-020170.step1.purchase.json, TD-TC-020170.step2.timeout-reversal.json<br>TC-020171 → TD-TC-020171.step1.purchase.json, TD-TC-020171.step2.timeout-reversal.json<br>TC-020172 → TD-TC-020172.json<br>TC-020173 → TD-TC-020173.json<br>TC-020174 → TD-TC-020174.step1.purchase.json, TD-TC-020174.step2.timeout-reversal.json<br>TC-020175 → TD-TC-020175.step1.purchase.json, TD-TC-020175.step2.timeout-reversal.json, TD-TC-020175.step3.timeout-reversal.json<br>TC-020176 → TD-TC-020176.step1.purchase.json, TD-TC-020176.step2.timeout-reversal.json<br>TC-020177 → TD-TC-020177.step1.purchase.json, TD-TC-020177.step2.timeout-reversal.json<br>TC-020178 → TD-TC-020178.step1.purchase.json, TD-TC-020178.step2.timeout-reversal.json<br>TC-020179 → TD-TC-020179.step1.purchase.json, TD-TC-020179.step2.timeout-reversal.json, TD-TC-020179.step3.timeout-reversal.json, TD-TC-020179.step4.timeout-reversal.json<br>TC-020180 → TD-TC-020180.step1.purchase.json, TD-TC-020180.step2.totals.json<br>TC-020181 → TD-TC-020181.json<br>TC-020182 → TD-TC-020182.json<br>TC-020184 → TD-TC-020184.json<br>TC-020186 → TD-TC-020186.json<br>TC-020235 → TD-TC-020235.json<br>TC-020236 → TD-TC-020236.step1.return.json, TD-TC-020236.step2.totals.json<br>TC-020237 → TD-TC-020237.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-01`

</td>
<td align="left" valign="top">

**The expiry format for stored credentials (entry mode 10) is not stated in ATL105.**<br><br>The requests use stored-credential entry mode 10. The only expiry-format rule read (MMYY) is for manually keyed cards and cannot decide the stored-credential layout.<br><br>**Action:** Clarify the expiry format for stored credentials<br><br>**Specification check:**<br>
**ELEM-A-RULE-036** (compendium p.80) [AI review]: "Manually keyed card → expiration date MMYY in No. 12" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=80>)<br><br>
**Recorded reviews:** `387866e4`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Accel_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 10](<Accel_PINless_Defect_Demo_Sheet.md#d10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020159** (BR20_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-020159.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 -> CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0931` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-020159.json. The opened request uses stored-credential entry mode 10, not manual entry. The cited MMYY rule is conditional on manually keyed cards and cannot decide the stored-credential layout. ⚠️<br><br>**Step 4: Action.** Clarify the expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r15"></a>15

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-020216 → TD-TC-020216.step1.return.json, TD-TC-020216.step2.totals.json (NEEDS_SME `c79a756a`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (7):**<br>TC-020220 → TD-TC-020220.step1.return.json, TD-TC-020220.step2.totals.json<br>TC-020224 → TD-TC-020224.step1.return.json, TD-TC-020224.step2.totals.json<br>TC-020227 → TD-TC-020227.step1.return.json, TD-TC-020227.step2.totals.json<br>TC-020230 → TD-TC-020230.step1.return.json, TD-TC-020230.step2.totals.json<br>TC-020233 → TD-TC-020233.step1.return.json, TD-TC-020233.step2.totals.json<br>TC-020236 → TD-TC-020236.step1.return.json, TD-TC-020236.step2.totals.json<br>TC-020239 → TD-TC-020239.step1.return.json, TD-TC-020239.step2.totals.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-06`

</td>
<td align="left" valign="top">

**ATL105 does not define the sign of a negative totals amount after a return.**<br><br>A Merchandise Return reduces the dollar total; no signed representation of a negative amount is defined and the sidecars await the device totals.<br><br>**Action:** BUYPASS-confirmed encoding of a negative amount after the return<br><br>**Specification check:**<br>
**CODE-RULE-052** (compendium p.292) [AI review]: "Merchandise Return +count/−amount" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=292>)<br><br>
**Recorded reviews:** `c79a756a`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Accel_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 13](<Accel_PINless_Defect_Demo_Sheet.md#d13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020216** (BR20_TS9_TC3)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-020216.step1.return.json`, `TD-TC-020216.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 -> totals`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-020216.step1.return.json, TD-TC-020216.step2.totals.json. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed encoding of a negative amount after the return

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r16"></a>16

</td>
<td align="left" valign="top">

**278 TCs** (validator rule `TERMINAL_PLACEHOLDER`)<br>TC-019975 to TC-020038 (64 TCs)<br>TC-020040 to TC-020043 (4 TCs)<br>TC-020045 to TC-020051 (7 TCs)<br>TC-020053 to TC-020064 (12 TCs)<br>TC-020066 to TC-020075 (10 TCs)<br>TC-020077 to TC-020080 (4 TCs)<br>TC-020082 to TC-020088 (7 TCs)<br>TC-020090 to TC-020101 (12 TCs)<br>TC-020103<br>TC-020105 to TC-020108 (4 TCs)<br>TC-020110 to TC-020116 (7 TCs)<br>TC-020118 to TC-020129 (12 TCs)<br>TC-020131<br>TC-020133 to TC-020136 (4 TCs)<br>TC-020138 to TC-020144 (7 TCs)<br>TC-020146 to TC-020157 (12 TCs)<br>TC-020159<br>TC-020161 to TC-020164 (4 TCs)<br>TC-020166 to TC-020182 (17 TCs)<br>TC-020184, TC-020186, TC-020187<br>TC-020189 to TC-020192 (4 TCs)<br>TC-020194 to TC-020200 (7 TCs)<br>TC-020202 to TC-020213 (12 TCs)<br>TC-020215 to TC-020273 (59 TCs)<br>TC-020276, TC-020277, TC-020280<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Terminal Identifier is a generated placeholder)<br>`I-01`

</td>
<td align="left" valign="top">

**The Terminal Identifier is a generated placeholder, yet the test cases are marked ready.**<br><br>**What the validator reports:**<br>• The Terminal Identifier is a placeholder: The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.<br><br>**BA explanation:** *"Every request uses a made-up terminal. BUYPASS only accepts terminals it has set up, so these tests cannot run until the real Terminal ID is supplied - and they should not be 'ready' until then."*<br><br>**Expected:** Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.<br><br>**How to check:** merchant_provenance = placeholder; flags MERCHANT_PLACEHOLDER.<br><br>**Action:**<br>• Client / BUYPASS supply the real Terminal Identifier of the merchant's terminal; every step uses it and the Segment 100 length is recalculated.<br>• A test case with a placeholder terminal has a status other than 'ready'.<br>• A regression check flags 'ready' test cases whose merchant is a placeholder.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "The Terminal Identifier must be assigned by and set up at BUYPASS." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code)." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br><br>
**Detailed report:** [technical sheet, Defect 5](<Accel_PINless_Defect_Demo_Sheet.md#d5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019975** (BR20_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-019975.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5532405945153473`**<br>• **Card Discretionary Block Data** = **`27112010510471945712`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`** ⚠️<br><br>**Step 3: Segment 101 (Fleet), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Segment 102 (Product Code), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is awaited.** The Terminal Identifier is a placeholder ⚠️<br>• **Where** = `Standard Message Data Segment -> TerminalIdentifier (every step)`<br>• **Actual** = `JX41894821001` ⚠️<br>• **Expected** = Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location.<br><br>**Why:** The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r17"></a>17

</td>
<td align="left" valign="top">

**86 TCs** (validator rules: `EMV_CA_CHECKSUM_SAMPLE` 86, `EMV_PLACEHOLDER_CRYPTO` 86, `EMV_CONTACTLESS_TEMPLATE` 43)<br>TC-019975 to TC-020037 (63 TCs)<br>TC-020215 to TC-020222 (8 TCs)<br>TC-020241, TC-020242<br>TC-020248 to TC-020251 (4 TCs)<br>TC-020257, TC-020258, TC-020264, TC-020265<br>TC-020271 to TC-020273 (3 TCs)<br>TC-020276, TC-020277<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(EMV chip data is generated, not from a card / simulator)<br>`I-04`

</td>
<td align="left" valign="top">

**EMV chip data is generated, not captured from a card or simulator.**<br><br>**What the validator reports:**<br>• The CA Public Key File Checksum is a sample value: The format is right (25 digits), but the value must be the checksum received in the device's last CA Public Key File Load; the test case marks it as a configured test-data value.<br>• Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders: ATL105 requires the exact values from the card-to-terminal interface; generated values cannot be authenticated by the issuer.<br>• Contactless chip data reuses the contact tag set: The contactless request carries the same tags as the contact requests and no contactless-specific tag (9F6E, 9F6D, 9F7C, 9F66). ATL105 Appendix R lists an example only, so this cannot be decided from the spec.<br><br>**BA explanation:** *"Cryptogram, counters and terminal results in the chip data are generated values. The issuer cannot validate them, so the test needs chip data from the client's test card or simulator."*<br><br>**Expected:** Confirm the checksum of the host's current CA Public Key file before execution. Produce the chip data with a card simulator / HSM before execution.<br><br>**How to check:** See the EMV finding text in the guide / sheet.<br><br>**Action:**<br>• Element 190 comes from the client's test card or simulator; the CA Public Key checksum comes from the current key load.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.470** (printed 13-137), Element 187 CA Public Key File Checksum (Chapter 13): "Once received, the checksum must be used for all subsequent EMV transaction requests from this device." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=470>)<br>
**ATL105 2026-3, PDF p.471** (printed 13-138), Element 190 EMV Chip Data (Chapter 13): "All data elements must contain the exact values that were present on the card to terminal interface." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=471>)<br>
**ATL105 2026-3, PDF p.690** (printed Appendix R-1), Appendix R. EMV Chip Data Example: "The below table does not contain complete list of tags." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=690>)<br><br>
**Detailed report:** [technical sheet, Defect 8](<Accel_PINless_Defect_Demo_Sheet.md#d8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019975** (BR20_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-019975.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5532405945153473`**<br>• **Card Discretionary Block Data** = **`27112010510471945712`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 101 (Fleet), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Segment 102 (Product Code), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: Segment 130 (EMV Request), Length `0204`.** ⚠️<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is awaited.** The CA Public Key File Checksum is a sample value ⚠️<br>• **Where** = `EMV Request Data Segment -> CAPublicKeyFileChecksum (every EMV request)`<br>• **Actual** = `2012091700000100000102171` ⚠️<br>• **Expected** = Confirm the checksum of the host's current CA Public Key file before execution.<br><br>**Why:** The format is right (25 digits), but the value must be the checksum received in the device's last CA Public Key File Load; the test case marks it as a configured test-data value.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r18"></a>18

</td>
<td align="left" valign="top">

**16 TCs** (validator rule `TOTALS_VERSION_PLACEHOLDER`)<br>TC-019998 → TD-TC-019998.step1.purchase.json, TD-TC-019998.step2.totals.json<br>TC-020031 → TD-TC-020031.step1.purchase.json, TD-TC-020031.step2.totals.json<br>TC-020060 → TD-TC-020060.step1.purchase.json, TD-TC-020060.step2.totals.json<br>TC-020097 → TD-TC-020097.step1.purchase.json, TD-TC-020097.step2.totals.json<br>TC-020125 → TD-TC-020125.step1.purchase.json, TD-TC-020125.step2.totals.json<br>TC-020153 → TD-TC-020153.step1.purchase.json, TD-TC-020153.step2.totals.json<br>TC-020180 → TD-TC-020180.step1.purchase.json, TD-TC-020180.step2.totals.json<br>TC-020209 → TD-TC-020209.step1.purchase.json, TD-TC-020209.step2.totals.json<br>TC-020216 → TD-TC-020216.step1.return.json, TD-TC-020216.step2.totals.json<br>TC-020220 → TD-TC-020220.step1.return.json, TD-TC-020220.step2.totals.json<br>TC-020224 → TD-TC-020224.step1.return.json, TD-TC-020224.step2.totals.json<br>TC-020227 → TD-TC-020227.step1.return.json, TD-TC-020227.step2.totals.json<br>TC-020230 → TD-TC-020230.step1.return.json, TD-TC-020230.step2.totals.json<br>TC-020233 → TD-TC-020233.step1.return.json, TD-TC-020233.step2.totals.json<br>TC-020236 → TD-TC-020236.step1.return.json, TD-TC-020236.step2.totals.json<br>TC-020239 → TD-TC-020239.step1.return.json, TD-TC-020239.step2.totals.json

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Totals Request device versions are generated placeholders)<br>`I-05`

</td>
<td align="left" valign="top">

**Totals Request device versions are generated placeholders.**<br><br>**What the validator reports:**<br>• The device version fields of the Totals Request are generated values: ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.<br><br>**Expected:** Use the versions of the certified device that runs the test.<br><br>**How to check:** Hardware/Software/Firmware Version hold random strings.<br><br>**Action:**<br>• Client to supply the versions of the certified device.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.379** (printed 13-46), Element 43 Hardware Version (Chapter 13): "Fixed length of four or eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=379>)<br>
**ATL105 2026-3, PDF p.407** (printed 13-74), Element 96 Software Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=407>)<br>
**ATL105 2026-3, PDF p.377** (printed 13-44), Element 39 Firmware Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=377>)<br><br>
**Detailed report:** [technical sheet, Defect 12](<Accel_PINless_Defect_Demo_Sheet.md#d12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019998** (BR20_TS1_TC26)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-019998.step1.purchase.json`, `TD-TC-019998.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-019998.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5564062203653222`**<br>• **Card Discretionary Block Data** = **`0728`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-019998.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`** ⚠️<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Card Label** = **`CC  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br>• **Grand Total** = **`00001500`**<br><br>**What is awaited.** The device version fields of the Totals Request are generated values ⚠️<br>• **Where** = `TD-TC-019998.step2.totals.json -> Totals Data Segment`<br>• **Actual** = `NUUF3BUH, T3ZD43DL, C1JX3KGE` ⚠️<br>• **Expected** = Use the versions of the certified device that runs the test.<br><br>**Why:** ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r19"></a>19

</td>
<td align="left" valign="top">

**108 TCs** (validator rule `KB_DECLARED_STAND_IN`)<br>Reviewed by the AI: TC-019987 (CONFIRMED `ebf9d4ef`), TC-019992 (CONFIRMED `e95db2c9`)<br>TC-019987, TC-019988<br>TC-019992 to TC-019999 (8 TCs)<br>TC-020005, TC-020019, TC-020020, TC-020023<br>TC-020025 to TC-020031 (7 TCs)<br>TC-020036, TC-020049, TC-020050<br>TC-020054 to TC-020061 (8 TCs)<br>TC-020064, TC-020086, TC-020087<br>TC-020091 to TC-020098 (8 TCs)<br>TC-020101, TC-020114, TC-020115<br>TC-020119 to TC-020126 (8 TCs)<br>TC-020129, TC-020142, TC-020143<br>TC-020147 to TC-020154 (8 TCs)<br>TC-020157, TC-020170, TC-020171<br>TC-020174 to TC-020180 (7 TCs)<br>TC-020184, TC-020198, TC-020199<br>TC-020203 to TC-020210 (8 TCs)<br>TC-020213, TC-020216, TC-020218, TC-020220, TC-020222, TC-020224<br>TC-020225, TC-020227, TC-020228, TC-020230, TC-020231, TC-020233<br>TC-020234, TC-020236, TC-020237, TC-020239, TC-020240<br>TC-020271 to TC-020273 (3 TCs)<br>TC-020276, TC-020277<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value))<br>`I-12`

</td>
<td align="left" valign="top">

**Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value).**<br><br>**What the validator reports:**<br>• Declared stand-in (awaiting_client_value): Account Number: Declared stand-in: test_data_meta/TD-TC-019987.step1.purchase.meta.json lists AccountNumber = '5567696761891521' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5567696761891521'.<br><br>**Why it matters:** Declared stand-in: test_data_meta/TD-TC-019987.step2.timeout-reversal.meta.json lists AccountNumber = '5567696761891521' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5567696761891521'.<br><br>**Expected:** Client to supply the value; recalculate the segment length when it is filled in.<br><br>**How to check:** Open the step's test_data_meta/&lt;file&gt;.meta.json: valueSubstitutions lists the field with kind awaiting_client_value; the test case lists it in awaiting_inputs.<br><br>**Action:**<br>• Client to supply the value; recalculate the segment length when it is filled in.<br><br>**AI review:** **CONFIRMED** for TC-019987 (`ebf9d4ef`): Opened TD-TC-019987.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.; **CONFIRMED** for TC-019992 (`e95db2c9`): Opened TD-TC-019992.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.<br><br>
**Detailed report:** [technical sheet, Defect 9](<Accel_PINless_Defect_Demo_Sheet.md#d9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019987** (BR20_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-019987.step1.purchase.json`, `TD-TC-019987.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-019987.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5567696761891521`** ⚠️<br>• **Card Discretionary Block Data** = **`0132`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-019987.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5567696761891521`**<br>• **Card Discretionary Block Data** = **`0132`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is awaited.** Declared stand-in (awaiting_client_value): Account Number ⚠️<br>• **Where** = `TD-TC-019987.step1.purchase.json -> Standard Message Data Segment -> AccountNumber`<br>• **Actual** = `5567696761891521` ⚠️<br>• **Expected** = Client to supply the value; recalculate the segment length when it is filled in.<br><br>**Why:** Declared stand-in: test_data_meta/TD-TC-019987.step1.purchase.meta.json lists AccountNumber = '5567696761891521' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5567696761891521'.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r20"></a>20

</td>
<td align="left" valign="top">

**All 279 TCs** by status (`status` field in `test_cases.jsonl`):<br>• **`pending_sme`**: **279**<br><br>Scenario mapping (`requirements_scenarios\business_scenarios.json`): `unconfirmed` 86; open SME questions: 20<br><br>Validator result: BLOCKED 4 · FAIL 274 · REVIEW 1

</td>
<td align="left" valign="top">

**Execution readiness blocker**

</td>
<td align="left" valign="top">

**None of the 279 test cases is marked ready to run; every test case waits for an SME decision on the scenario mapping.**<br><br>The generator gives every TC a **status**:<br>• **`pending_sme`** (279): the TC's scenario is not confirmed (`scenario_status` = `unconfirmed` on 279 TCs, `requires_sme` = true on 279). The generator's mapping of this BR's dimension pairs waits for an SME answer: `open_pair_questions.json` lists **20** questions (`txn_category-entry_mode` 11, `program-entry_mode` 8, `program-network` 1).<br><br>**Client inputs named in the TCs** (`awaiting_inputs`, TCs that name them):<br>• Terminal Identifier registered with BUYPASS (the merchant is a placeholder): 246<br>• Segment 100 Account Number - awaiting a client-supplied value: 85<br>• Segment 111 Variable Information Length [3] - Table 006 length follows its awaited data: 45<br>• Segment 111 Variable Information [3] - Table 006: Table 006 Currency Code Information data from the client's test data (the layout gives no single spec value) - p.555…: 45<br>• Segment 104 client capability: Does the merchant capture purchase-card data?: 32<br>• Segment 114 client capability: Does the merchant send SKU data?: 32<br><br>**SME notes in the TCs** (`conformance_notes`): *"EMV AID for ACCEL PINLESS_DEBIT pending SME (SME-EMV-01)"* (87 TCs)<br><br>**Effect:** the run set is generated and validated, but almost none of it can be executed yet.<br><br>**Action:** the SME answers the open mapping questions (unblocks the `pending_sme` TCs), the client supplies the awaited values (rows 16-19), and the generator rechecks the blocked TCs.

</td>
<td align="left" valign="top">

**Test case:** **TC-019975** (BR20_TS1_TC3), the BR's first happy path<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-019975.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5532405945153473`**<br>• **Card Discretionary Block Data** = **`27112010510471945712`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 101 (Fleet), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Segment 102 (Product Code), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Why it cannot run yet.**<br>• `status` = `pending_sme`; `scenario_status` = `unconfirmed`; `requires_sme` = `true` ⚠️<br>• Open SME questions for scenario `BR20_TS1`: `Q-program-network-PINLESS_DEBIT-ACCEL` (pair `program-network`: *PINless POS Debit* × *Accel*); `Q-program-entry_mode-PINLESS_DEBIT-EMV_CONTACT` (pair `program-entry_mode`: *PINless POS Debit* × *EMV Contact Chip*) ⚠️<br>• Awaiting: *"Terminal Identifier of merchant M01 registered with the host (merchants.json terminal_id); JX41894821001 is a same-layout generated value"* ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r21"></a>21

</td>
<td align="left" valign="top">

**28 TCs** affected; **39 findings** (no test-data change for the rejected examples)<br>Validator rule → findings / TCs:<br>• `COF_INDICATORS_MISSING` (D-09/D-11) → 38 / 27<br>• `X_NEG_PREMISE` (C-02) → 1 / 1

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(rules written for MasterCard Credit)

</td>
<td align="left" valign="top">

**The validator applies MasterCard Credit rules to this pinless debit BR, so these findings do not fit the card family under test.**<br><br>Validator result of this BR: FAIL 274 of 279 TCs (MasterCard Credit itself: FAIL 34 of 839). The rules concerned:<br>• **`COF_INDICATORS_MISSING`** expects the MasterCard MIT/CIT table (Table 056 sub-table 09) on credential-on-file requests (row 22)<br>• **`X_NEG_PREMISE`** checks the 'not supported' premise of negative tests against the credit card list (row 24)<br><br>**Review:** the AI review rejected the reviewed example of each rule (rows named above). The other findings of the same rules were not reviewed one by one; they stay listed in the easy-read sheet. This is a validator limitation, not proof that every listed request is correct.<br><br>**Action (framework owners):** make these rules network-aware before the next run. **Don't raise them as test-data defects** without checking the card family's own rules.

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** network-specific validation<br><br>**Step 1: Which rules?** The 2 validator rules in column 2. ⚠️<br><br>**Step 2: What was checked.** One reviewed example per rule, rejected with the evidence in its own row.<br><br>**Step 3: What is missing.** The other findings of those rules were not reviewed one by one.<br><br>**Step 4: Action.** Read the rows named in the description, then check the remaining TCs of a rule only if the rule is made network-aware.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r22"></a>22

</td>
<td align="left" valign="top">

**2 reviewed TCs**<br>TC-020170 → TD-TC-020170.step1.purchase.json, TD-TC-020170.step2.timeout-reversal.json (REJECTED `a97829d3`)<br>TC-020159 → TD-TC-020159.json (REJECTED `d3630d8b`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (25):**<br>TC-020161 → TD-TC-020161.json<br>TC-020162 → TD-TC-020162.json<br>TC-020163 → TD-TC-020163.json<br>TC-020164 → TD-TC-020164.json<br>TC-020166 → TD-TC-020166.json<br>TC-020167 → TD-TC-020167.json<br>TC-020168 → TD-TC-020168.json<br>TC-020169 → TD-TC-020169.json<br>TC-020171 → TD-TC-020171.step1.purchase.json, TD-TC-020171.step2.timeout-reversal.json<br>TC-020172 → TD-TC-020172.json<br>TC-020173 → TD-TC-020173.json<br>TC-020174 → TD-TC-020174.step1.purchase.json, TD-TC-020174.step2.timeout-reversal.json<br>TC-020175 → TD-TC-020175.step1.purchase.json, TD-TC-020175.step2.timeout-reversal.json, TD-TC-020175.step3.timeout-reversal.json<br>TC-020176 → TD-TC-020176.step1.purchase.json, TD-TC-020176.step2.timeout-reversal.json<br>TC-020177 → TD-TC-020177.step1.purchase.json, TD-TC-020177.step2.timeout-reversal.json<br>TC-020178 → TD-TC-020178.step1.purchase.json, TD-TC-020178.step2.timeout-reversal.json<br>TC-020179 → TD-TC-020179.step1.purchase.json, TD-TC-020179.step2.timeout-reversal.json, TD-TC-020179.step3.timeout-reversal.json, TD-TC-020179.step4.timeout-reversal.json<br>TC-020180 → TD-TC-020180.step1.purchase.json, TD-TC-020180.step2.totals.json<br>TC-020181 → TD-TC-020181.json<br>TC-020182 → TD-TC-020182.json<br>TC-020184 → TD-TC-020184.json<br>TC-020186 → TD-TC-020186.json<br>TC-020235 → TD-TC-020235.json<br>TC-020236 → TD-TC-020236.step1.return.json, TD-TC-020236.step2.totals.json<br>TC-020237 → TD-TC-020237.json

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-09`, `D-11`

</td>
<td align="left" valign="top">

**The MasterCard MIT/CIT table is not required for this card brand.**<br><br>The credential-on-file requests already send Table 032/08 and Table 049/02; the only missing item the validator names is Table 056 sub-table 09, which ATL105 describes for the MasterCard card type.<br><br>**Conclusion:** No Table 056 sub-table 09 for an Accel PINless card; the COF indicators 032/08 and 049/02 are sent<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.142** (printed 10-65) [AI review]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=142>)<br><br>
**Recorded reviews:** `a97829d3` · `d3630d8b`; **REJECTED** 2; confidence `high` 2<br>**Detailed report:** [technical sheet, AI review](<Accel_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 6](<Accel_PINless_Defect_Demo_Sheet.md#d6>) · [technical sheet, Defect 2](<Accel_PINless_Defect_Demo_Sheet.md#d2>) · [easy-read card 4](<Accel_PINless_Defect_Sheet_Easy_Read.md#p4>) · [easy-read card 6](<Accel_PINless_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020170** (BR20_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-020170.step1.purchase.json`, `TD-TC-020170.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 1 Segment 111 -> Table 056 sub-table 09`<br><br>**Step 2: What the test data sends / setup.** `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-020170.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is an Accel PINless test.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** No Table 056 sub-table 09 for an Accel PINless card; the COF indicators 032/08 and 049/02 are sent

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r23"></a>23

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-019988 → TD-TC-019988.step1.purchase.json, TD-TC-019988.step2.timeout-reversal.json (REJECTED `1ff5a5f4`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (8):**<br>TC-020020 → TD-TC-020020.step1.purchase.json, TD-TC-020020.step2.timeout-reversal.json<br>TC-020050 → TD-TC-020050.step1.purchase.json, TD-TC-020050.step2.timeout-reversal.json<br>TC-020087 → TD-TC-020087.step1.purchase.json, TD-TC-020087.step2.timeout-reversal.json<br>TC-020115 → TD-TC-020115.step1.purchase.json, TD-TC-020115.step2.timeout-reversal.json<br>TC-020143 → TD-TC-020143.step1.purchase.json, TD-TC-020143.step2.timeout-reversal.json<br>TC-020171 → TD-TC-020171.step1.purchase.json, TD-TC-020171.step2.timeout-reversal.json<br>TC-020199 → TD-TC-020199.step1.purchase.json, TD-TC-020199.step2.timeout-reversal.json<br>TC-020279 → TD-TC-020279.json

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`C-07`

</td>
<td align="left" valign="top">

**The 'different terminal' is an environment value, not a test-data defect.**<br><br>The second terminal of a different-terminal test is generated; the recorded BA/dev decision classes it as an environment value assigned by BUYPASS. Where Segment 100 is deliberately omitted there is no terminal at all.<br><br>**Conclusion:** A second terminal assigned and set up by BUYPASS for execution<br><br>
**Recorded reviews:** `1ff5a5f4`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<Accel_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 7](<Accel_PINless_Defect_Demo_Sheet.md#d7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019988** (BR20_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-019988.step1.purchase.json`, `TD-TC-019988.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 -> TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1 JX41894821001)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened TD-TC-019988.step1.purchase.json, TD-TC-019988.step2.timeout-reversal.json and their sidecars. The different-terminal step deliberately uses a second generated Terminal Identifier (JX41894821002); the recorded BA/dev decision for C-07 classes this generated terminal as an environment value that BUYPASS assigns at execution, not a test-data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** A second terminal assigned and set up by BUYPASS for execution

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r24"></a>24

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-020071 → TD-TC-020071.json (REJECTED `72109fc6`)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`C-02`

</td>
<td align="left" valign="top">

**The 'not supported' premise of the negative test is grounded for this card family.**<br><br>The validator checks the premise against the credit card list of Section 10.1.2; the card family's own list of supported transactions does not include the transaction under test.<br><br>**Conclusion:** Keep the negative test: Mail/Phone Reversal is not a supported PINless POS Debit card transaction<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.104** (printed 10-27) [AI review]: "The following point-of-sale transactions are supported for PINless POS Debit card processing:" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=104>)<br><br>
**Recorded reviews:** `72109fc6`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<Accel_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 4](<Accel_PINless_Defect_Demo_Sheet.md#d4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020071** (BR20_TS3_TC30)<br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Accel PINless POS Debit card (transaction not supported) → declined<br>**File:** `TD-TC-020071.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Test objective (negative premise)`<br><br>**Step 2: What the test data sends / setup.** `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Accel PINless POS Debit card (transaction not supported` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened TD-TC-020071.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of Accel PINless: the PINless POS Debit card list of supported transactions does not include Mail/Phone Reversal, so the negative premise is grounded.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** Keep the negative test: Mail/Phone Reversal is not a supported PINless POS Debit card transaction

</td>
</tr>
</tbody>
</table>
