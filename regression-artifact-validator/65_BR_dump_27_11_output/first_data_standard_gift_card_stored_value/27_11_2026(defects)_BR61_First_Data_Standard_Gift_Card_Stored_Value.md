# Run Set 27-11-2026: Defect Sheet (BR61 First Data Standard Gift Card Stored Value, ATL105 2026-4)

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

[`65_BR_dump_27_11\.tmp_first_data_standard_gift_card_stored_value\test_cases\test_cases.jsonl`](<../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl>) (542 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

[`65_BR_dump_27_11\.tmp_first_data_standard_gift_card_stored_value\test_data`](<../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data>) (905 files)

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

`atl105-full-generated-e3f92035b0` (business requirement **BR61**, Stored value card family; generator run `20261127T140204857886Z`, state `CANDIDATE`, dimension mapping `candidate`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

[First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md>) (technical sheet) · [First_Data_Standard_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md>) (easy-read sheet)

</td>
</tr>
<tr>
<td align="left" valign="top">

Validation

</td>
<td align="left" valign="top">

`atl105_kb.py validate-run`, run key `.tmp_first_data_standard_gift_card_stored_value:main:20261130-165657-ffad41`: FAIL 541 · REVIEW 1; AI review: 35 recorded results (NEEDS_SME 14 · CONFIRMED 8 · REJECTED 7 · COMPLIANT 5 · NEW_DEFECT 1); `finalize` citation problems: 0

</td>
</tr>
</tbody>
</table>

**How to read the example test data:** a test-data file is the request message sent to BUYPASS. It is built from **segments** (numbered blocks such as **Segment 100** Standard Message, **Segment 111** Variable Information and **Segment 130** EMV chip data). **Segment 111** holds small **tables**. Each table has a **Table ID** (`VariableInformationIndicator`), a **Length** (`VariableInformationLength`) and the **Data** (`VariableInformation`). The test data of this BR uses **Segment 100** Standard Message, **Segment 105** Totals, **Segment 111** Variable Information, **Segment 130** EMV Request. The **Prompt Code** is the transaction type (Appendix G) plus the card type (Appendix E-2b); a **Totals Request** is **Segment 105** with one bucket per **Card Label**.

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

**Test data defects**: the message itself breaks the spec (confirmed by the AI review, or reported by the validator and still to be confirmed)

</td>
<td align="left" valign="top">

Generator team fixes the test data

</td>
</tr>
<tr>
<td align="left" valign="top">

7-8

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

9-11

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

12-24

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

25-30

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

**Coverage of the main report:** every section of [First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md>) and every card of [First_Data_Standard_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md>) has a row here.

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

§ Purpose and scope: readiness of the 542 TCs (542 `pending_sme`)

</td>
<td align="left" valign="top">

24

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

23

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 1: Follow-on steps send the keyed card's expiry as MMYY instead of YYMM (`D-16`; 59 TCs)

</td>
<td align="left" valign="top">

1

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 2: Other negative tests that break a second rule besides the one under test (`D-09`; 125 TCs)

</td>
<td align="left" valign="top">

3, 6, 26-27

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 3: Totals Request does not match the transactions of the flow (`D-01`; 32 TCs)

</td>
<td align="left" valign="top">

2

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 4: Negative tests whose premise is not in ATL105 - the expected decline is not justified (`C-02`; 1 TCs)

</td>
<td align="left" valign="top">

30

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 5: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready (`I-01`; 539 TCs)

</td>
<td align="left" valign="top">

20

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 6: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) (`D-11`; 416 TCs)

</td>
<td align="left" valign="top">

26-28

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 7: Positive boundary test: the value is not at the documented limit or is not a valid value (`D-15`; 1 TCs)

</td>
<td align="left" valign="top">

4

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 8: 'Different terminal' negative tests use a terminal BUYPASS does not know (`C-07`; 35 TCs)

</td>
<td align="left" valign="top">

29

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 9: EMV chip data is generated, not captured from a card or simulator (`I-04`; 143 TCs)

</td>
<td align="left" valign="top">

21

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 10: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (`I-12`; 540 TCs)

</td>
<td align="left" valign="top">

23

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 11: Expiry format for stored credentials (entry mode 10) not stated (`S-01`; 58 TCs)

</td>
<td align="left" valign="top">

15

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 12: Expected Response Code not stated for a step, or several codes accepted (`C-04`; 209 TCs)

</td>
<td align="left" valign="top">

12

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 13: Totals Request device versions are generated placeholders (`I-05`; 86 TCs)

</td>
<td align="left" valign="top">

22

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 14: Other points to confirm (`S-05`; 22 TCs)

</td>
<td align="left" valign="top">

17

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 15: Totals: Authorization Only (AO) bucket after the flow (`S-02`; 8 TCs)

</td>
<td align="left" valign="top">

16

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 16: Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts (`S-06`; 8 TCs)

</td>
<td align="left" valign="top">

18

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 17: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (`Q-03`; 37 TCs)

</td>
<td align="left" valign="top">

7-8

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Not defects (shown so they are not raised again)

</td>
<td align="left" valign="top">

No defect row: 1 × Information, 3 × Intended violation of a negative test (correct) in the sheet's examples; validator groups `INFO` 236 TC findings, `N-01` 98 TC findings, `V-01` 27 TC findings (N-01 = intended violation of a negative test, INFO = information, V-01 = rule not applicable)

</td>
</tr>
<tr>
<td align="left" valign="top">

§ AI review (Copilot): 35 recorded results

</td>
<td align="left" valign="top">

NEEDS_SME 14 (rows 12-19); CONFIRMED 8 (rows 1-4, 23); REJECTED 7 (rows 26-30); COMPLIANT 5 (no defect; listed in the technical sheet); NEW_DEFECT 1 (rows 5)

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 1: Follow-on steps send the keyed card's expiry as MMYY instead of YYMM (`D-16`)

</td>
<td align="left" valign="top">

1

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 2: Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test) (`D-09`)

</td>
<td align="left" valign="top">

3

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 3: Totals Request does not match the transactions of the flow (`D-01`)

</td>
<td align="left" valign="top">

2

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 4: Positive boundary test: the value is not at the documented limit or is not a valid value (`D-15`)

</td>
<td align="left" valign="top">

4

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 5: CardLabel - new defect found by the AI review (`NEW`)

</td>
<td align="left" valign="top">

5

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 6: Prompt Code is not valid (Other negative tests that break a second rule besides the one under test) (`D-09`)

</td>
<td align="left" valign="top">

26

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 7: The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test) (`D-09`)

</td>
<td align="left" valign="top">

27

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 8: The card data is empty (Card Discretionary Block Data) (Other negative tests that break a second rule besides the one under test) (`D-09`)

</td>
<td align="left" valign="top">

6

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 9: Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

26

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 10: The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

27

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 11: Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

28

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 12: Expected Response Code not stated for a step, or several codes accepted (`C-04`)

</td>
<td align="left" valign="top">

12

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 13: The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context) (`Q-03`)

</td>
<td align="left" valign="top">

7

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 14: The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context) (`Q-04`)

</td>
<td align="left" valign="top">

8

</td>
</tr>
<tr>
<td align="left" valign="top">

Generator coverage report (`test_cases\coverage_report.json`)

</td>
<td align="left" valign="top">

9-11

</td>
</tr>
<tr>
<td align="left" valign="top">

Scenario mapping and SME questions (`requirements_scenarios\`)

</td>
<td align="left" valign="top">

24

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

**59 TCs**<br>TC-036710 to TC-036713 (4 TCs)<br>TC-036715 to TC-036722 (8 TCs)<br>TC-036726 to TC-036729 (4 TCs)<br>TC-036731 to TC-036738 (8 TCs)<br>TC-036742 to TC-036745 (4 TCs)<br>TC-036747 to TC-036754 (8 TCs)<br>TC-036934, TC-036935, TC-036940, TC-036942, TC-036943, TC-036946<br>TC-036947, TC-036967, TC-036968, TC-036973, TC-036975, TC-036976<br>TC-036979, TC-036980, TC-037000, TC-037001, TC-037005, TC-037007<br>TC-037008, TC-037011, TC-037012, TC-037230, TC-037232<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(A follow-on step repeats the keyed expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**A follow-on step repeats the keyed expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-036710.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0632' (June 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3206'; the file repeats '0632', which read as YYMM is month '32' - not a valid month.<br><br>**Why (AI review):** Opened TD-TC-036710.step1.purchase.json and TD-TC-036710.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0632) and repeats 0632, which read in the storage format YYMM is month 32 - not a valid month. The stored value card track support requirements give follow-on card data as Track 2 with the expiry in YYMM; the sidecar itself asks for the expiry as YYMM, and a declared stand-in must still be format-valid.<br><br>**Review:** ❌ confirmed by the AI review on TC-036710 (results `dff9617f`, `3045a36d`, medium confidence); the other 58 listed TCs carry the same validator finding and were not reviewed one by one.<br><br>**Fix:** 3206 (expiry as YYMM in the follow-on)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)<br>
**ATL105 2026-3, PDF p.129** [AI review]: "followed by the 4-digit expiration date (Storage format:  YYMM)" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=129)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=59)<br><br>
**Detailed report:** [easy-read card 1](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p1>) · [technical sheet, Defect 1](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#d1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036710** (BR61_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-036710.step1.purchase.json`, `TD-TC-036710.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-036710.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5560962461667307`**<br>• **Card Discretionary Block Data** = **`0632`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-036710.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5560962461667307`**<br>• **Card Discretionary Block Data** = **`0632`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`KAQ5J3`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-036710.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0632' (June 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3206'; the file repeats '0632', which read as YYMM is month '32' - not a valid month. ❌<br>• **Actual** = `0632` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `3206` - the expiry as YYMM (the original's MMYY `0632` with month and year swapped), as every follow-on transaction sends it.<br><br>**Check by hand:** step 2, [TD-TC-036710.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step2.reversal.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r2"></a>2

</td>
<td align="left" valign="top">

**32 TCs**<br>TC-036655, TC-036656, TC-036672, TC-036673, TC-036690, TC-036691<br>TC-036706, TC-036707, TC-036722, TC-036723, TC-036738, TC-036739<br>TC-036754, TC-036755, TC-036770, TC-036771, TC-036801, TC-036802<br>TC-036841, TC-036842, TC-036877, TC-036878, TC-036915, TC-036916<br>TC-036948, TC-036949, TC-036981, TC-036982, TC-037013, TC-037014<br>TC-037047, TC-037048<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(The final totals do not add up the approved transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**The final totals do not add up the approved transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $15.00: count +1, amount +$15.00; step 2 reversal $15.00: count -1, amount -$15.00. The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000.<br><br>**Why (AI review):** Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 0 purchase 1500; step2 type 8 reversal 1500): the expected card bucket is bucket not sent, grand total 00000000, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation.<br><br>**Review:** ❌ confirmed by the AI review on TC-036655 (result `9a030191`, high confidence); the other 31 listed TCs carry the same validator finding and were not reviewed one by one.<br><br>**Fix:** bucket not sent, grand total 00000000 for this flow<br><br>**Specification check:**<br>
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
**Detailed report:** [easy-read card 3](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p3>) · [technical sheet, Defect 3](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#d3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036655** (BR61_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-036655.step1.purchase.json`, `TD-TC-036655.step2.reversal.json`, `TD-TC-036655.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-036655.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5563561456405371`**<br>• **Card Discretionary Block Data** = **`29102017064244108710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-036655.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5563561456405371`**<br>• **Card Discretionary Block Data** = **`2910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`DYQ28U`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-036655.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Card Label** = **`CC  `**<br>• **Card Type Total Count** = **`00001`** ❌<br>• **Card Type Total Amount** = **`00000000`**<br>• **Grand Total** = **`00000000`**<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $15.00: count +1, amount +$15.00; step 2 reversal $15.00: count -1, amount -$15.00. The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Leave out the CC bucket and send Grand Total 00000000<br><br>**Check by hand:** step 3, [TD-TC-036655.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step3.totals.json#L5) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r3"></a>3

</td>
<td align="left" valign="top">

**1 TC**<br>TC-037267 → TD-TC-037267.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(A negative test also leaves out Table 030, a second violation)<br>`D-09`

</td>
<td align="left" valign="top">

**A negative test also leaves out Table 030, a second violation.**<br><br>This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions.<br><br>**Why (AI review):** Opened TD-TC-037267.json and its sidecar. The step is a credential-on-file transaction (entry mode 10) and sends no Table 030; the negative objective ('Required field Terminal Identifier omitted') targets another rule, so the missing table is a second violation.<br><br>**Review:** ❌ confirmed by the AI review on TC-037267 (result `6bace5c9`, high confidence).<br><br>**Fix:** Table 030 (10 characters) for the certified terminal<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.561** (printed Appendix I-19), Appendix I. Variable Information Data Layouts - POS Condition Code (Table 030): "Required for all EMV transactions, all internet based transactions (Ex: Mobile Commerce, ecommerce and In App), and all Credential on File transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=561)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)<br>
**ATL105 2026-3, PDF p.561** (printed Appendix I-19): definition of Table 030 POS Condition Code (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=561)<br>
**VARINFO-RULE-044** (compendium p.258) [AI review]: "EMV, internet (mCommerce, eCommerce, In-App) or COF txn → Table 030 present, 10 chars" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=258)<br>
**VARINFO-RULE-044** (compendium p.258): "EMV, internet (mCommerce, eCommerce, In-App) or COF txn → Table 030 present, 10 chars pI-19" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=258)<br>
**Compendium p.232**: Table 030 POS Condition Code, the table in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=232)<br><br>
**Detailed report:** [easy-read card 2](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p2>) · [technical sheet, Defect 2](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#d2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037267** (BR61_TS61_TC1)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined"*<br>**Goal:** Required field Terminal Identifier omitted<br>**File:** `TD-TC-037267.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `055`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `Q` + `078`<br>• **Account Number** = **`5563071405622282`**<br>• **Card Discretionary Block Data** = **`0431`**<br>• **Terminal Identifier** = **empty**<br><br>**Step 3: Segment 111 (Variable Information), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ❌<br>• **Actual** = `tables sent: 005, 031` ❌<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-037267.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037267.json#L27) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r4"></a>4

</td>
<td align="left" valign="top">

**1 TC**<br>TC-037277 → TD-TC-037277.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(A maximum-length boundary test sends a value shorter than the maximum)<br>`D-15`

</td>
<td align="left" valign="top">

**A maximum-length boundary test sends a value shorter than the maximum.**<br><br>Note: test_data_meta/TD-TC-037277.meta.json declares AccountNumber as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). The test is meant to send Account Number at exactly 24 characters, but '5533529812438615' has 16, so the boundary is not tested.<br><br>**Why (AI review):** Opened TD-TC-037277.json and its sidecar. The positive boundary test claims the value is exactly at its documented maximum of 24, but the file sends 16 characters, so the boundary is not exercised; a declared stand-in must still meet the test's own format.<br><br>**Review:** ❌ confirmed by the AI review on TC-037277 (results `2264d054`, `e951c21c`, high confidence).<br><br>**Fix:** A valid value of exactly 24 characters<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357)<br>
**ATL105 2026-3, PDF p.356** (printed 13-23): definition of Element 2 Account Number (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=356)<br>
**Compendium p.56**: Element 2 Account Number, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=56)<br><br>
**Detailed report:** [easy-read card 4](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p4>) · [technical sheet, Defect 7](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#d7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037277** (BR61_TS2_TC1)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved"*<br>**Goal:** Account Number exactly at its documented maximum length (24 bytes) is accepted<br>**File:** `TD-TC-037277.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5533529812438615`** ❌<br>• **Card Discretionary Block Data** = **`27022014604606810410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-037277.meta.json declares AccountNumber as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). The test is meant to send Account Number at exactly 24 characters, but '5533529812438615' has 16, so the boundary is not tested. ❌<br>• **Actual** = `5533529812438615` ❌<br>• **Expected** = A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved.<br><br>**Check by hand:** step 1, [TD-TC-037277.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037277.json#L14) → Standard Message Data Segment (Segment 100) → `AccountNumber`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r5"></a>5

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-036655 → TD-TC-036655.step1.purchase.json, TD-TC-036655.step2.reversal.json, TD-TC-036655.step3.totals.json (NEW_DEFECT `02b0e9dd`)

</td>
<td align="left" valign="top">

**Test data defect found by the AI review**<br>(not a validator group)<br>`NEW`

</td>
<td align="left" valign="top">

**Totals put stored value and ECA/TeleCheck service transactions in the wrong category.**<br><br>The totals requests of the stored value networks use the CC (MasterCard / Visa) category for stored value purchases and reversals, and the ECA/TeleCheck service network uses CK; Section 9.2 lists SV2 and ECA. The validator checks only the arithmetic of the bucket, not its label.<br><br>**Fix:** 'SV2 ' for the First Data Standard Gift Card Stored Value transactions of this flow<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.69** (printed 9-7) [AI review]: "SV2 Stored value card (POS/CAT)—Purchase/Capture; Merchandise Return" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=69>)<br><br>
**Recorded reviews:** `02b0e9dd`; **NEW_DEFECT** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [easy-read card 5](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036655** (BR61_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-036655.step1.purchase.json`, `TD-TC-036655.step2.reversal.json`, `TD-TC-036655.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-036655.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5563561456405371`**<br>• **Card Discretionary Block Data** = **`29102017064244108710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-036655.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5563561456405371`**<br>• **Card Discretionary Block Data** = **`2910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`DYQ28U`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-036655.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Card Label** = **`CC  `** ❌<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`**<br>• **Grand Total** = **`00000000`**<br><br>**What is wrong.** Opened TD-TC-036655.step1.purchase.json, TD-TC-036655.step2.reversal.json, TD-TC-036655.step3.totals.json. The financial steps are First Data Standard Gift Card Stored Value transactions (Prompt Code card type 078), but the totals request (line 20) puts them in the 'CC' category; Section 9.2 lists the 'SV2' category for them. The validator checks the arithmetic of the bucket only, not its label. ❌<br>• **Actual** = `'CC  '` ❌<br>• **Expected** = 'SV2 ' for the First Data Standard Gift Card Stored Value transactions of this flow<br><br>**Corrected version.** 'SV2 ' for the First Data Standard Gift Card Stored Value transactions of this flow

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r6"></a>6

</td>
<td align="left" valign="top">

**1 TC**<br>TC-037276 → TD-TC-037276.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(A negative test also sends empty card data)<br>`D-09`

</td>
<td align="left" valign="top">

**A negative test also sends empty card data.**<br><br>**What the checker reports:** This balance inquiry must carry the data read from the card (entry mode 07 = contactless chip read), but Card Discretionary Block Data is empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here.<br><br>**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "If the Account Number is obtained from a Track 2 card reader, instead of being manually keyed, the Account Number and Card Discretionary Block Data should consist of all data read from the card between, but not including, the Start Sentinel and End Sentinel." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=59)<br><br>
**Detailed report:** [easy-read card 8](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p8>) · [technical sheet, Defect 2](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#d2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037276** (BR61_TS26_TC1)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined"*<br>**Goal:** Account Number one byte over its documented maximum length (24)<br>**File:** `TD-TC-037276.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `073`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `E` + `078`<br>• **Account Number** = **`AAAAAAAAAAAAAAAAAAAAAAAAA`**<br>• **Card Discretionary Block Data** = **empty** ⚠️<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What the checker reports.** This balance inquiry must carry the data read from the card (entry mode 07 = contactless chip read), but Card Discretionary Block Data is empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Check by hand:** step 1, [TD-TC-037276.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037276.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r7"></a>7

</td>
<td align="left" valign="top">

**36 TCs**<br>TC-036774, TC-036780, TC-036781, TC-036789, TC-036813, TC-036819<br>TC-036820, TC-036828, TC-036852, TC-036859, TC-036867, TC-036890<br>TC-036897, TC-036905, TC-036923, TC-036930, TC-036938, TC-036956<br>TC-036963, TC-036971, TC-036989, TC-036996, TC-037004, TC-037022<br>TC-037029, TC-037037<br>TC-037265 to TC-037270 (6 TCs)<br>TC-037272, TC-037273, TC-037276, TC-037277<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 quote cited in the test case is not word for word on its page)<br>`Q-03`

</td>
<td align="left" valign="top">

**The ATL105 quote cited in the test case is not word for word on its page.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [easy-read card 13](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p13>) · [technical sheet, Defect 17](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#d17>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036774** (BR61_TS9_TC3)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Authorization Only sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-036774.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `3` + `078`<br>• **Account Number** = **`5532734164195331`**<br>• **Card Discretionary Block Data** = **`30032012385379966010`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What the checker reports.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 125](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L125)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r8"></a>8

</td>
<td align="left" valign="top">

**1 TC**<br>TC-037275 → TD-TC-037275.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 rule exists, but the cited page does not state it)<br>`Q-04`

</td>
<td align="left" valign="top">

**The ATL105 rule exists, but the cited page does not state it.**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.77 (printed 9-13) does not say so.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203)<br><br>
**Detailed report:** [easy-read card 14](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p14>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037275** (BR61_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-037275.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5560834906321180`**<br>• **Card Discretionary Block Data** = **`32022019673772505310`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**What the checker reports.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 540](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L540)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r9"></a>9

</td>
<td align="left" valign="top">

**No TC exists** for these codes<br>Source: `.tmp_first_data_standard_gift_card_stored_value\test_cases\coverage_report.json` →<br>• `dimension_codes.transaction_type.missing` = `4`, `5`<br>• `dimension_codes.card_type.missing` = `079`<br>• `dimension_codes.entry_mode.missing` = `80`, `86`, `95`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(spec values never tested)

</td>
<td align="left" valign="top">

**Transaction types `4`, `5` and card type `079` and POS entry modes `80`, `86`, `95` are expected but never used by a positive test case.**<br><br>The generator's own coverage report lists, per dimension, the codes it **expects** for this BR and the codes that appear **in a positive** test:<br>• **Transaction types** (Appendix G, compendium p.276): expects 11, positive tests use 9; missing: **`4`** = *Customer-activated Purchase/Capture Customer-activated purchase completion*; **`5`** = *Customer-activated Authorization Only Customer-activated authorization only (no draft capture)*<br>• **Card types** (Appendix E-2b, compendium p.275): expects 2, positive tests use 1; missing: **`079`** = *Stored value Stored value*<br>• **POS entry modes** (Appendix J, compendium p.280): expects 12, positive tests use 9; missing: **`80`** = *Chip card capable – unaltered track data read (contact EMV fallback to swiped)*; **`86`** = *Dual interface contactless chip to contact chip*; **`95`** = *ICC read – CVV data unreliable*<br><br>**Effect:** if the host mishandles these values, no positive test of this BR would catch it.<br><br>**Fix:** add at least one happy-path TC per missing code, or record an SME decision that the code is out of scope for this BR.

</td>
<td align="left" valign="top">

**Reference test case:** **TC-036642** (BR61_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Why this one:** it is the BR's first happy path; a test for a missing code would be this message with only that code changed.<br>**File:** `TD-TC-036642.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5560854884524332`**<br>• **Card Discretionary Block Data** = **`29102012335189719410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is missing.** no positive TC uses transaction types `4`, `5` (coverage report `in_a_positive` = `0`, `3`, `7`, `E`, `K`, `L`, `M`, `N`, `Q`); no positive TC uses card types `079` (coverage report `in_a_positive` = `078`); no positive TC uses POS entry modes `80`, `86`, `95` (coverage report `in_a_positive` = `01`, `02`, `05`, `07`, `10`, `79`, `82`, `90`, `91`) ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r10"></a>10

</td>
<td align="left" valign="top">

**159 scenarios with no test cases** (no TD files exist)<br>• 53 × `@SUPERMARKET-ATTENDED`<br>• 53 × `@MAIL_ORDER-ATTENDED`<br>• 53 × `@UTILITIES-ATTENDED`<br>Source: `.tmp_first_data_standard_gift_card_stored_value\test_cases\coverage_report.json` → `scenarios.without_test_cases`; `skips_by_reason`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(scenarios deferred / skipped)

</td>
<td align="left" valign="top">

**159 of the 263 planned scenarios (60%) produced no test cases.**<br><br>A **scenario** is a combination of card program, transaction, entry mode and merchant context. The generator planned **263** for this BR and built test cases for **104**.<br><br>**Why the others are missing:**<br>• **53 scenarios**: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **53 scenarios**: *"deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **53 scenarios**: *"deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br><br>**Effect:** whole merchant contexts are untested until the SME decides.<br><br>**Fix:** get the SME decision on the deferred contexts, then regenerate.

</td>
<td align="left" valign="top">

**Example scenario (no test data):** **`TS-ATL105-STORED_VALUE-FIRST_DATA_STANDARD_GIFT_CARD-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED`**<br><br>**Step 1: Is there a TC?** No. The coverage report lists it under `scenarios.without_test_cases`, so no `TD-TC-…json` file exists.<br><br>**Step 2: Why not?** The coverage report gives the reason: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*.<br><br>**Step 3: Action.** The SME decides on the context → the generator regenerates → TCs and TDs are created.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r11"></a>11

</td>
<td align="left" valign="top">

**All 542 TCs** (rules are only checked inside other tests)<br>Source: `.tmp_first_data_standard_gift_card_stored_value\test_cases\coverage_report.json` → `rules`:<br>• `linked_request_rules` = **452**<br>• `tested_by_own_test_case` = **0**<br>• `referenced_on_happy_paths` = **452**<br>• `response_check_rules` = **19**

</td>
<td align="left" valign="top">

**Coverage gap**<br>(no dedicated test per spec rule)

</td>
<td align="left" valign="top">

**None of the 452 request rules has its own dedicated test case.**<br><br>The generator linked **452** spec rules to the request messages of this BR. `referenced_on_happy_paths` = 452: they are checked as side conditions inside happy-path tests, and `tested_by_own_test_case` = **0**. This BR has 126 negative / boundary TCs (`negative_share` = 0.232).<br><br>**Effect:** a happy path proves that a correct message is accepted; it does not prove that a wrong one is rejected.<br><br>**Fix:** treat the rule coverage as indirect only, and add focused negative TCs for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry), each breaking **one** rule.

</td>
<td align="left" valign="top">

**Example test case:** **TC-036642** (BR61_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**File:** `TD-TC-036642.json`<br><br>**Step 1: What the TC carries.** **8 `rule_checks`**, for example:<br>• **`LEG-TXN-TYPE`**: Prompt Code positions 1-1 must be in `0` (*Appendix G Transaction Type of the leg (element 78 p.400-401)*); sent `0` ✅<br>• **`LEG-CARD-TYPE`**: Prompt Code positions 2-4 must be in `078` (*Appendix E card type (element 78 p.400-401)*); sent `078` ✅<br>• **`LEG-ENTRY-MODE`**: Table 005 positions 1-2 must be in `05` (*Appendix J PAN Entry Mode (Table 005 positions 1-2, p.638; follow-on 90 → 02)*); sent `05` ✅<br><br>**Step 2: What this proves.** Only that a **correct** value is accepted.<br><br>**Step 3: What is missing.** The coverage report counts `tested_by_own_test_case` = 0: no TC was built to break one of these rules on its own and expect the decline.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r12"></a>12

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-036655 → TD-TC-036655.step1.purchase.json, TD-TC-036655.step2.reversal.json, TD-TC-036655.step3.totals.json (NEEDS_SME `94494e6d`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (208):**<br>TC-036648 to TC-036650 (3 TCs)<br>TC-036652 to TC-036654 (3 TCs)<br>TC-036665 to TC-036667 (3 TCs)<br>TC-036669 to TC-036672 (4 TCs)<br>TC-036676<br>TC-036683 to TC-036685 (3 TCs)<br>TC-036687 to TC-036690 (4 TCs)<br>TC-036699 to TC-036701 (3 TCs)<br>TC-036703 to TC-036706 (4 TCs)<br>TC-036715 to TC-036717 (3 TCs)<br>TC-036719 to TC-036722 (4 TCs)<br>TC-036731 to TC-036733 (3 TCs)<br>TC-036735 to TC-036738 (4 TCs)<br>TC-036747 to TC-036749 (3 TCs)<br>TC-036751 to TC-036754 (4 TCs)<br>TC-036763 to TC-036765 (3 TCs)<br>TC-036767 to TC-036770 (4 TCs)<br>TC-036791, TC-036793, TC-036794, TC-036799, TC-036800, TC-036831<br>TC-036833, TC-036834, TC-036839, TC-036840, TC-036850, TC-036869<br>TC-036871, TC-036872, TC-036875, TC-036876, TC-036889, TC-036907<br>TC-036909, TC-036910, TC-036913, TC-036914, TC-036940, TC-036942<br>TC-036943, TC-036946, TC-036947, TC-036973, TC-036975, TC-036976<br>TC-036979, TC-036980, TC-037005, TC-037007, TC-037008, TC-037011<br>TC-037012, TC-037039, TC-037041, TC-037042, TC-037045, TC-037046<br>TC-037055 to TC-037057 (3 TCs)<br>TC-037059 to TC-037061 (3 TCs)<br>TC-037063, TC-037064, TC-037066, TC-037067, TC-037069, TC-037070<br>TC-037072, TC-037073, TC-037075, TC-037076, TC-037078, TC-037079<br>TC-037081 to TC-037083 (3 TCs)<br>TC-037085 to TC-037087 (3 TCs)<br>TC-037089, TC-037090, TC-037092, TC-037093, TC-037095, TC-037096<br>TC-037098, TC-037099, TC-037101, TC-037102, TC-037104, TC-037105<br>TC-037107, TC-037108, TC-037112, TC-037113, TC-037115, TC-037116<br>TC-037118, TC-037119, TC-037121, TC-037122, TC-037124, TC-037125<br>TC-037127, TC-037128, TC-037132, TC-037133, TC-037135, TC-037136<br>TC-037138, TC-037139, TC-037141, TC-037142, TC-037144, TC-037145<br>TC-037147, TC-037148, TC-037152, TC-037153, TC-037155, TC-037156<br>TC-037158, TC-037159, TC-037161, TC-037162, TC-037164, TC-037165<br>TC-037167, TC-037168, TC-037172, TC-037173, TC-037175, TC-037176<br>TC-037178, TC-037179, TC-037181, TC-037182, TC-037184, TC-037185<br>TC-037187, TC-037188, TC-037192, TC-037193, TC-037195, TC-037196<br>TC-037198, TC-037199, TC-037201, TC-037202, TC-037204, TC-037205<br>TC-037222, TC-037224, TC-037226, TC-037228, TC-037230, TC-037232<br>TC-037234<br>TC-037251 to TC-037257 (7 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`C-04`

</td>
<td align="left" valign="top">

**The test case accepts several response codes or leaves the expected code open.**<br><br>The definition accepts more than one Response Code (or none) for a step. Without a verified single code the test cannot fail for the right reason; the code must come from BUYPASS or a reference run.<br><br>**Action:** An operation-specific Response Code oracle<br><br>
**Recorded reviews:** `94494e6d`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 12](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#d12>) · [easy-read card 12](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036655** (BR61_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-036655.step1.purchase.json`, `TD-TC-036655.step2.reversal.json`, `TD-TC-036655.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Expected Response Code`<br><br>**Step 2: What the test data sends / setup.** `? (FLAG)` ⚠️<br><br>**Step 3: Conclusion.** Opened the test case definition, its request(s) and sidecar(s); the definition leaves the expected Response Code open (? (FLAG)). Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-036655.step1.purchase.json, TD-TC-036655.step2.reversal.json, TD-TC-036655.step3.totals.json. ⚠️<br><br>**Step 4: Action.** An operation-specific Response Code oracle

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r13"></a>13

</td>
<td align="left" valign="top">

**1 reviewed TC** (7 results)<br>TC-036741 → TD-TC-036741.json (NEEDS_SME `bfe041e9`, NEEDS_SME `b4553f5c`, NEEDS_SME `8dbe0a42`, NEEDS_SME `34a3db33`, NEEDS_SME `52c7e48c`, NEEDS_SME `c9f9853d`, NEEDS_SME `a4a40ae8`)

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
**Recorded reviews:** `bfe041e9` · `b4553f5c` · `8dbe0a42` · `34a3db33` · `52c7e48c` · `c9f9853d` · `a4a40ae8`; **NEEDS_SME** 7; confidence `medium` 7<br>**Detailed report:** [technical sheet, AI review](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036741** (BR61_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-036741.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/18; response K-034`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; gating sub-table 18 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-036741.json and its sidecar. The request lacks Table 049 sub-table 18, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Check a returned Table 034 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r14"></a>14

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-036647 → TD-TC-036647.json (NEEDS_SME `3aeedaea`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The Incremental Authorization transaction number is still a client / simulator value.**<br><br>Table 082 carries an awaited client value. A single original request with a provisional value cannot show that the number is unique per terminal or that it is repeated on every follow-on of the series.<br><br>**Action:** Unique TTN per open original IA; retained across its series<br><br>**Specification check:**<br>
**VARINFO-RULE-196** (compendium p.263) [AI review]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=263>)<br><br>
**Recorded reviews:** `3aeedaea`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036647** (BR61_TS1_TC7)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-036647.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 -> Table 082`<br><br>**Step 2: What the test data sends / setup.** `6813; awaiting_client_value` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-036647.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. ⚠️<br><br>**Step 4: Action.** Unique TTN per open original IA; retained across its series

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r15"></a>15

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-036741 → TD-TC-036741.json (NEEDS_SME `aaf89d6e`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (57):**<br>TC-036742 to TC-036755 (14 TCs)<br>TC-036989<br>TC-036991 to TC-036994 (4 TCs)<br>TC-036996 to TC-037017 (22 TCs)<br>TC-037021, TC-037075, TC-037076, TC-037101, TC-037102, TC-037121<br>TC-037122, TC-037141, TC-037142, TC-037161, TC-037162, TC-037181<br>TC-037182, TC-037201, TC-037202, TC-037267<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-01`

</td>
<td align="left" valign="top">

**The expiry format for stored credentials (entry mode 10) is not stated in ATL105.**<br><br>The requests use stored-credential entry mode 10. The only expiry-format rule read (MMYY) is for manually keyed cards and cannot decide the stored-credential layout.<br><br>**Action:** Clarify the expiry format for stored credentials<br><br>**Specification check:**<br>
**ELEM-A-RULE-036** (compendium p.80) [AI review]: "Manually keyed card → expiration date MMYY in No. 12" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=80>)<br><br>
**Recorded reviews:** `aaf89d6e`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 11](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#d11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036741** (BR61_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-036741.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 -> CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0227` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-036741.json. The opened request uses stored-credential entry mode 10, not manual entry. The cited MMYY rule is conditional on manually keyed cards and cannot decide the stored-credential layout. ⚠️<br><br>**Step 4: Action.** Clarify the expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r16"></a>16

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-036801 → TD-TC-036801.step1.auth-only.json, TD-TC-036801.step2.completion.json, TD-TC-036801.step3.totals.json (NEEDS_SME `36a6d1e3`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (7):**<br>TC-036841 → TD-TC-036841.step1.auth-only.json, TD-TC-036841.step2.completion.json, TD-TC-036841.step3.totals.json<br>TC-036877 → TD-TC-036877.step1.auth-only.json, TD-TC-036877.step2.completion.json, TD-TC-036877.step3.totals.json<br>TC-036915 → TD-TC-036915.step1.auth-only.json, TD-TC-036915.step2.completion.json, TD-TC-036915.step3.totals.json<br>TC-036948 → TD-TC-036948.step1.auth-only.json, TD-TC-036948.step2.completion.json, TD-TC-036948.step3.totals.json<br>TC-036981 → TD-TC-036981.step1.auth-only.json, TD-TC-036981.step2.completion.json, TD-TC-036981.step3.totals.json<br>TC-037013 → TD-TC-037013.step1.auth-only.json, TD-TC-037013.step2.completion.json, TD-TC-037013.step3.totals.json<br>TC-037047 → TD-TC-037047.step1.auth-only.json, TD-TC-037047.step2.completion.json, TD-TC-037047.step3.totals.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-02`

</td>
<td align="left" valign="top">

**The AO bucket after an Authorization Only flow is not settled.**<br><br>The grand total excludes the AO category, but the rules read do not settle a separate AO bucket after the flow; the arithmetic finding of the same flow is reviewed separately.<br><br>**Action:** Clarify the AO bucket treatment after the flow<br><br>**Specification check:**<br>
**CODE-RULE-053** (compendium p.292) [AI review]: "Grand total excludes AO, SV1, SV3, SV4, HD" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=292>)<br><br>
**Recorded reviews:** `36a6d1e3`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 15](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#d15>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036801** (BR61_TS9_TC30)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-036801.step1.auth-only.json`, `TD-TC-036801.step2.completion.json`, `TD-TC-036801.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 -> AO bucket`<br><br>**Step 2: What the test data sends / setup.** `CC  ` ⚠️<br><br>**Step 3: Conclusion.** Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-036801.step1.auth-only.json, TD-TC-036801.step2.completion.json, TD-TC-036801.step3.totals.json. ⚠️<br><br>**Step 4: Action.** Clarify the AO bucket treatment after the flow

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r17"></a>17

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-036787 → TD-TC-036787.step1.auth-only.json, TD-TC-036787.step2.completion.json (NEEDS_SME `3579d97d`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (21):**<br>TC-036788 → TD-TC-036788.step1.auth-only.json, TD-TC-036788.step2.completion.json<br>TC-036792 → TD-TC-036792.step1.auth-only.json, TD-TC-036792.step2.completion.json<br>TC-036793 → TD-TC-036793.step1.auth-only.json, TD-TC-036793.step2.completion.json, TD-TC-036793.step3.reversal.json<br>TC-036794 → TD-TC-036794.step1.auth-only.json, TD-TC-036794.step2.completion.json, TD-TC-036794.step3.timeout-reversal.json<br>TC-036795 → TD-TC-036795.step1.auth-only.json, TD-TC-036795.step2.completion.json<br>TC-036796 → TD-TC-036796.step1.auth-only.json, TD-TC-036796.step2.completion.json<br>TC-036797 → TD-TC-036797.step1.auth-only.json, TD-TC-036797.step2.completion.json<br>TC-036798 → TD-TC-036798.step1.auth-only.json, TD-TC-036798.step2.completion.json<br>TC-036801 → TD-TC-036801.step1.auth-only.json, TD-TC-036801.step2.completion.json, TD-TC-036801.step3.totals.json<br>TC-036807 → TD-TC-036807.step1.auth-only.json, TD-TC-036807.step2.completion.json<br>TC-036826 → TD-TC-036826.step1.auth-only.json, TD-TC-036826.step2.completion.json<br>TC-036827 → TD-TC-036827.step1.auth-only.json, TD-TC-036827.step2.completion.json<br>TC-036832 → TD-TC-036832.step1.auth-only.json, TD-TC-036832.step2.completion.json<br>TC-036833 → TD-TC-036833.step1.auth-only.json, TD-TC-036833.step2.completion.json, TD-TC-036833.step3.reversal.json<br>TC-036834 → TD-TC-036834.step1.auth-only.json, TD-TC-036834.step2.completion.json, TD-TC-036834.step3.timeout-reversal.json<br>TC-036835 → TD-TC-036835.step1.auth-only.json, TD-TC-036835.step2.completion.json<br>TC-036836 → TD-TC-036836.step1.auth-only.json, TD-TC-036836.step2.completion.json<br>TC-036837 → TD-TC-036837.step1.auth-only.json, TD-TC-036837.step2.completion.json<br>TC-036838 → TD-TC-036838.step1.auth-only.json, TD-TC-036838.step2.completion.json<br>TC-036841 → TD-TC-036841.step1.auth-only.json, TD-TC-036841.step2.completion.json, TD-TC-036841.step3.totals.json<br>TC-036845 → TD-TC-036845.step1.auth-only.json, TD-TC-036845.step2.completion.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-05`

</td>
<td align="left" valign="top">

**Chip data on an EMV completion: the requirement is to be confirmed.**<br><br>The completion of an EMV authorization carries no chip-data segment; no compendium rule read decides this completion-specific requirement.<br><br>**Action:** BUYPASS-confirmed chip-data requirements for this EMV completion<br><br>
**Recorded reviews:** `3579d97d`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 14](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#d14>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036787** (BR61_TS9_TC16)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Authorization Only → Purchase/Capture with Sequence Number not matching the original → declined<br>**File:** `TD-TC-036787.step1.auth-only.json`, `TD-TC-036787.step2.completion.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 -> Segment 130`<br><br>**Step 2: What the test data sends / setup.** `(absent)` ⚠️<br><br>**Step 3: Conclusion.** Opened the original EMV request, the completion and their sidecars. The completion carries no chip-data segment; the worklist supplies no compendium basis that decides this completion-specific requirement. Files opened: TD-TC-036787.step1.auth-only.json, TD-TC-036787.step2.completion.json. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed chip-data requirements for this EMV completion

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r18"></a>18

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-037056 → TD-TC-037056.step1.return.json, TD-TC-037056.step2.totals.json (NEEDS_SME `00bdec2d`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (7):**<br>TC-037060 → TD-TC-037060.step1.return.json, TD-TC-037060.step2.totals.json<br>TC-037064 → TD-TC-037064.step1.return.json, TD-TC-037064.step2.totals.json<br>TC-037067 → TD-TC-037067.step1.return.json, TD-TC-037067.step2.totals.json<br>TC-037070 → TD-TC-037070.step1.return.json, TD-TC-037070.step2.totals.json<br>TC-037073 → TD-TC-037073.step1.return.json, TD-TC-037073.step2.totals.json<br>TC-037076 → TD-TC-037076.step1.return.json, TD-TC-037076.step2.totals.json<br>TC-037079 → TD-TC-037079.step1.return.json, TD-TC-037079.step2.totals.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-06`

</td>
<td align="left" valign="top">

**ATL105 does not define the sign of a negative totals amount after a return.**<br><br>A Merchandise Return reduces the dollar total; no signed representation of a negative amount is defined and the sidecars await the device totals.<br><br>**Action:** BUYPASS-confirmed encoding of a negative amount after the return<br><br>**Specification check:**<br>
**CODE-RULE-052** (compendium p.292) [AI review]: "Merchandise Return +count/−amount" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=292>)<br><br>
**Recorded reviews:** `00bdec2d`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 16](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#d16>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037056** (BR61_TS17_TC3)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-037056.step1.return.json`, `TD-TC-037056.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 -> totals`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-037056.step1.return.json, TD-TC-037056.step2.totals.json. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed encoding of a negative amount after the return

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r19"></a>19

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-036643 → TD-TC-036643.step1.purchase.json, TD-TC-036643.step2.reversal.json (NEEDS_SME `ed287569`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`C-05`

</td>
<td align="left" valign="top">

**The requests use another brand's card type.**<br><br>The network's requests use the Appendix E-2b card type of a different program (for example Valero 050 for every proprietary network, BUYPASS fleet 001 for most fleet networks, Certegy 041 for both check networks, Phone 078 for gift cards). ATL105 does not map authorizers to card types, so BUYPASS must confirm the card type of each network.<br><br>**Action:** The Appendix E-2b card type BUYPASS uses for First Data Standard Gift Card Stored Value<br><br>**Specification check:**<br>
**compendium p.275** [AI review]: "078 Phone Stored value" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=275>)<br><br>
**Recorded reviews:** `ed287569`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036643** (BR61_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-036643.step1.purchase.json`, `TD-TC-036643.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 -> PromptCode -> CardType`<br><br>**Step 2: What the test data sends / setup.** `0078 (078 Phone Stored value); card type 078 in 818 of 818 test data files with a financial Prompt Code` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-036643.step1.purchase.json and counted the card types of the network's test data. This is the First Data Standard Gift Card Stored Value business requirement (Appendix C authorizer 55 First Data™ Standard Gift Card Stored value/Gift), but its requests use the card type that Appendix E-2b assigns to '078 Phone Stored value'. ATL105 does not map authorizers to card types, so the card type to use must be confirmed by BUYPASS; the validator's 'not 020' expectation is not the answer (reviewed separately). ⚠️<br><br>**Step 4: Action.** The Appendix E-2b card type BUYPASS uses for First Data Standard Gift Card Stored Value

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r20"></a>20

</td>
<td align="left" valign="top">

**539 TCs** (validator rule `TERMINAL_PLACEHOLDER`)<br>TC-036642 to TC-036657 (16 TCs)<br>TC-036659 to TC-036674 (16 TCs)<br>TC-036676 to TC-036691 (16 TCs)<br>TC-036693 to TC-036707 (15 TCs)<br>TC-036709 to TC-036723 (15 TCs)<br>TC-036725 to TC-036739 (15 TCs)<br>TC-036741 to TC-036755 (15 TCs)<br>TC-036757 to TC-036771 (15 TCs)<br>TC-036773 to TC-036809 (37 TCs)<br>TC-036811 to TC-036847 (37 TCs)<br>TC-036849 to TC-036852 (4 TCs)<br>TC-036854 to TC-036857 (4 TCs)<br>TC-036859 to TC-036867 (9 TCs)<br>TC-036869 to TC-036882 (14 TCs)<br>TC-036885 to TC-036890 (6 TCs)<br>TC-036892 to TC-036895 (4 TCs)<br>TC-036897 to TC-036905 (9 TCs)<br>TC-036907 to TC-036920 (14 TCs)<br>TC-036923<br>TC-036925 to TC-036928 (4 TCs)<br>TC-036930 to TC-036938 (9 TCs)<br>TC-036940 to TC-036953 (14 TCs)<br>TC-036956<br>TC-036958 to TC-036961 (4 TCs)<br>TC-036963 to TC-036971 (9 TCs)<br>TC-036973 to TC-036986 (14 TCs)<br>TC-036989<br>TC-036991 to TC-036994 (4 TCs)<br>TC-036996 to TC-037017 (22 TCs)<br>TC-037021, TC-037022<br>TC-037024 to TC-037027 (4 TCs)<br>TC-037029 to TC-037037 (9 TCs)<br>TC-037039 to TC-037052 (14 TCs)<br>TC-037055 to TC-037057 (3 TCs)<br>TC-037059 to TC-037061 (3 TCs)<br>TC-037063, TC-037064, TC-037066, TC-037067, TC-037069, TC-037070<br>TC-037072, TC-037073, TC-037075, TC-037076, TC-037078, TC-037079<br>TC-037081 to TC-037083 (3 TCs)<br>TC-037085 to TC-037087 (3 TCs)<br>TC-037089, TC-037090, TC-037092, TC-037093, TC-037095, TC-037096<br>TC-037098, TC-037099, TC-037101, TC-037102, TC-037104, TC-037105<br>TC-037107, TC-037108<br>TC-037110 to TC-037113 (4 TCs)<br>TC-037115, TC-037116, TC-037118, TC-037119, TC-037121, TC-037122<br>TC-037124, TC-037125, TC-037127, TC-037128<br>TC-037130 to TC-037133 (4 TCs)<br>TC-037135, TC-037136, TC-037138, TC-037139, TC-037141, TC-037142<br>TC-037144, TC-037145, TC-037147, TC-037148<br>TC-037150 to TC-037153 (4 TCs)<br>TC-037155, TC-037156, TC-037158, TC-037159, TC-037161, TC-037162<br>TC-037164, TC-037165, TC-037167, TC-037168<br>TC-037170 to TC-037173 (4 TCs)<br>TC-037175, TC-037176, TC-037178, TC-037179, TC-037181, TC-037182<br>TC-037184, TC-037185, TC-037187, TC-037188<br>TC-037190 to TC-037193 (4 TCs)<br>TC-037195, TC-037196, TC-037198, TC-037199, TC-037201, TC-037202<br>TC-037204, TC-037205<br>TC-037207 to TC-037236 (30 TCs)<br>TC-037238, TC-037239, TC-037241, TC-037243, TC-037245, TC-037247<br>TC-037249<br>TC-037251 to TC-037266 (16 TCs)<br>TC-037269, TC-037270, TC-037272, TC-037273<br>TC-037275 to TC-037277 (3 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Terminal Identifier is a generated placeholder)<br>`I-01`

</td>
<td align="left" valign="top">

**The Terminal Identifier is a generated placeholder, yet the test cases are marked ready.**<br><br>**What the validator reports:**<br>• The Terminal Identifier is a placeholder: The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.<br><br>**BA explanation:** *"Every request uses a made-up terminal. BUYPASS only accepts terminals it has set up, so these tests cannot run until the real Terminal ID is supplied - and they should not be 'ready' until then."*<br><br>**Expected:** Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.<br><br>**How to check:** merchant_provenance = placeholder; flags MERCHANT_PLACEHOLDER.<br><br>**Action:**<br>• Client / BUYPASS supply the real Terminal Identifier of the merchant's terminal; every step uses it and the Segment 100 length is recalculated.<br>• A test case with a placeholder terminal has a status other than 'ready'.<br>• A regression check flags 'ready' test cases whose merchant is a placeholder.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "The Terminal Identifier must be assigned by and set up at BUYPASS." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code)." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br><br>
**Detailed report:** [technical sheet, Defect 5](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#d5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036642** (BR61_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-036642.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5560854884524332`**<br>• **Card Discretionary Block Data** = **`29102012335189719410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`** ⚠️<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is awaited.** The Terminal Identifier is a placeholder ⚠️<br>• **Where** = `Standard Message Data Segment -> TerminalIdentifier (every step)`<br>• **Actual** = `JX41894821001` ⚠️<br>• **Expected** = Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location.<br><br>**Why:** The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r21"></a>21

</td>
<td align="left" valign="top">

**143 TCs** (validator rules: `EMV_CA_CHECKSUM_SAMPLE` 143, `EMV_PLACEHOLDER_CRYPTO` 143, `EMV_CONTACTLESS_TEMPLATE` 73)<br>TC-036642 to TC-036657 (16 TCs)<br>TC-036659 to TC-036674 (16 TCs)<br>TC-036773 to TC-036809 (37 TCs)<br>TC-036811 to TC-036847 (37 TCs)<br>TC-036849<br>TC-037055 to TC-037057 (3 TCs)<br>TC-037059 to TC-037061 (3 TCs)<br>TC-037081 to TC-037083 (3 TCs)<br>TC-037085 to TC-037087 (3 TCs)<br>TC-037207, TC-037208, TC-037214, TC-037215<br>TC-037221 to TC-037224 (4 TCs)<br>TC-037235, TC-037236, TC-037238, TC-037239, TC-037251, TC-037252<br>TC-037258, TC-037259, TC-037266<br>TC-037268 to TC-037270 (3 TCs)<br>TC-037272, TC-037273, TC-037276, TC-037277<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(EMV chip data is generated, not from a card / simulator)<br>`I-04`

</td>
<td align="left" valign="top">

**EMV chip data is generated, not captured from a card or simulator.**<br><br>**What the validator reports:**<br>• The CA Public Key File Checksum is a sample value: The format is right (25 digits), but the value must be the checksum received in the device's last CA Public Key File Load; the test case marks it as a configured test-data value.<br>• Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders: ATL105 requires the exact values from the card-to-terminal interface; generated values cannot be authenticated by the issuer.<br>• Contactless chip data reuses the contact tag set: The contactless request carries the same tags as the contact requests and no contactless-specific tag (9F6E, 9F6D, 9F7C, 9F66). ATL105 Appendix R lists an example only, so this cannot be decided from the spec.<br><br>**BA explanation:** *"Cryptogram, counters and terminal results in the chip data are generated values. The issuer cannot validate them, so the test needs chip data from the client's test card or simulator."*<br><br>**Expected:** Confirm the checksum of the host's current CA Public Key file before execution. Produce the chip data with a card simulator / HSM before execution.<br><br>**How to check:** See the EMV finding text in the guide / sheet.<br><br>**Action:**<br>• Element 190 comes from the client's test card or simulator; the CA Public Key checksum comes from the current key load.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.470** (printed 13-137), Element 187 CA Public Key File Checksum (Chapter 13): "Once received, the checksum must be used for all subsequent EMV transaction requests from this device." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=470>)<br>
**ATL105 2026-3, PDF p.471** (printed 13-138), Element 190 EMV Chip Data (Chapter 13): "All data elements must contain the exact values that were present on the card to terminal interface." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=471>)<br>
**ATL105 2026-3, PDF p.690** (printed Appendix R-1), Appendix R. EMV Chip Data Example: "The below table does not contain complete list of tags." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=690>)<br><br>
**Detailed report:** [technical sheet, Defect 9](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#d9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036642** (BR61_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-036642.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5560854884524332`**<br>• **Card Discretionary Block Data** = **`29102012335189719410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.** ⚠️<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is awaited.** The CA Public Key File Checksum is a sample value ⚠️<br>• **Where** = `EMV Request Data Segment -> CAPublicKeyFileChecksum (every EMV request)`<br>• **Actual** = `2012091700000100000102171` ⚠️<br>• **Expected** = Confirm the checksum of the host's current CA Public Key file before execution.<br><br>**Why:** The format is right (25 digits), but the value must be the checksum received in the device's last CA Public Key File Load; the test case marks it as a configured test-data value.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r22"></a>22

</td>
<td align="left" valign="top">

**86 TCs** (validator rule `TOTALS_VERSION_PLACEHOLDER`)<br>TC-036655, TC-036656, TC-036672, TC-036673, TC-036690, TC-036691<br>TC-036706, TC-036707, TC-036722, TC-036723, TC-036738, TC-036739<br>TC-036754, TC-036755, TC-036770, TC-036771<br>TC-036800 to TC-036802 (3 TCs)<br>TC-036840 to TC-036842 (3 TCs)<br>TC-036876 to TC-036878 (3 TCs)<br>TC-036914 to TC-036916 (3 TCs)<br>TC-036947 to TC-036949 (3 TCs)<br>TC-036980 to TC-036982 (3 TCs)<br>TC-037012 to TC-037014 (3 TCs)<br>TC-037046 to TC-037048 (3 TCs)<br>TC-037056, TC-037060, TC-037064, TC-037067, TC-037070, TC-037073<br>TC-037076, TC-037079, TC-037082, TC-037086, TC-037090, TC-037093<br>TC-037096, TC-037099, TC-037102, TC-037105, TC-037108, TC-037113<br>TC-037116, TC-037119, TC-037122, TC-037125, TC-037128, TC-037133<br>TC-037136, TC-037139, TC-037142, TC-037145, TC-037148, TC-037153<br>TC-037156, TC-037159, TC-037162, TC-037165, TC-037168, TC-037173<br>TC-037176, TC-037179, TC-037182, TC-037185, TC-037188, TC-037193<br>TC-037196, TC-037199, TC-037202, TC-037205<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Totals Request device versions are generated placeholders)<br>`I-05`

</td>
<td align="left" valign="top">

**Totals Request device versions are generated placeholders.**<br><br>**What the validator reports:**<br>• The device version fields of the Totals Request are generated values: ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.<br><br>**Expected:** Use the versions of the certified device that runs the test.<br><br>**How to check:** Hardware/Software/Firmware Version hold random strings.<br><br>**Action:**<br>• Client to supply the versions of the certified device.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.379** (printed 13-46), Element 43 Hardware Version (Chapter 13): "Fixed length of four or eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=379>)<br>
**ATL105 2026-3, PDF p.407** (printed 13-74), Element 96 Software Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=407>)<br>
**ATL105 2026-3, PDF p.377** (printed 13-44), Element 39 Firmware Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=377>)<br><br>
**Detailed report:** [technical sheet, Defect 13](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#d13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036655** (BR61_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-036655.step1.purchase.json`, `TD-TC-036655.step2.reversal.json`, `TD-TC-036655.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-036655.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5563561456405371`**<br>• **Card Discretionary Block Data** = **`29102017064244108710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-036655.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5563561456405371`**<br>• **Card Discretionary Block Data** = **`2910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`DYQ28U`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-036655.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`** ⚠️<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Card Label** = **`CC  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`**<br>• **Grand Total** = **`00000000`**<br><br>**What is awaited.** The device version fields of the Totals Request are generated values ⚠️<br>• **Where** = `TD-TC-036655.step3.totals.json -> Totals Data Segment`<br>• **Actual** = `57IGUO8K, 2BKE2I93, L7Y1AMQS` ⚠️<br>• **Expected** = Use the versions of the certified device that runs the test.<br><br>**Why:** ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r23"></a>23

</td>
<td align="left" valign="top">

**540 TCs** (validator rule `KB_DECLARED_STAND_IN`)<br>Reviewed by the AI: TC-036642 (CONFIRMED `3acba6d1`), TC-036643 (CONFIRMED `cbc6b43b`)<br>TC-036642 to TC-036657 (16 TCs)<br>TC-036659 to TC-036674 (16 TCs)<br>TC-036676 to TC-036691 (16 TCs)<br>TC-036693 to TC-036707 (15 TCs)<br>TC-036709 to TC-036723 (15 TCs)<br>TC-036725 to TC-036739 (15 TCs)<br>TC-036741 to TC-036755 (15 TCs)<br>TC-036757 to TC-036771 (15 TCs)<br>TC-036773 to TC-036809 (37 TCs)<br>TC-036811 to TC-036847 (37 TCs)<br>TC-036849 to TC-036852 (4 TCs)<br>TC-036854 to TC-036857 (4 TCs)<br>TC-036859 to TC-036867 (9 TCs)<br>TC-036869 to TC-036882 (14 TCs)<br>TC-036885 to TC-036890 (6 TCs)<br>TC-036892 to TC-036895 (4 TCs)<br>TC-036897 to TC-036905 (9 TCs)<br>TC-036907 to TC-036920 (14 TCs)<br>TC-036923<br>TC-036925 to TC-036928 (4 TCs)<br>TC-036930 to TC-036938 (9 TCs)<br>TC-036940 to TC-036953 (14 TCs)<br>TC-036956<br>TC-036958 to TC-036961 (4 TCs)<br>TC-036963 to TC-036971 (9 TCs)<br>TC-036973 to TC-036986 (14 TCs)<br>TC-036989<br>TC-036991 to TC-036994 (4 TCs)<br>TC-036996 to TC-037017 (22 TCs)<br>TC-037021, TC-037022<br>TC-037024 to TC-037027 (4 TCs)<br>TC-037029 to TC-037037 (9 TCs)<br>TC-037039 to TC-037052 (14 TCs)<br>TC-037055 to TC-037057 (3 TCs)<br>TC-037059 to TC-037061 (3 TCs)<br>TC-037063, TC-037064, TC-037066, TC-037067, TC-037069, TC-037070<br>TC-037072, TC-037073, TC-037075, TC-037076, TC-037078, TC-037079<br>TC-037081 to TC-037083 (3 TCs)<br>TC-037085 to TC-037087 (3 TCs)<br>TC-037089, TC-037090, TC-037092, TC-037093, TC-037095, TC-037096<br>TC-037098, TC-037099, TC-037101, TC-037102, TC-037104, TC-037105<br>TC-037107, TC-037108<br>TC-037110 to TC-037113 (4 TCs)<br>TC-037115, TC-037116, TC-037118, TC-037119, TC-037121, TC-037122<br>TC-037124, TC-037125, TC-037127, TC-037128<br>TC-037130 to TC-037133 (4 TCs)<br>TC-037135, TC-037136, TC-037138, TC-037139, TC-037141, TC-037142<br>TC-037144, TC-037145, TC-037147, TC-037148<br>TC-037150 to TC-037153 (4 TCs)<br>TC-037155, TC-037156, TC-037158, TC-037159, TC-037161, TC-037162<br>TC-037164, TC-037165, TC-037167, TC-037168<br>TC-037170 to TC-037173 (4 TCs)<br>TC-037175, TC-037176, TC-037178, TC-037179, TC-037181, TC-037182<br>TC-037184, TC-037185, TC-037187, TC-037188<br>TC-037190 to TC-037193 (4 TCs)<br>TC-037195, TC-037196, TC-037198, TC-037199, TC-037201, TC-037202<br>TC-037204, TC-037205<br>TC-037207 to TC-037236 (30 TCs)<br>TC-037238, TC-037239, TC-037241, TC-037243, TC-037245, TC-037247<br>TC-037249<br>TC-037251 to TC-037270 (20 TCs)<br>TC-037272, TC-037273, TC-037275, TC-037277<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value))<br>`I-12`

</td>
<td align="left" valign="top">

**Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value).**<br><br>**What the validator reports:**<br>• Declared stand-in (awaiting_client_value): Account Number: Declared stand-in: test_data_meta/TD-TC-036642.meta.json lists AccountNumber = '5560854884524332' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560854884524332'.<br><br>**Why it matters:** Declared stand-in: test_data_meta/TD-TC-036710.step1.purchase.meta.json lists AccountNumber = '5560962461667307' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560962461667307'.<br><br>**Expected:** Client to supply the value; recalculate the segment length when it is filled in.<br><br>**How to check:** Open the step's test_data_meta/&lt;file&gt;.meta.json: valueSubstitutions lists the field with kind awaiting_client_value; the test case lists it in awaiting_inputs.<br><br>**Action:**<br>• Client to supply the value; recalculate the segment length when it is filled in.<br><br>**AI review:** **CONFIRMED** for TC-036642 (`3acba6d1`): Opened TD-TC-036642.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.; **CONFIRMED** for TC-036643 (`cbc6b43b`): Opened TD-TC-036643.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.<br><br>
**Detailed report:** [technical sheet, Defect 10](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#d10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036642** (BR61_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-036642.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5560854884524332`** ⚠️<br>• **Card Discretionary Block Data** = **`29102012335189719410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is awaited.** Declared stand-in (awaiting_client_value): Account Number ⚠️<br>• **Where** = `TD-TC-036642.json -> Standard Message Data Segment -> AccountNumber`<br>• **Actual** = `5560854884524332` ⚠️<br>• **Expected** = Client to supply the value; recalculate the segment length when it is filled in.<br><br>**Why:** Declared stand-in: test_data_meta/TD-TC-036642.meta.json lists AccountNumber = '5560854884524332' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560854884524332'.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r24"></a>24

</td>
<td align="left" valign="top">

**All 542 TCs** by status (`status` field in `test_cases.jsonl`):<br>• **`pending_sme`**: **542**<br><br>Scenario mapping (`requirements_scenarios\business_scenarios.json`): `unconfirmed` 263; open SME questions: 60<br><br>Validator result: FAIL 541 · REVIEW 1

</td>
<td align="left" valign="top">

**Execution readiness blocker**

</td>
<td align="left" valign="top">

**None of the 542 test cases is marked ready to run; every test case waits for an SME decision on the scenario mapping.**<br><br>The generator gives every TC a **status**:<br>• **`pending_sme`** (542): the TC's scenario is not confirmed (`scenario_status` = `unconfirmed` on 542 TCs, `requires_sme` = true on 542). The generator's mapping of this BR's dimension pairs waits for an SME answer: `open_pair_questions.json` lists **60** questions (`txn_category-entry_mode` 52, `program-entry_mode` 8).<br><br>**Client inputs named in the TCs** (`awaiting_inputs`, TCs that name them):<br>• Segment 100 Account Number - awaiting a client-supplied value: 540<br>• Segment 100 Card Discretionary Block Data - data read from the card (p.371) of the client's test card, together with its Account Number: 540<br>• Terminal Identifier registered with BUYPASS (the merchant is a placeholder): 486<br>• Segment 105 Card Type Total Amount - the device's totals after this flow (step 1 (PURCHASE) has no card type bucket): 70<br>• Segment 105 Card Type Total Count - the device's totals after this flow (step 1 (PURCHASE) has no card type bucket): 70<br>• Segment 105 Grand Total - the device's totals after this flow (step 1 (PURCHASE) has no card type bucket): 70<br><br>**SME notes in the TCs** (`conformance_notes`): *"EMV AID for FIRST_DATA_STANDARD_GIFT_CARD STORED_VALUE pending SME (SME-EMV-01)"* (144 TCs)<br><br>**Effect:** the run set is generated and validated, but almost none of it can be executed yet.<br><br>**Action:** the SME answers the open mapping questions (unblocks the `pending_sme` TCs), the client supplies the awaited values (rows 20-23), and the generator rechecks the blocked TCs.

</td>
<td align="left" valign="top">

**Test case:** **TC-036642** (BR61_TS1_TC2), the BR's first happy path<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-036642.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5560854884524332`**<br>• **Card Discretionary Block Data** = **`29102012335189719410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Why it cannot run yet.**<br>• `status` = `pending_sme`; `scenario_status` = `unconfirmed`; `requires_sme` = `true` ⚠️<br>• Open SME question for scenario `BR61_TS1`: `Q-program-entry_mode-STORED_VALUE-EMV_CONTACT` (pair `program-entry_mode`: *Stored Value* × *EMV Contact Chip*) ⚠️<br>• Awaiting: *"Terminal Identifier of merchant M01 registered with the host (merchants.json terminal_id); JX41894821001 is a same-layout generated value"* ⚠️<br>• Awaiting: *"step 1: 100 Account Number - awaiting a client-supplied value"* ⚠️<br>• Awaiting: *"step 1: 100 Card Discretionary Block Data - data read from the card (p.371) of the client's test card, together with its Account Number"* ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r25"></a>25

</td>
<td align="left" valign="top">

**541 TCs** affected; **917 findings** (no test-data change for the rejected examples)<br>Validator rule → findings / TCs:<br>• `FIELD_78` (D-09/D-11) → 818 / 541<br>• `FIELD_105_13` (D-11) → 8 / 8<br>• `COF_INDICATORS_MISSING` (D-09/D-11) → 90 / 58<br>• `X_NEG_PREMISE` (C-02) → 1 / 1

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(rules written for MasterCard Credit)

</td>
<td align="left" valign="top">

**The validator applies MasterCard Credit rules to this stored value BR, so these findings do not fit the card family under test.**<br><br>Validator result of this BR: FAIL 541 of 542 TCs (MasterCard Credit itself: FAIL 34 of 839). The rules concerned:<br>• **`FIELD_78`** expects Prompt Code card type 020 (Credit) on every request (row 26)<br>• **`FIELD_105_13`** expects the CC (MasterCard / Visa) bucket on every Totals Request (row 28)<br>• **`COF_INDICATORS_MISSING`** expects the MasterCard MIT/CIT table (Table 056 sub-table 09) on credential-on-file requests (row 27)<br>• **`X_NEG_PREMISE`** checks the 'not supported' premise of negative tests against the credit card list (row 30)<br><br>**Review:** the AI review rejected the reviewed example of each rule (rows named above). The other findings of the same rules were not reviewed one by one; they stay listed in the easy-read sheet. This is a validator limitation, not proof that every listed request is correct.<br><br>**Action (framework owners):** make these rules network-aware before the next run. **Don't raise them as test-data defects** without checking the card family's own rules.

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** network-specific validation<br><br>**Step 1: Which rules?** The 4 validator rules in column 2. ⚠️<br><br>**Step 2: What was checked.** One reviewed example per rule, rejected with the evidence in its own row.<br><br>**Step 3: What is missing.** The other findings of those rules were not reviewed one by one.<br><br>**Step 4: Action.** Read the rows named in the description, then check the remaining TCs of a rule only if the rule is made network-aware.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r26"></a>26

</td>
<td align="left" valign="top">

**2 reviewed TCs**<br>TC-036643 → TD-TC-036643.step1.purchase.json, TD-TC-036643.step2.reversal.json (REJECTED `55477087`)<br>TC-036642 → TD-TC-036642.json (REJECTED `bf153bca`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (539):**<br>TC-036644 to TC-036657 (14 TCs)<br>TC-036659 to TC-036674 (16 TCs)<br>TC-036676 to TC-036691 (16 TCs)<br>TC-036693 to TC-036707 (15 TCs)<br>TC-036709 to TC-036723 (15 TCs)<br>TC-036725 to TC-036739 (15 TCs)<br>TC-036741 to TC-036755 (15 TCs)<br>TC-036757 to TC-036771 (15 TCs)<br>TC-036773 to TC-036809 (37 TCs)<br>TC-036811 to TC-036847 (37 TCs)<br>TC-036849 to TC-036852 (4 TCs)<br>TC-036854 to TC-036857 (4 TCs)<br>TC-036859 to TC-036867 (9 TCs)<br>TC-036869 to TC-036882 (14 TCs)<br>TC-036885 to TC-036890 (6 TCs)<br>TC-036892 to TC-036895 (4 TCs)<br>TC-036897 to TC-036905 (9 TCs)<br>TC-036907 to TC-036920 (14 TCs)<br>TC-036923<br>TC-036925 to TC-036928 (4 TCs)<br>TC-036930 to TC-036938 (9 TCs)<br>TC-036940 to TC-036953 (14 TCs)<br>TC-036956<br>TC-036958 to TC-036961 (4 TCs)<br>TC-036963 to TC-036971 (9 TCs)<br>TC-036973 to TC-036986 (14 TCs)<br>TC-036989<br>TC-036991 to TC-036994 (4 TCs)<br>TC-036996 to TC-037017 (22 TCs)<br>TC-037021, TC-037022<br>TC-037024 to TC-037027 (4 TCs)<br>TC-037029 to TC-037037 (9 TCs)<br>TC-037039 to TC-037052 (14 TCs)<br>TC-037055 to TC-037057 (3 TCs)<br>TC-037059 to TC-037061 (3 TCs)<br>TC-037063, TC-037064, TC-037066, TC-037067, TC-037069, TC-037070<br>TC-037072, TC-037073, TC-037075, TC-037076, TC-037078, TC-037079<br>TC-037081 to TC-037083 (3 TCs)<br>TC-037085 to TC-037087 (3 TCs)<br>TC-037089, TC-037090, TC-037092, TC-037093, TC-037095, TC-037096<br>TC-037098, TC-037099, TC-037101, TC-037102, TC-037104, TC-037105<br>TC-037107, TC-037108<br>TC-037110 to TC-037113 (4 TCs)<br>TC-037115, TC-037116, TC-037118, TC-037119, TC-037121, TC-037122<br>TC-037124, TC-037125, TC-037127, TC-037128<br>TC-037130 to TC-037133 (4 TCs)<br>TC-037135, TC-037136, TC-037138, TC-037139, TC-037141, TC-037142<br>TC-037144, TC-037145, TC-037147, TC-037148<br>TC-037150 to TC-037153 (4 TCs)<br>TC-037155, TC-037156, TC-037158, TC-037159, TC-037161, TC-037162<br>TC-037164, TC-037165, TC-037167, TC-037168<br>TC-037170 to TC-037173 (4 TCs)<br>TC-037175, TC-037176, TC-037178, TC-037179, TC-037181, TC-037182<br>TC-037184, TC-037185, TC-037187, TC-037188<br>TC-037190 to TC-037193 (4 TCs)<br>TC-037195, TC-037196, TC-037198, TC-037199, TC-037201, TC-037202<br>TC-037204, TC-037205<br>TC-037207 to TC-037236 (30 TCs)<br>TC-037238, TC-037239, TC-037241, TC-037243, TC-037245, TC-037247<br>TC-037249<br>TC-037251 to TC-037270 (20 TCs)<br>TC-037272, TC-037273<br>TC-037275 to TC-037277 (3 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-09`, `D-11`

</td>
<td align="left" valign="top">

**The card type belongs to this card family; 020 Credit is not required.**<br><br>The validator expects Prompt Code card type 020 (Credit) on every request; Appendix E-2b lists the sent card type in the network's own card family (debit, EBT, fleet, proprietary, stored value, check, loyalty).<br><br>**Conclusion:** An Appendix E-2b financial card type of the stored value card (SVC) family (078 is listed as '078 Phone Stored value'); not 020 Credit<br><br>**Specification check:**<br>
**compendium p.275** [AI review]: "078 Phone Stored value" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=275>)<br><br>
**Recorded reviews:** `55477087` · `bf153bca`; **REJECTED** 2; confidence `high` 2<br>**Detailed report:** [technical sheet, AI review](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 2](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#d2>) · [technical sheet, Defect 6](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#d6>) · [easy-read card 6](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p6>) · [easy-read card 9](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036643** (BR61_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-036643.step1.purchase.json`, `TD-TC-036643.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 -> PromptCode -> CardType`<br><br>**Step 2: What the test data sends / setup.** `0078 (card type 078)` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-036643.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a First Data Standard Gift Card Stored Value test and Appendix E-2b lists 078 as a financial Prompt Code card type of the stored value card (SVC) family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** An Appendix E-2b financial card type of the stored value card (SVC) family (078 is listed as '078 Phone Stored value'); not 020 Credit

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r27"></a>27

</td>
<td align="left" valign="top">

**2 reviewed TCs**<br>TC-036742 → TD-TC-036742.step1.purchase.json, TD-TC-036742.step2.reversal.json (REJECTED `19f4a6bd`)<br>TC-036741 → TD-TC-036741.json (REJECTED `00415e1b`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (56):**<br>TC-036743 to TC-036755 (13 TCs)<br>TC-036989<br>TC-036991 to TC-036994 (4 TCs)<br>TC-036996 to TC-037017 (22 TCs)<br>TC-037021, TC-037075, TC-037076, TC-037101, TC-037102, TC-037121<br>TC-037122, TC-037141, TC-037142, TC-037161, TC-037162, TC-037181<br>TC-037182, TC-037201, TC-037202, TC-037267<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-09`, `D-11`

</td>
<td align="left" valign="top">

**The MasterCard MIT/CIT table is not required for this card brand.**<br><br>The credential-on-file requests already send Table 032/08 and Table 049/02; the only missing item the validator names is Table 056 sub-table 09, which ATL105 describes for the MasterCard card type.<br><br>**Conclusion:** No Table 056 sub-table 09 for a First Data Standard Gift Card Stored Value card; the COF indicators 032/08 and 049/02 are sent<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.142** (printed 10-65) [AI review]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=142>)<br><br>
**Recorded reviews:** `19f4a6bd` · `00415e1b`; **REJECTED** 2; confidence `high` 2<br>**Detailed report:** [technical sheet, AI review](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 6](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#d6>) · [technical sheet, Defect 2](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#d2>) · [easy-read card 7](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p7>) · [easy-read card 10](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036742** (BR61_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-036742.step1.purchase.json`, `TD-TC-036742.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 1 Segment 111 -> Table 056 sub-table 09`<br><br>**Step 2: What the test data sends / setup.** `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-036742.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a First Data Standard Gift Card Stored Value test.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** No Table 056 sub-table 09 for a First Data Standard Gift Card Stored Value card; the COF indicators 032/08 and 049/02 are sent

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r28"></a>28

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-036802 → TD-TC-036802.step1.auth-only.json, TD-TC-036802.step2.totals.json (REJECTED `294e52e0`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (7):**<br>TC-036842 → TD-TC-036842.step1.auth-only.json, TD-TC-036842.step2.totals.json<br>TC-036878 → TD-TC-036878.step1.auth-only.json, TD-TC-036878.step2.totals.json<br>TC-036916 → TD-TC-036916.step1.auth-only.json, TD-TC-036916.step2.totals.json<br>TC-036949 → TD-TC-036949.step1.auth-only.json, TD-TC-036949.step2.totals.json<br>TC-036982 → TD-TC-036982.step1.auth-only.json, TD-TC-036982.step2.totals.json<br>TC-037014 → TD-TC-037014.step1.auth-only.json, TD-TC-037014.step2.totals.json<br>TC-037048 → TD-TC-037048.step1.auth-only.json, TD-TC-037048.step2.totals.json

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-11`

</td>
<td align="left" valign="top">

**The totals card label matches this card family; the CC bucket does not apply.**<br><br>The validator expects the CC bucket of a MasterCard Credit card on every Totals Request; Section 9.2 lists the category that the reviewed label names (AO, TE, DS, DB, FL, PR, CK, EF).<br><br>**Conclusion:** 'AO' (Section 9.2 category of this flow), as sent<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.69** (printed 9-7) [AI review]: "AO Authorization only" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=69>)<br><br>
**Recorded reviews:** `294e52e0`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 6](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#d6>) · [easy-read card 11](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036802** (BR61_TS9_TC31)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only approved → Totals Request<br>**File:** `TD-TC-036802.step1.auth-only.json`, `TD-TC-036802.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 105 -> CardLabel`<br><br>**Step 2: What the test data sends / setup.** `'AO'` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-036802.step1.auth-only.json, TD-TC-036802.step2.totals.json. The totals request (line 20) uses the 'AO' category and every financial step is an Authorization Only, which Section 9.2 groups under 'AO'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** 'AO' (Section 9.2 category of this flow), as sent

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r29"></a>29

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-037267 → TD-TC-037267.json (REJECTED `e03c5e66`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (34):**<br>TC-036644, TC-036646, TC-036661, TC-036663, TC-036679, TC-036681<br>TC-036695, TC-036697, TC-036711, TC-036713, TC-036727, TC-036729<br>TC-036743, TC-036745, TC-036759, TC-036761, TC-036786, TC-036788<br>TC-036825, TC-036827, TC-036864, TC-036866, TC-036902, TC-036904<br>TC-036935, TC-036937, TC-036968, TC-036970, TC-037001, TC-037003<br>TC-037034, TC-037036, TC-037268, TC-037274<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`C-07`

</td>
<td align="left" valign="top">

**The 'different terminal' is an environment value, not a test-data defect.**<br><br>The second terminal of a different-terminal test is generated; the recorded BA/dev decision classes it as an environment value assigned by BUYPASS. Where Segment 100 is deliberately omitted there is no terminal at all.<br><br>**Conclusion:** Do not infer a different generated terminal from an omitted segment<br><br>
**Recorded reviews:** `e03c5e66`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 8](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#d8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037267** (BR61_TS61_TC1)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined"*<br>**Goal:** Required field Terminal Identifier omitted<br>**File:** `TD-TC-037267.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 -> TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `Segment 100 omitted; no TerminalIdentifier` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened TD-TC-037267.json. The negative objective (Required field Terminal Identifier omitted) does not set a different terminal; the finding's empty value comes from that design, not from an unregistered terminal. The recorded C-07 filter also treats the generated terminal as an environment value, not a test-data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** Do not infer a different generated terminal from an omitted segment

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r30"></a>30

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-036888 → TD-TC-036888.json (REJECTED `f4d761ea`)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`C-02`

</td>
<td align="left" valign="top">

**The 'not supported' premise of the negative test is grounded for this card family.**<br><br>The validator checks the premise against the credit card list of Section 10.1.2; the card family's own list of supported transactions does not include the transaction under test.<br><br>**Conclusion:** Keep the negative test: Mail/Phone Reversal is not a supported stored value card (SVC) transaction<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.126** (printed 10-49) [AI review]: "The following point-of-sale transactions are supported for SVC processing:" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=126>)<br><br>
**Recorded reviews:** `f4d761ea`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 4](<First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#d4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036888** (BR61_TS11_TC34)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 First Data Standard Gift Card Stored Value card (transaction not supported) → declined<br>**File:** `TD-TC-036888.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Test objective (negative premise)`<br><br>**Step 2: What the test data sends / setup.** `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 First Data Standard Gift Card Stored Value card (transa` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened TD-TC-036888.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of First Data Standard Gift Card Stored Value: the stored value card (SVC) list of supported transactions does not include Mail/Phone Reversal, so the negative premise is grounded.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** Keep the negative test: Mail/Phone Reversal is not a supported stored value card (SVC) transaction

</td>
</tr>
</tbody>
</table>
