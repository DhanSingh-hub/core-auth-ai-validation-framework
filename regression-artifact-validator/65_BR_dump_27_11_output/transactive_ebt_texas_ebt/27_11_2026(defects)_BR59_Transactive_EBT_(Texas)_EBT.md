# Run Set 27-11-2026: Defect Sheet (BR59 Transactive EBT (Texas) EBT, ATL105 2026-4)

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

[`65_BR_dump_27_11\transactive_ebt_texas_ebt\test_cases\test_cases.jsonl`](<../../../../../../../Downloads/65_BR_dump_27_11/transactive_ebt_texas_ebt/test_cases/test_cases.jsonl>) (365 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

[`65_BR_dump_27_11\transactive_ebt_texas_ebt\test_data`](<../../../../../../../Downloads/65_BR_dump_27_11/transactive_ebt_texas_ebt/test_data>) (589 files)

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

`atl105-full-generated-88e751ce98` (business requirement **BR59**, EBT card family; generator run `20261127T140204857886Z`, state `CANDIDATE`, dimension mapping `candidate`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

[Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md](<Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md>) (technical sheet) · [Transactive_EBT_(Texas)_EBT_Defect_Sheet_Easy_Read.md](<Transactive_EBT_(Texas)_EBT_Defect_Sheet_Easy_Read.md>) (easy-read sheet)

</td>
</tr>
<tr>
<td align="left" valign="top">

Validation

</td>
<td align="left" valign="top">

`atl105_kb.py validate-run`, run key `transactive_ebt_texas_ebt:main:20261130-172634-67e136`: BLOCKED 1 · FAIL 363 · REVIEW 1; AI review: 28 recorded results (NEEDS_SME 13 · REJECTED 7 · COMPLIANT 5 · CONFIRMED 3); `finalize` citation problems: 0

</td>
</tr>
</tbody>
</table>

**How to read the example test data:** a test-data file is the request message sent to BUYPASS. It is built from **segments** (numbered blocks such as **Segment 100** Standard Message, **Segment 111** Variable Information and **Segment 130** EMV chip data). **Segment 111** holds small **tables**. Each table has a **Table ID** (`VariableInformationIndicator`), a **Length** (`VariableInformationLength`) and the **Data** (`VariableInformation`). The test data of this BR uses **Segment 100** Standard Message, **Segment 103** EBT, **Segment 105** Totals, **Segment 111** Variable Information, **Segment 130** EMV Request. The **Prompt Code** is the transaction type (Appendix G) plus the card type (Appendix E-2b); a **Totals Request** is **Segment 105** with one bucket per **Card Label**.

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

1-2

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

3-4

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

5-7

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

8-18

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

19-24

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

**Coverage of the main report:** every section of [Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md](<Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md>) and every card of [Transactive_EBT_(Texas)_EBT_Defect_Sheet_Easy_Read.md](<Transactive_EBT_(Texas)_EBT_Defect_Sheet_Easy_Read.md>) has a row here.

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

§ Purpose and scope: readiness of the 365 TCs (365 `pending_sme`)

</td>
<td align="left" valign="top">

18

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

17

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 1: Follow-on steps send the keyed card's expiry as MMYY instead of YYMM (`D-16`; 53 TCs)

</td>
<td align="left" valign="top">

9

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 2: Other negative tests that break a second rule besides the one under test (`D-09`; 88 TCs)

</td>
<td align="left" valign="top">

20-21

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 3: Totals Request does not match the transactions of the flow (`D-01`; 8 TCs)

</td>
<td align="left" valign="top">

1

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 4: Negative tests whose premise is not in ATL105 - the expected decline is not justified (`C-02`; 2 TCs)

</td>
<td align="left" valign="top">

23

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 5: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready (`I-01`; 364 TCs)

</td>
<td align="left" valign="top">

14

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 6: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) (`D-11`; 275 TCs)

</td>
<td align="left" valign="top">

2, 20-22

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 7: 'Different terminal' negative tests use a terminal BUYPASS does not know (`C-07`; 26 TCs)

</td>
<td align="left" valign="top">

24

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 8: EMV chip data is generated, not captured from a card or simulator (`I-04`; 113 TCs)

</td>
<td align="left" valign="top">

15

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 9: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (`I-12`; 364 TCs)

</td>
<td align="left" valign="top">

17

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 10: Expiry format for stored credentials (entry mode 10) not stated (`S-01`; 37 TCs)

</td>
<td align="left" valign="top">

12

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 11: Expected Response Code not stated for a step, or several codes accepted (`C-04`; 150 TCs)

</td>
<td align="left" valign="top">

8

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 12: Totals Request device versions are generated placeholders (`I-05`; 40 TCs)

</td>
<td align="left" valign="top">

16

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 13: Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts (`S-06`; 8 TCs)

</td>
<td align="left" valign="top">

13

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 14: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (`Q-03`; 34 TCs)

</td>
<td align="left" valign="top">

3-4

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Not defects (shown so they are not raised again)

</td>
<td align="left" valign="top">

No defect row: 1 × Information, 3 × Intended violation of a negative test (correct) in the sheet's examples; validator groups `INFO` 159 TC findings, `N-01` 57 TC findings (N-01 = intended violation of a negative test, INFO = information, V-01 = rule not applicable)

</td>
</tr>
<tr>
<td align="left" valign="top">

§ AI review (Copilot): 28 recorded results

</td>
<td align="left" valign="top">

NEEDS_SME 13 (rows 8-13); REJECTED 7 (rows 20-24); COMPLIANT 5 (no defect; listed in the technical sheet); CONFIRMED 3 (rows 1, 17)

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 1: Totals Request does not match the transactions of the flow (`D-01`)

</td>
<td align="left" valign="top">

1

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 2: Follow-on steps send the keyed card's expiry as MMYY instead of YYMM (`D-16`)

</td>
<td align="left" valign="top">

9

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 3: Prompt Code is not valid (Other negative tests that break a second rule besides the one under test) (`D-09`)

</td>
<td align="left" valign="top">

20

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 4: The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test) (`D-09`)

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

23

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 6: Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

20

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 7: Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

22

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 8: The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

21

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 9: Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

2

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 10: Expected Response Code not stated for a step, or several codes accepted (`C-04`)

</td>
<td align="left" valign="top">

8

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 11: The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context) (`Q-03`)

</td>
<td align="left" valign="top">

3

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 12: The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context) (`Q-04`)

</td>
<td align="left" valign="top">

4

</td>
</tr>
<tr>
<td align="left" valign="top">

Generator coverage report (`test_cases\coverage_report.json`)

</td>
<td align="left" valign="top">

5-7

</td>
</tr>
<tr>
<td align="left" valign="top">

Scenario mapping and SME questions (`requirements_scenarios\`)

</td>
<td align="left" valign="top">

18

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

**8 TCs**<br>TC-035869 → TD-TC-035869.step1.return.json, TD-TC-035869.step2.void-return.json, TD-TC-035869.step3.totals.json<br>TC-035878 → TD-TC-035878.step1.return.json, TD-TC-035878.step2.void-return.json, TD-TC-035878.step3.totals.json<br>TC-035888 → TD-TC-035888.step1.return.json, TD-TC-035888.step2.void-return.json, TD-TC-035888.step3.totals.json<br>TC-035896 → TD-TC-035896.step1.return.json, TD-TC-035896.step2.void-return.json, TD-TC-035896.step3.totals.json<br>TC-035904 → TD-TC-035904.step1.return.json, TD-TC-035904.step2.void-return.json, TD-TC-035904.step3.totals.json<br>TC-035912 → TD-TC-035912.step1.return.json, TD-TC-035912.step2.void-return.json, TD-TC-035912.step3.totals.json<br>TC-035920 → TD-TC-035920.step1.return.json, TD-TC-035920.step2.void-return.json, TD-TC-035920.step3.totals.json<br>TC-035928 → TD-TC-035928.step1.return.json, TD-TC-035928.step2.void-return.json, TD-TC-035928.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(The final totals do not add up the approved transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**The final totals do not add up the approved transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 return $15.00: count +1, amount -$15.00; step 2 void return $15.00: count -1, amount +$15.00. The EF bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000.<br><br>**Why (AI review):** Opened all 3 requests and sidecars: a Merchandise Return of 1500 (count +1, amount -1500) and its Void of a Merchandise Return. Section 9.2 does not state the void's bucket effect (the sidecar says so too), but neither reading - the void cancels the return (no bucket) or leaves it (count 1, amount 1500 subtracted) - gives the file's count 00001, amount 00000000, grand total 00000000.<br><br>**Review:** ❌ confirmed by the AI review on TC-035869 (result `6e5bc0f4`, medium confidence); the other 7 listed TCs carry the same validator finding and were not reviewed one by one.<br><br>**Fix:** Either no bucket (the void cancels the return) or the return's own effect - never count 1 with amount 0<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234)<br>
**ATL105 2026-3, PDF p.232** (printed 12-18): definition of Segment 105 12.6 Totals Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=232)<br>
**CODE-RULE-052** (compendium p.292) [AI review]: "Merchandise Return +count/−amount" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=292)<br>
**CODE-RULE-052** (compendium p.292): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=292)<br>
**CODE-RULE-053** (compendium p.292): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=292)<br>
**SEG-RULE-058** (compendium p.39): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=39)<br>
**SEG-RULE-059** (compendium p.39): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=39)<br><br>
**Detailed report:** [easy-read card 1](<Transactive_EBT_(Texas)_EBT_Defect_Sheet_Easy_Read.md#p1>) · [technical sheet, Defect 3](<Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#d3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035869** (BR59_TS9_TC6)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return → Void of a Merchandise Return → Totals Request<br>**File:** `TD-TC-035869.step1.return.json`, `TD-TC-035869.step2.void-return.json`, `TD-TC-035869.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-035869.step1.return.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `7` + `073`<br>• **Account Number** = **`5564156106144915`**<br>• **Card Discretionary Block Data** = **`30042019635244033310`**<br>• **Encrypted PIN Block Data** = `2510F9…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-035869.step2.void-return.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `U` + `073`<br>• **Account Number** = **`5564156106144915`**<br>• **Card Discretionary Block Data** = **`3004`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`DGBHA3`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-035869.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Card Label** = **`EF  `**<br>• **Card Type Total Count** = **`00001`** ❌<br>• **Card Type Total Amount** = **`00000000`**<br>• **Grand Total** = **`00000000`**<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 return $15.00: count +1, amount -$15.00; step 2 void return $15.00: count -1, amount +$15.00. The EF bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Leave out the EF bucket and send Grand Total 00000000<br><br>**Check by hand:** step 3, [TD-TC-035869.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/transactive_ebt_texas_ebt/test_data/TD-TC-035869.step3.totals.json#L5) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r2"></a>2

</td>
<td align="left" valign="top">

**1 TC**<br>TC-035697 → TD-TC-035697.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The Approval Number is empty where the checker expects one)<br>`D-11`

</td>
<td align="left" valign="top">

**The Approval Number is empty where the checker expects one.**<br><br>**What the checker reports:** The field is empty, but the Approval Number is required on a cancellation.<br><br>**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Populate Approval Number.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.83** (printed 10-6), Section 10.1.2.2 Authorization Only Reversal Transaction: "Element No. 5 (Approval Number)—present in the original transaction—must be present and identical in the Authorization Only Reversal transaction." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=83)<br>
**ATL105 2026-3, PDF p.361** (printed 13-28), Element 5 Approval Number (Chapter 13): "Fixed length of six alphanumeric characters; space-filled" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=361)<br>
**ATL105 2026-3, PDF p.361** (printed 13-28): definition of Element 5 Approval Number (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=361)<br>
**Compendium p.58**: Element 5 Approval Number, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=58)<br><br>
**Detailed report:** [easy-read card 9](<Transactive_EBT_(Texas)_EBT_Defect_Sheet_Easy_Read.md#p9>) · [technical sheet, Defect 6](<Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#d6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035697** (BR59_TS3_TC33)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-035697.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `S` + `073`<br>• **Account Number** = **`5533162159696551`**<br>• **Card Discretionary Block Data** = **`2703`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **empty** ⚠️<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What the checker reports.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-035697.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/transactive_ebt_texas_ebt/test_data/TD-TC-035697.json#L23) → Standard Message Data Segment (Segment 100) → `ApprovalNumber`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r3"></a>3

</td>
<td align="left" valign="top">

**33 TCs**<br>TC-035587, TC-035593, TC-035594, TC-035602, TC-035624, TC-035630<br>TC-035631, TC-035639, TC-035660, TC-035667, TC-035675, TC-035699<br>TC-035706, TC-035714, TC-035732, TC-035739, TC-035747, TC-035765<br>TC-035772, TC-035780, TC-035798, TC-035805, TC-035813, TC-035831<br>TC-035838, TC-035846, TC-035994<br>TC-035996 to TC-036000 (5 TCs)<br>TC-036003<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 quote cited in the test case is not word for word on its page)<br>`Q-03`

</td>
<td align="left" valign="top">

**The ATL105 quote cited in the test case is not word for word on its page.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [easy-read card 11](<Transactive_EBT_(Texas)_EBT_Defect_Sheet_Easy_Read.md#p11>) · [technical sheet, Defect 14](<Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#d14>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035587** (BR59_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-035587.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5564736961175524`**<br>• **Card Discretionary Block Data** = **`29062014797705322510`**<br>• **Encrypted PIN Block Data** = `6AAFC7…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What the checker reports.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](../../../../../../../Downloads/65_BR_dump_27_11/transactive_ebt_texas_ebt/test_cases/test_cases.jsonl#L2)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r4"></a>4

</td>
<td align="left" valign="top">

**1 TC**<br>TC-036005 → TD-TC-036005.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 rule exists, but the cited page does not state it)<br>`Q-04`

</td>
<td align="left" valign="top">

**The ATL105 rule exists, but the cited page does not state it.**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.96 (printed 10-17) does not say so.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203)<br><br>
**Detailed report:** [easy-read card 12](<Transactive_EBT_(Texas)_EBT_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036005** (BR59_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-036005.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5568190062386018`**<br>• **Card Discretionary Block Data** = **`31092010845514066610`**<br>• **Encrypted PIN Block Data** = `AEBF61…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**What the checker reports.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 365](../../../../../../../Downloads/65_BR_dump_27_11/transactive_ebt_texas_ebt/test_cases/test_cases.jsonl#L365)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r5"></a>5

</td>
<td align="left" valign="top">

**No TC exists** for these codes<br>Source: `transactive_ebt_texas_ebt\test_cases\coverage_report.json` →<br>• `dimension_codes.transaction_type.missing` = `4`<br>• `dimension_codes.card_type.missing` = `074`<br>• `dimension_codes.entry_mode.missing` = `80`, `86`, `95`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(spec values never tested)

</td>
<td align="left" valign="top">

**Transaction type `4` and card type `074` and POS entry modes `80`, `86`, `95` are expected but never used by a positive test case.**<br><br>The generator's own coverage report lists, per dimension, the codes it **expects** for this BR and the codes that appear **in a positive** test:<br>• **Transaction types** (Appendix G, compendium p.276): expects 4, positive tests use 3; missing: **`4`** = *Customer-activated Purchase/Capture Customer-activated purchase completion*<br>• **Card types** (Appendix E-2b, compendium p.274): expects 2, positive tests use 1; missing: **`074`** = *EBT cash benefits EBT*<br>• **POS entry modes** (Appendix J, compendium p.280): expects 12, positive tests use 9; missing: **`80`** = *Chip card capable – unaltered track data read (contact EMV fallback to swiped)*; **`86`** = *Dual interface contactless chip to contact chip*; **`95`** = *ICC read – CVV data unreliable*<br><br>**Effect:** if the host mishandles these values, no positive test of this BR would catch it.<br><br>**Fix:** add at least one happy-path TC per missing code, or record an SME decision that the code is out of scope for this BR.

</td>
<td align="left" valign="top">

**Reference test case:** **TC-035586** (BR59_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Why this one:** it is the BR's first happy path; a test for a missing code would be this message with only that code changed.<br>**File:** `TD-TC-035586.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5564736961175524`**<br>• **Card Discretionary Block Data** = **`29062014797705322510`**<br>• **Encrypted PIN Block Data** = `6AAFC7…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is missing.** no positive TC uses transaction types `4` (coverage report `in_a_positive` = `0`, `7`, `E`); no positive TC uses card types `074` (coverage report `in_a_positive` = `073`); no positive TC uses POS entry modes `80`, `86`, `95` (coverage report `in_a_positive` = `01`, `02`, `05`, `07`, `10`, `79`, `82`, `90`, `91`) ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r6"></a>6

</td>
<td align="left" valign="top">

**63 scenarios with no test cases** (no TD files exist)<br>• 21 × `@SUPERMARKET-ATTENDED`<br>• 21 × `@MAIL_ORDER-ATTENDED`<br>• 21 × `@UTILITIES-ATTENDED`<br>Source: `transactive_ebt_texas_ebt\test_cases\coverage_report.json` → `scenarios.without_test_cases`; `skips_by_reason`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(scenarios deferred / skipped)

</td>
<td align="left" valign="top">

**63 of the 115 planned scenarios (55%) produced no test cases.**<br><br>A **scenario** is a combination of card program, transaction, entry mode and merchant context. The generator planned **115** for this BR and built test cases for **52**.<br><br>**Why the others are missing:**<br>• **21 scenarios**: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **21 scenarios**: *"deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **21 scenarios**: *"deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br><br>**Effect:** whole merchant contexts are untested until the SME decides.<br><br>**Fix:** get the SME decision on the deferred contexts, then regenerate.

</td>
<td align="left" valign="top">

**Example scenario (no test data):** **`TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED`**<br><br>**Step 1: Is there a TC?** No. The coverage report lists it under `scenarios.without_test_cases`, so no `TD-TC-…json` file exists.<br><br>**Step 2: Why not?** The coverage report gives the reason: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*.<br><br>**Step 3: Action.** The SME decides on the context → the generator regenerates → TCs and TDs are created.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r7"></a>7

</td>
<td align="left" valign="top">

**All 365 TCs** (rules are only checked inside other tests)<br>Source: `transactive_ebt_texas_ebt\test_cases\coverage_report.json` → `rules`:<br>• `linked_request_rules` = **439**<br>• `tested_by_own_test_case` = **0**<br>• `referenced_on_happy_paths` = **439**<br>• `response_check_rules` = **13**

</td>
<td align="left" valign="top">

**Coverage gap**<br>(no dedicated test per spec rule)

</td>
<td align="left" valign="top">

**None of the 439 request rules has its own dedicated test case.**<br><br>The generator linked **439** spec rules to the request messages of this BR. `referenced_on_happy_paths` = 439: they are checked as side conditions inside happy-path tests, and `tested_by_own_test_case` = **0**. This BR has 90 negative / boundary TCs (`negative_share` = 0.247).<br><br>**Effect:** a happy path proves that a correct message is accepted; it does not prove that a wrong one is rejected.<br><br>**Fix:** treat the rule coverage as indirect only, and add focused negative TCs for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry), each breaking **one** rule.

</td>
<td align="left" valign="top">

**Example test case:** **TC-035586** (BR59_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**File:** `TD-TC-035586.json`<br><br>**Step 1: What the TC carries.** **8 `rule_checks`**, for example:<br>• **`LEG-TXN-TYPE`**: Prompt Code positions 1-1 must be in `0` (*Appendix G Transaction Type of the leg (element 78 p.400-401)*); sent `0` ✅<br>• **`LEG-CARD-TYPE`**: Prompt Code positions 2-4 must be in `073` (*Appendix E card type (element 78 p.400-401)*); sent `073` ✅<br>• **`LEG-ENTRY-MODE`**: Table 005 positions 1-2 must be in `05` (*Appendix J PAN Entry Mode (Table 005 positions 1-2, p.638; follow-on 90 → 02)*); sent `05` ✅<br><br>**Step 2: What this proves.** Only that a **correct** value is accepted.<br><br>**Step 3: What is missing.** The coverage report counts `tested_by_own_test_case` = 0: no TC was built to break one of these rules on its own and expect the decline.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r8"></a>8

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-035697 → TD-TC-035697.json (NEEDS_SME `9b3b5c1c`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (149):**<br>TC-035606 to TC-035608 (3 TCs)<br>TC-035610 to TC-035613 (4 TCs)<br>TC-035644 to TC-035646 (3 TCs)<br>TC-035648 to TC-035651 (4 TCs)<br>TC-035659<br>TC-035679 to TC-035681 (3 TCs)<br>TC-035683 to TC-035686 (4 TCs)<br>TC-035698<br>TC-035718 to TC-035720 (3 TCs)<br>TC-035722 to TC-035725 (4 TCs)<br>TC-035751 to TC-035753 (3 TCs)<br>TC-035755 to TC-035758 (4 TCs)<br>TC-035784 to TC-035786 (3 TCs)<br>TC-035788 to TC-035791 (4 TCs)<br>TC-035816 to TC-035818 (3 TCs)<br>TC-035820 to TC-035823 (4 TCs)<br>TC-035850 to TC-035852 (3 TCs)<br>TC-035854 to TC-035857 (4 TCs)<br>TC-035864 to TC-035871 (8 TCs)<br>TC-035873 to TC-035880 (8 TCs)<br>TC-035882 to TC-035889 (8 TCs)<br>TC-035891 to TC-035897 (7 TCs)<br>TC-035899 to TC-035905 (7 TCs)<br>TC-035907 to TC-035913 (7 TCs)<br>TC-035915 to TC-035921 (7 TCs)<br>TC-035923 to TC-035929 (7 TCs)<br>TC-035931 to TC-035933 (3 TCs)<br>TC-035935 to TC-035937 (3 TCs)<br>TC-035939, TC-035940, TC-035942, TC-035943, TC-035945, TC-035946<br>TC-035948, TC-035949, TC-035951, TC-035952, TC-035954, TC-035955<br>TC-035965, TC-035968, TC-035971, TC-035973, TC-035975, TC-035977<br>TC-035979 to TC-035986 (8 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`C-04`

</td>
<td align="left" valign="top">

**The test case accepts several response codes or leaves the expected code open.**<br><br>The definition accepts more than one Response Code (or none) for a step. Without a verified single code the test cannot fail for the right reason; the code must come from BUYPASS or a reference run.<br><br>**Action:** An operation-specific Response Code oracle<br><br>
**Recorded reviews:** `9b3b5c1c`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 11](<Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#d11>) · [easy-read card 10](<Transactive_EBT_(Texas)_EBT_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035697** (BR59_TS3_TC33)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-035697.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Expected Response Code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-035697.json. ⚠️<br><br>**Step 4: Action.** An operation-specific Response Code oracle

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r9"></a>9

</td>
<td align="left" valign="top">

**1 reviewed TC** (2 results)<br>TC-035743 → TD-TC-035743.step1.purchase.json, TD-TC-035743.step2.reversal.json (NEEDS_SME `d917e23a`, NEEDS_SME `5757e589`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (52):**<br>TC-035744 to TC-035746 (3 TCs)<br>TC-035751 to TC-035758 (8 TCs)<br>TC-035776 to TC-035779 (4 TCs)<br>TC-035784 to TC-035791 (8 TCs)<br>TC-035809 to TC-035812 (4 TCs)<br>TC-035816 to TC-035823 (8 TCs)<br>TC-035900 to TC-035904 (5 TCs)<br>TC-035908 to TC-035912 (5 TCs)<br>TC-035916 to TC-035920 (5 TCs)<br>TC-035975, TC-035977<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`D-16`

</td>
<td align="left" valign="top">

**The follow-on expiry format is stated only for credit, debit and stored value cards.**<br><br>The follow-on step repeats the keyed MMYY expiry, which read as YYMM is not a valid month. ATL105 states the YYMM follow-on format for credit, debit and stored value processing, but not for these card families; the statement is not generalized.<br><br>**Action:** BUYPASS-confirmed follow-on card data format for Transactive EBT (Texas) EBT (if YYMM as for credit, debit and stored value: 3204)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15) [AI review]: "followed by the 4 digit Expiration Date (Storage format – YYMM)" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br><br>
**Recorded reviews:** `d917e23a` · `5757e589`; **NEEDS_SME** 2; confidence `medium` 2<br>**Detailed report:** [technical sheet, AI review](<Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 1](<Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#d1>) · [easy-read card 2](<Transactive_EBT_(Texas)_EBT_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035743** (BR59_TS5_TC10)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-035743.step1.purchase.json`, `TD-TC-035743.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 -> CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0432 (step 1 keyed MMYY 0432; Table 005=011)` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-035743.step1.purchase.json and TD-TC-035743.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0432) and repeats 0432, which read in the storage format YYMM is month 32 - not a valid month. ATL105 states the YYMM follow-on storage format for credit, debit and stored value processing, but not for EBT processing; that statement is not generalized to Transactive EBT (Texas) EBT. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed follow-on card data format for Transactive EBT (Texas) EBT (if YYMM as for credit, debit and stored value: 3204)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r10"></a>10

</td>
<td align="left" valign="top">

**1 reviewed TC** (7 results)<br>TC-035798 → TD-TC-035798.json (NEEDS_SME `e24b195f`, NEEDS_SME `d0e54560`, NEEDS_SME `9e2aebb5`, NEEDS_SME `4fa84ad2`, NEEDS_SME `db5fe6ce`, NEEDS_SME `b2b2a841`, NEEDS_SME `a40b2ac2`)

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
**Recorded reviews:** `e24b195f` · `d0e54560` · `9e2aebb5` · `4fa84ad2` · `db5fe6ce` · `b2b2a841` · `a40b2ac2`; **NEEDS_SME** 7; confidence `medium` 7<br>**Detailed report:** [technical sheet, AI review](<Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035798** (BR59_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-035798.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/18; response K-034`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; gating sub-table 18 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-035798.json and its sidecar. The request lacks Table 049 sub-table 18, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Check a returned Table 034 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r11"></a>11

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-035604 → TD-TC-035604.json (NEEDS_SME `b79b1012`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The Incremental Authorization transaction number is still a client / simulator value.**<br><br>Table 082 carries an awaited client value. A single original request with a provisional value cannot show that the number is unique per terminal or that it is repeated on every follow-on of the series.<br><br>**Action:** Unique TTN per open original IA; retained across its series<br><br>**Specification check:**<br>
**VARINFO-RULE-196** (compendium p.263) [AI review]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=263>)<br><br>
**Recorded reviews:** `b79b1012`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035604** (BR59_TS1_TC22)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-035604.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 -> Table 082`<br><br>**Step 2: What the test data sends / setup.** `1410; awaiting_client_value` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-035604.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. ⚠️<br><br>**Step 4: Action.** Unique TTN per open original IA; retained across its series

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r12"></a>12

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-035798 → TD-TC-035798.json (NEEDS_SME `16190849`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (36):**<br>TC-035800 to TC-035803 (4 TCs)<br>TC-035805 to TC-035826 (22 TCs)<br>TC-035830<br>TC-035915 to TC-035921 (7 TCs)<br>TC-035951, TC-035952<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-01`

</td>
<td align="left" valign="top">

**The expiry format for stored credentials (entry mode 10) is not stated in ATL105.**<br><br>The requests use stored-credential entry mode 10. The only expiry-format rule read (MMYY) is for manually keyed cards and cannot decide the stored-credential layout.<br><br>**Action:** Clarify the expiry format for stored credentials<br><br>**Specification check:**<br>
**ELEM-A-RULE-036** (compendium p.80) [AI review]: "Manually keyed card → expiration date MMYY in No. 12" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=80>)<br><br>
**Recorded reviews:** `16190849`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 10](<Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#d10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035798** (BR59_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-035798.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 -> CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0829` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-035798.json. The opened request uses stored-credential entry mode 10, not manual entry. The cited MMYY rule is conditional on manually keyed cards and cannot decide the stored-credential layout. ⚠️<br><br>**Step 4: Action.** Clarify the expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r13"></a>13

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-035870 → TD-TC-035870.step1.return.json, TD-TC-035870.step2.totals.json (NEEDS_SME `49f9b95f`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (7):**<br>TC-035879 → TD-TC-035879.step1.return.json, TD-TC-035879.step2.totals.json<br>TC-035889 → TD-TC-035889.step1.return.json, TD-TC-035889.step2.totals.json<br>TC-035897 → TD-TC-035897.step1.return.json, TD-TC-035897.step2.totals.json<br>TC-035905 → TD-TC-035905.step1.return.json, TD-TC-035905.step2.totals.json<br>TC-035913 → TD-TC-035913.step1.return.json, TD-TC-035913.step2.totals.json<br>TC-035921 → TD-TC-035921.step1.return.json, TD-TC-035921.step2.totals.json<br>TC-035929 → TD-TC-035929.step1.return.json, TD-TC-035929.step2.totals.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-06`

</td>
<td align="left" valign="top">

**ATL105 does not define the sign of a negative totals amount after a return.**<br><br>A Merchandise Return reduces the dollar total; no signed representation of a negative amount is defined and the sidecars await the device totals.<br><br>**Action:** BUYPASS-confirmed encoding of a negative amount after the return<br><br>**Specification check:**<br>
**CODE-RULE-052** (compendium p.292) [AI review]: "Merchandise Return +count/−amount" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=292>)<br><br>
**Recorded reviews:** `49f9b95f`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 13](<Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#d13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035870** (BR59_TS9_TC7)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-035870.step1.return.json`, `TD-TC-035870.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 -> totals`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-035870.step1.return.json, TD-TC-035870.step2.totals.json. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed encoding of a negative amount after the return

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r14"></a>14

</td>
<td align="left" valign="top">

**364 TCs** (validator rule `TERMINAL_PLACEHOLDER`)<br>TC-035586 to TC-035620 (35 TCs)<br>TC-035622 to TC-035656 (35 TCs)<br>TC-035658 to TC-035660 (3 TCs)<br>TC-035662 to TC-035665 (4 TCs)<br>TC-035667 to TC-035675 (9 TCs)<br>TC-035677 to TC-035687 (11 TCs)<br>TC-035689, TC-035690<br>TC-035693 to TC-035699 (7 TCs)<br>TC-035701 to TC-035704 (4 TCs)<br>TC-035706 to TC-035714 (9 TCs)<br>TC-035716 to TC-035726 (11 TCs)<br>TC-035728, TC-035729, TC-035732<br>TC-035734 to TC-035737 (4 TCs)<br>TC-035739 to TC-035747 (9 TCs)<br>TC-035749 to TC-035759 (11 TCs)<br>TC-035761, TC-035762, TC-035765<br>TC-035767 to TC-035770 (4 TCs)<br>TC-035772 to TC-035780 (9 TCs)<br>TC-035782 to TC-035792 (11 TCs)<br>TC-035794, TC-035795, TC-035798<br>TC-035800 to TC-035803 (4 TCs)<br>TC-035805 to TC-035826 (22 TCs)<br>TC-035830, TC-035831<br>TC-035833 to TC-035836 (4 TCs)<br>TC-035838 to TC-035846 (9 TCs)<br>TC-035848 to TC-035858 (11 TCs)<br>TC-035860, TC-035861<br>TC-035864 to TC-035871 (8 TCs)<br>TC-035873 to TC-035880 (8 TCs)<br>TC-035882 to TC-035889 (8 TCs)<br>TC-035891 to TC-035897 (7 TCs)<br>TC-035899 to TC-035905 (7 TCs)<br>TC-035907 to TC-035913 (7 TCs)<br>TC-035915 to TC-035921 (7 TCs)<br>TC-035923 to TC-035929 (7 TCs)<br>TC-035931 to TC-035933 (3 TCs)<br>TC-035935 to TC-035937 (3 TCs)<br>TC-035939, TC-035940, TC-035942, TC-035943, TC-035945, TC-035946<br>TC-035948, TC-035949, TC-035951, TC-035952, TC-035954, TC-035955<br>TC-035957 to TC-036000 (44 TCs)<br>TC-036003, TC-036005<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Terminal Identifier is a generated placeholder)<br>`I-01`

</td>
<td align="left" valign="top">

**The Terminal Identifier is a generated placeholder, yet the test cases are marked ready.**<br><br>**What the validator reports:**<br>• The Terminal Identifier is a placeholder: The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.<br><br>**BA explanation:** *"Every request uses a made-up terminal. BUYPASS only accepts terminals it has set up, so these tests cannot run until the real Terminal ID is supplied - and they should not be 'ready' until then."*<br><br>**Expected:** Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.<br><br>**How to check:** merchant_provenance = placeholder; flags MERCHANT_PLACEHOLDER.<br><br>**Action:**<br>• Client / BUYPASS supply the real Terminal Identifier of the merchant's terminal; every step uses it and the Segment 100 length is recalculated.<br>• A test case with a placeholder terminal has a status other than 'ready'.<br>• A regression check flags 'ready' test cases whose merchant is a placeholder.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "The Terminal Identifier must be assigned by and set up at BUYPASS." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code)." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br><br>
**Detailed report:** [technical sheet, Defect 5](<Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#d5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035586** (BR59_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-035586.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5564736961175524`**<br>• **Card Discretionary Block Data** = **`29062014797705322510`**<br>• **Encrypted PIN Block Data** = `6AAFC7…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`** ⚠️<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is awaited.** The Terminal Identifier is a placeholder ⚠️<br>• **Where** = `Standard Message Data Segment -> TerminalIdentifier (every step)`<br>• **Actual** = `JX41894821001` ⚠️<br>• **Expected** = Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location.<br><br>**Why:** The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r15"></a>15

</td>
<td align="left" valign="top">

**113 TCs** (validator rules: `EMV_CA_CHECKSUM_SAMPLE` 113, `EMV_PLACEHOLDER_CRYPTO` 113, `EMV_CONTACTLESS_TEMPLATE` 53)<br>TC-035586 to TC-035620 (35 TCs)<br>TC-035622 to TC-035656 (35 TCs)<br>TC-035658<br>TC-035864 to TC-035871 (8 TCs)<br>TC-035873 to TC-035880 (8 TCs)<br>TC-035931 to TC-035933 (3 TCs)<br>TC-035935 to TC-035937 (3 TCs)<br>TC-035957, TC-035958<br>TC-035964 to TC-035969 (6 TCs)<br>TC-035980, TC-035981, TC-035987, TC-035988<br>TC-035994 to TC-036000 (7 TCs)<br>TC-036003<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(EMV chip data is generated, not from a card / simulator)<br>`I-04`

</td>
<td align="left" valign="top">

**EMV chip data is generated, not captured from a card or simulator.**<br><br>**What the validator reports:**<br>• The CA Public Key File Checksum is a sample value: The format is right (25 digits), but the value must be the checksum received in the device's last CA Public Key File Load; the test case marks it as a configured test-data value.<br>• Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders: ATL105 requires the exact values from the card-to-terminal interface; generated values cannot be authenticated by the issuer.<br>• Contactless chip data reuses the contact tag set: The contactless request carries the same tags as the contact requests and no contactless-specific tag (9F6E, 9F6D, 9F7C, 9F66). ATL105 Appendix R lists an example only, so this cannot be decided from the spec.<br><br>**BA explanation:** *"Cryptogram, counters and terminal results in the chip data are generated values. The issuer cannot validate them, so the test needs chip data from the client's test card or simulator."*<br><br>**Expected:** Confirm the checksum of the host's current CA Public Key file before execution. Produce the chip data with a card simulator / HSM before execution.<br><br>**How to check:** See the EMV finding text in the guide / sheet.<br><br>**Action:**<br>• Element 190 comes from the client's test card or simulator; the CA Public Key checksum comes from the current key load.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.470** (printed 13-137), Element 187 CA Public Key File Checksum (Chapter 13): "Once received, the checksum must be used for all subsequent EMV transaction requests from this device." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=470>)<br>
**ATL105 2026-3, PDF p.471** (printed 13-138), Element 190 EMV Chip Data (Chapter 13): "All data elements must contain the exact values that were present on the card to terminal interface." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=471>)<br>
**ATL105 2026-3, PDF p.690** (printed Appendix R-1), Appendix R. EMV Chip Data Example: "The below table does not contain complete list of tags." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=690>)<br><br>
**Detailed report:** [technical sheet, Defect 8](<Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#d8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035586** (BR59_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-035586.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5564736961175524`**<br>• **Card Discretionary Block Data** = **`29062014797705322510`**<br>• **Encrypted PIN Block Data** = `6AAFC7…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.** ⚠️<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is awaited.** The CA Public Key File Checksum is a sample value ⚠️<br>• **Where** = `EMV Request Data Segment -> CAPublicKeyFileChecksum (every EMV request)`<br>• **Actual** = `2012091700000100000102171` ⚠️<br>• **Expected** = Confirm the checksum of the host's current CA Public Key file before execution.<br><br>**Why:** The format is right (25 digits), but the value must be the checksum received in the device's last CA Public Key File Load; the test case marks it as a configured test-data value.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r16"></a>16

</td>
<td align="left" valign="top">

**40 TCs** (validator rule `TOTALS_VERSION_PLACEHOLDER`)<br>TC-035613, TC-035614, TC-035651, TC-035652, TC-035686, TC-035687<br>TC-035725, TC-035726, TC-035758, TC-035759, TC-035791, TC-035792<br>TC-035823, TC-035824, TC-035857, TC-035858, TC-035869, TC-035870<br>TC-035878, TC-035879, TC-035888, TC-035889, TC-035896, TC-035897<br>TC-035904, TC-035905, TC-035912, TC-035913, TC-035920, TC-035921<br>TC-035928, TC-035929, TC-035932, TC-035936, TC-035940, TC-035943<br>TC-035946, TC-035949, TC-035952, TC-035955<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Totals Request device versions are generated placeholders)<br>`I-05`

</td>
<td align="left" valign="top">

**Totals Request device versions are generated placeholders.**<br><br>**What the validator reports:**<br>• The device version fields of the Totals Request are generated values: ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.<br><br>**Expected:** Use the versions of the certified device that runs the test.<br><br>**How to check:** Hardware/Software/Firmware Version hold random strings.<br><br>**Action:**<br>• Client to supply the versions of the certified device.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.379** (printed 13-46), Element 43 Hardware Version (Chapter 13): "Fixed length of four or eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=379>)<br>
**ATL105 2026-3, PDF p.407** (printed 13-74), Element 96 Software Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=407>)<br>
**ATL105 2026-3, PDF p.377** (printed 13-44), Element 39 Firmware Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=377>)<br><br>
**Detailed report:** [technical sheet, Defect 12](<Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#d12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035613** (BR59_TS1_TC31)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-035613.step1.purchase.json`, `TD-TC-035613.step2.reversal.json`, `TD-TC-035613.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-035613.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5533157495073770`**<br>• **Card Discretionary Block Data** = **`30122014287633207310`**<br>• **Encrypted PIN Block Data** = `BB6751…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-035613.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5533157495073770`**<br>• **Card Discretionary Block Data** = **`3012`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`ABFDZT`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-035613.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`084`** ⚠️<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br><br>**What is awaited.** The device version fields of the Totals Request are generated values ⚠️<br>• **Where** = `TD-TC-035613.step3.totals.json -> Totals Data Segment`<br>• **Actual** = `G09NL2M6, T9OOGFEZ, QVQCBQ47` ⚠️<br>• **Expected** = Use the versions of the certified device that runs the test.<br><br>**Why:** ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r17"></a>17

</td>
<td align="left" valign="top">

**364 TCs** (validator rule `KB_DECLARED_STAND_IN`)<br>Reviewed by the AI: TC-035586 (CONFIRMED `de044953`), TC-035598 (CONFIRMED `b5b96b75`)<br>TC-035586 to TC-035620 (35 TCs)<br>TC-035622 to TC-035656 (35 TCs)<br>TC-035658 to TC-035660 (3 TCs)<br>TC-035662 to TC-035665 (4 TCs)<br>TC-035667 to TC-035675 (9 TCs)<br>TC-035677 to TC-035687 (11 TCs)<br>TC-035689, TC-035690<br>TC-035693 to TC-035699 (7 TCs)<br>TC-035701 to TC-035704 (4 TCs)<br>TC-035706 to TC-035714 (9 TCs)<br>TC-035716 to TC-035726 (11 TCs)<br>TC-035728, TC-035729, TC-035732<br>TC-035734 to TC-035737 (4 TCs)<br>TC-035739 to TC-035747 (9 TCs)<br>TC-035749 to TC-035759 (11 TCs)<br>TC-035761, TC-035762, TC-035765<br>TC-035767 to TC-035770 (4 TCs)<br>TC-035772 to TC-035780 (9 TCs)<br>TC-035782 to TC-035792 (11 TCs)<br>TC-035794, TC-035795, TC-035798<br>TC-035800 to TC-035803 (4 TCs)<br>TC-035805 to TC-035826 (22 TCs)<br>TC-035830, TC-035831<br>TC-035833 to TC-035836 (4 TCs)<br>TC-035838 to TC-035846 (9 TCs)<br>TC-035848 to TC-035858 (11 TCs)<br>TC-035860, TC-035861<br>TC-035864 to TC-035871 (8 TCs)<br>TC-035873 to TC-035880 (8 TCs)<br>TC-035882 to TC-035889 (8 TCs)<br>TC-035891 to TC-035897 (7 TCs)<br>TC-035899 to TC-035905 (7 TCs)<br>TC-035907 to TC-035913 (7 TCs)<br>TC-035915 to TC-035921 (7 TCs)<br>TC-035923 to TC-035929 (7 TCs)<br>TC-035931 to TC-035933 (3 TCs)<br>TC-035935 to TC-035937 (3 TCs)<br>TC-035939, TC-035940, TC-035942, TC-035943, TC-035945, TC-035946<br>TC-035948, TC-035949, TC-035951, TC-035952, TC-035954, TC-035955<br>TC-035957 to TC-036000 (44 TCs)<br>TC-036003, TC-036005<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value))<br>`I-12`

</td>
<td align="left" valign="top">

**Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value).**<br><br>**What the validator reports:**<br>• Declared stand-in (awaiting_client_value): Account Number: Declared stand-in: test_data_meta/TD-TC-035586.meta.json lists AccountNumber = '5564736961175524' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5564736961175524'.<br><br>**Why it matters:** Declared stand-in: test_data_meta/TD-TC-035743.step1.purchase.meta.json lists AccountNumber = '5569160695878649' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5569160695878649'.<br><br>**Expected:** Client to supply the value; recalculate the segment length when it is filled in.<br><br>**How to check:** Open the step's test_data_meta/&lt;file&gt;.meta.json: valueSubstitutions lists the field with kind awaiting_client_value; the test case lists it in awaiting_inputs.<br><br>**Action:**<br>• Client to supply the value; recalculate the segment length when it is filled in.<br><br>**AI review:** **CONFIRMED** for TC-035586 (`de044953`): Opened TD-TC-035586.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.; **CONFIRMED** for TC-035598 (`b5b96b75`): Opened TD-TC-035598.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.<br><br>
**Detailed report:** [technical sheet, Defect 9](<Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#d9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035586** (BR59_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-035586.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5564736961175524`** ⚠️<br>• **Card Discretionary Block Data** = **`29062014797705322510`**<br>• **Encrypted PIN Block Data** = `6AAFC7…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is awaited.** Declared stand-in (awaiting_client_value): Account Number ⚠️<br>• **Where** = `TD-TC-035586.json -> Standard Message Data Segment -> AccountNumber`<br>• **Actual** = `5564736961175524` ⚠️<br>• **Expected** = Client to supply the value; recalculate the segment length when it is filled in.<br><br>**Why:** Declared stand-in: test_data_meta/TD-TC-035586.meta.json lists AccountNumber = '5564736961175524' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5564736961175524'.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r18"></a>18

</td>
<td align="left" valign="top">

**All 365 TCs** by status (`status` field in `test_cases.jsonl`):<br>• **`pending_sme`**: **365**<br><br>Scenario mapping (`requirements_scenarios\business_scenarios.json`): `unconfirmed` 115; open SME questions: 25<br><br>Validator result: BLOCKED 1 · FAIL 363 · REVIEW 1

</td>
<td align="left" valign="top">

**Execution readiness blocker**

</td>
<td align="left" valign="top">

**None of the 365 test cases is marked ready to run; every test case waits for an SME decision on the scenario mapping.**<br><br>The generator gives every TC a **status**:<br>• **`pending_sme`** (365): the TC's scenario is not confirmed (`scenario_status` = `unconfirmed` on 365 TCs, `requires_sme` = true on 365). The generator's mapping of this BR's dimension pairs waits for an SME answer: `open_pair_questions.json` lists **25** questions (`txn_category-entry_mode` 17, `program-entry_mode` 8).<br><br>**Client inputs named in the TCs** (`awaiting_inputs`, TCs that name them):<br>• Segment 100 Account Number - awaiting a client-supplied value: 364<br>• Segment 100 Card Discretionary Block Data - data read from the card (p.371) of the client's test card, together with its Account Number: 364<br>• Segment 100 Encrypted PIN Block Data - DUKPT PIN block from the client's EBT test card and key; not required for a completion (p.382): 362<br>• Terminal Identifier registered with BUYPASS (the merchant is a placeholder): 325<br>• Segment 111 Variable Information Length [3] - Table 006 length follows its awaited data: 45<br>• Segment 111 Variable Information [3] - Table 006: Table 006 Currency Code Information data from the client's test data (the layout gives no single spec value) - p.555…: 45<br><br>**SME notes in the TCs** (`conformance_notes`): *"EMV AID for TRANSACTIVE_EBT_TEXAS EBT pending SME (SME-EMV-01)"* (113 TCs)<br><br>**Effect:** the run set is generated and validated, but almost none of it can be executed yet.<br><br>**Action:** the SME answers the open mapping questions (unblocks the `pending_sme` TCs), the client supplies the awaited values (rows 14-17), and the generator rechecks the blocked TCs.

</td>
<td align="left" valign="top">

**Test case:** **TC-035586** (BR59_TS1_TC4), the BR's first happy path<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-035586.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5564736961175524`**<br>• **Card Discretionary Block Data** = **`29062014797705322510`**<br>• **Encrypted PIN Block Data** = `6AAFC7…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Why it cannot run yet.**<br>• `status` = `pending_sme`; `scenario_status` = `unconfirmed`; `requires_sme` = `true` ⚠️<br>• Open SME question for scenario `BR59_TS1`: `Q-program-entry_mode-EBT-EMV_CONTACT` (pair `program-entry_mode`: *EBT* × *EMV Contact Chip*) ⚠️<br>• Awaiting: *"Terminal Identifier of merchant M01 registered with the host (merchants.json terminal_id); JX41894821001 is a same-layout generated value"* ⚠️<br>• Awaiting: *"step 1: 100 Account Number - awaiting a client-supplied value"* ⚠️<br>• Awaiting: *"step 1: 100 Card Discretionary Block Data - data read from the card (p.371) of the client's test card, together with its Account Number"* ⚠️<br>• Awaiting: *"step 1: 100 Encrypted PIN Block Data - DUKPT PIN block from the client's EBT test card and key; not required for a completion (p.382)"* ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r19"></a>19

</td>
<td align="left" valign="top">

**363 TCs** affected; **639 findings** (no test-data change for the rejected examples)<br>Validator rule → findings / TCs:<br>• `FIELD_78` (D-09/D-11) → 547 / 363<br>• `FIELD_105_13` (D-11) → 32 / 32<br>• `COF_INDICATORS_MISSING` (D-09/D-11) → 58 / 37<br>• `X_NEG_PREMISE` (C-02) → 2 / 2

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(rules written for MasterCard Credit)

</td>
<td align="left" valign="top">

**The validator applies MasterCard Credit rules to this ebt BR, so these findings do not fit the card family under test.**<br><br>Validator result of this BR: FAIL 363 of 365 TCs (MasterCard Credit itself: FAIL 34 of 839). The rules concerned:<br>• **`FIELD_78`** expects Prompt Code card type 020 (Credit) on every request (row 20)<br>• **`FIELD_105_13`** expects the CC (MasterCard / Visa) bucket on every Totals Request (row 22)<br>• **`COF_INDICATORS_MISSING`** expects the MasterCard MIT/CIT table (Table 056 sub-table 09) on credential-on-file requests (row 21)<br>• **`X_NEG_PREMISE`** checks the 'not supported' premise of negative tests against the credit card list (row 23)<br><br>**Review:** the AI review rejected the reviewed example of each rule (rows named above). The other findings of the same rules were not reviewed one by one; they stay listed in the easy-read sheet. This is a validator limitation, not proof that every listed request is correct.<br><br>**Action (framework owners):** make these rules network-aware before the next run. **Don't raise them as test-data defects** without checking the card family's own rules.

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** network-specific validation<br><br>**Step 1: Which rules?** The 4 validator rules in column 2. ⚠️<br><br>**Step 2: What was checked.** One reviewed example per rule, rejected with the evidence in its own row.<br><br>**Step 3: What is missing.** The other findings of those rules were not reviewed one by one.<br><br>**Step 4: Action.** Read the rows named in the description, then check the remaining TCs of a rule only if the rule is made network-aware.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r20"></a>20

</td>
<td align="left" valign="top">

**2 reviewed TCs**<br>TC-035598 → TD-TC-035598.step1.purchase.json, TD-TC-035598.step2.reversal.json (REJECTED `1e9d5572`)<br>TC-035586 → TD-TC-035586.json (REJECTED `fd2db37b`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (361):**<br>TC-035587 to TC-035597 (11 TCs)<br>TC-035599 to TC-035620 (22 TCs)<br>TC-035622 to TC-035656 (35 TCs)<br>TC-035658 to TC-035660 (3 TCs)<br>TC-035662 to TC-035665 (4 TCs)<br>TC-035667 to TC-035675 (9 TCs)<br>TC-035677 to TC-035687 (11 TCs)<br>TC-035689, TC-035690<br>TC-035693 to TC-035699 (7 TCs)<br>TC-035701 to TC-035704 (4 TCs)<br>TC-035706 to TC-035714 (9 TCs)<br>TC-035716 to TC-035726 (11 TCs)<br>TC-035728, TC-035729, TC-035732<br>TC-035734 to TC-035737 (4 TCs)<br>TC-035739 to TC-035747 (9 TCs)<br>TC-035749 to TC-035759 (11 TCs)<br>TC-035761, TC-035762, TC-035765<br>TC-035767 to TC-035770 (4 TCs)<br>TC-035772 to TC-035780 (9 TCs)<br>TC-035782 to TC-035792 (11 TCs)<br>TC-035794, TC-035795, TC-035798<br>TC-035800 to TC-035803 (4 TCs)<br>TC-035805 to TC-035826 (22 TCs)<br>TC-035830, TC-035831<br>TC-035833 to TC-035836 (4 TCs)<br>TC-035838 to TC-035846 (9 TCs)<br>TC-035848 to TC-035858 (11 TCs)<br>TC-035860, TC-035861<br>TC-035864 to TC-035871 (8 TCs)<br>TC-035873 to TC-035880 (8 TCs)<br>TC-035882 to TC-035889 (8 TCs)<br>TC-035891 to TC-035897 (7 TCs)<br>TC-035899 to TC-035905 (7 TCs)<br>TC-035907 to TC-035913 (7 TCs)<br>TC-035915 to TC-035921 (7 TCs)<br>TC-035923 to TC-035929 (7 TCs)<br>TC-035931 to TC-035933 (3 TCs)<br>TC-035935 to TC-035937 (3 TCs)<br>TC-035939, TC-035940, TC-035942, TC-035943, TC-035945, TC-035946<br>TC-035948, TC-035949, TC-035951, TC-035952, TC-035954, TC-035955<br>TC-035957 to TC-036000 (44 TCs)<br>TC-036005<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-09`, `D-11`

</td>
<td align="left" valign="top">

**The card type belongs to this card family; 020 Credit is not required.**<br><br>The validator expects Prompt Code card type 020 (Credit) on every request; Appendix E-2b lists the sent card type in the network's own card family (debit, EBT, fleet, proprietary, stored value, check, loyalty).<br><br>**Conclusion:** An Appendix E-2b financial card type of the EBT family (073 is listed as '073 EBT food stamps EBT'); not 020 Credit<br><br>**Specification check:**<br>
**compendium p.274** [AI review]: "073 EBT food stamps EBT" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=274>)<br><br>
**Recorded reviews:** `1e9d5572` · `fd2db37b`; **REJECTED** 2; confidence `high` 2<br>**Detailed report:** [technical sheet, AI review](<Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 2](<Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#d2>) · [technical sheet, Defect 6](<Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#d6>) · [easy-read card 3](<Transactive_EBT_(Texas)_EBT_Defect_Sheet_Easy_Read.md#p3>) · [easy-read card 6](<Transactive_EBT_(Texas)_EBT_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035598** (BR59_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-035598.step1.purchase.json`, `TD-TC-035598.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 -> PromptCode -> CardType`<br><br>**Step 2: What the test data sends / setup.** `0073 (card type 073)` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-035598.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a Transactive EBT (Texas) EBT test and Appendix E-2b lists 073 as a financial Prompt Code card type of the EBT family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** An Appendix E-2b financial card type of the EBT family (073 is listed as '073 EBT food stamps EBT'); not 020 Credit

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r21"></a>21

</td>
<td align="left" valign="top">

**2 reviewed TCs**<br>TC-035809 → TD-TC-035809.step1.purchase.json, TD-TC-035809.step2.reversal.json (REJECTED `8f4cb35f`)<br>TC-035798 → TD-TC-035798.json (REJECTED `72d5fd5d`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (35):**<br>TC-035800 to TC-035803 (4 TCs)<br>TC-035805 to TC-035808 (4 TCs)<br>TC-035810 to TC-035826 (17 TCs)<br>TC-035830<br>TC-035915 to TC-035921 (7 TCs)<br>TC-035951, TC-035952<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-09`, `D-11`

</td>
<td align="left" valign="top">

**The MasterCard MIT/CIT table is not required for this card brand.**<br><br>The credential-on-file requests already send Table 032/08 and Table 049/02; the only missing item the validator names is Table 056 sub-table 09, which ATL105 describes for the MasterCard card type.<br><br>**Conclusion:** No Table 056 sub-table 09 for a Transactive EBT (Texas) EBT card; the COF indicators 032/08 and 049/02 are sent<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.142** (printed 10-65) [AI review]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=142>)<br><br>
**Recorded reviews:** `8f4cb35f` · `72d5fd5d`; **REJECTED** 2; confidence `high` 2<br>**Detailed report:** [technical sheet, AI review](<Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 6](<Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#d6>) · [technical sheet, Defect 2](<Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#d2>) · [easy-read card 4](<Transactive_EBT_(Texas)_EBT_Defect_Sheet_Easy_Read.md#p4>) · [easy-read card 8](<Transactive_EBT_(Texas)_EBT_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035809** (BR59_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-035809.step1.purchase.json`, `TD-TC-035809.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 1 Segment 111 -> Table 056 sub-table 09`<br><br>**Step 2: What the test data sends / setup.** `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-035809.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a Transactive EBT (Texas) EBT test.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** No Table 056 sub-table 09 for a Transactive EBT (Texas) EBT card; the COF indicators 032/08 and 049/02 are sent

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r22"></a>22

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-035614 → TD-TC-035614.step1.purchase.json, TD-TC-035614.step2.totals.json (REJECTED `0af7e409`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (31):**<br>TC-035652, TC-035687, TC-035726, TC-035759, TC-035792, TC-035824<br>TC-035858, TC-035869, TC-035870, TC-035878, TC-035879, TC-035888<br>TC-035889, TC-035896, TC-035897, TC-035904, TC-035905, TC-035912<br>TC-035913, TC-035920, TC-035921, TC-035928, TC-035929, TC-035932<br>TC-035936, TC-035940, TC-035943, TC-035946, TC-035949, TC-035952<br>TC-035955<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-11`

</td>
<td align="left" valign="top">

**The totals card label matches this card family; the CC bucket does not apply.**<br><br>The validator expects the CC bucket of a MasterCard Credit card on every Totals Request; Section 9.2 lists the category that the reviewed label names (AO, TE, DS, DB, FL, PR, CK, EF).<br><br>**Conclusion:** 'EF' (Section 9.2 category of this flow), as sent<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.69** (printed 9-7) [AI review]: "EF Electronic benefits transfer—Food stamps" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=69>)<br><br>
**Recorded reviews:** `0af7e409`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 6](<Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#d6>) · [easy-read card 7](<Transactive_EBT_(Texas)_EBT_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035614** (BR59_TS1_TC32)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-035614.step1.purchase.json`, `TD-TC-035614.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 105 -> CardLabel`<br><br>**Step 2: What the test data sends / setup.** `'EF'` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-035614.step1.purchase.json, TD-TC-035614.step2.totals.json. The totals request (line 20) uses the 'EF' category and EBT food stamp transactions (card type 073), which Section 9.2 groups under 'EF'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** 'EF' (Section 9.2 category of this flow), as sent

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r23"></a>23

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-035696 → TD-TC-035696.json (REJECTED `9a00a311`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (1):**<br>TC-035995 → TD-TC-035995.json

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`C-02`

</td>
<td align="left" valign="top">

**The 'not supported' premise of the negative test is grounded for this card family.**<br><br>The validator checks the premise against the credit card list of Section 10.1.2; the card family's own list of supported transactions does not include the transaction under test.<br><br>**Conclusion:** Keep the negative test: Mail/Phone Reversal is not a supported EBT transaction<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.112** (printed 10-35) [AI review]: "The following transaction types are supported for EBT processing:" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=112>)<br><br>
**Recorded reviews:** `9a00a311`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 4](<Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#d4>) · [easy-read card 5](<Transactive_EBT_(Texas)_EBT_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035696** (BR59_TS3_TC32)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Transactive EBT (Texas) EBT card (transaction not supported) → declined<br>**File:** `TD-TC-035696.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Test objective (negative premise)`<br><br>**Step 2: What the test data sends / setup.** `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Transactive EBT (Texas) EBT card (transaction not suppo` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened TD-TC-035696.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of Transactive EBT (Texas) EBT: the EBT list of supported transactions does not include Mail/Phone Reversal, so the negative premise is grounded.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** Keep the negative test: Mail/Phone Reversal is not a supported EBT transaction

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r24"></a>24

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-035599 → TD-TC-035599.step1.purchase.json, TD-TC-035599.step2.reversal.json (REJECTED `706f942b`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (25):**<br>TC-035601 → TD-TC-035601.step1.purchase.json, TD-TC-035601.step2.timeout-reversal.json<br>TC-035636 → TD-TC-035636.step1.purchase.json, TD-TC-035636.step2.reversal.json<br>TC-035638 → TD-TC-035638.step1.purchase.json, TD-TC-035638.step2.timeout-reversal.json<br>TC-035672 → TD-TC-035672.step1.purchase.json, TD-TC-035672.step2.reversal.json<br>TC-035674 → TD-TC-035674.step1.purchase.json, TD-TC-035674.step2.timeout-reversal.json<br>TC-035711 → TD-TC-035711.step1.purchase.json, TD-TC-035711.step2.reversal.json<br>TC-035713 → TD-TC-035713.step1.purchase.json, TD-TC-035713.step2.timeout-reversal.json<br>TC-035744 → TD-TC-035744.step1.purchase.json, TD-TC-035744.step2.reversal.json<br>TC-035746 → TD-TC-035746.step1.purchase.json, TD-TC-035746.step2.timeout-reversal.json<br>TC-035777 → TD-TC-035777.step1.purchase.json, TD-TC-035777.step2.reversal.json<br>TC-035779 → TD-TC-035779.step1.purchase.json, TD-TC-035779.step2.timeout-reversal.json<br>TC-035810 → TD-TC-035810.step1.purchase.json, TD-TC-035810.step2.reversal.json<br>TC-035812 → TD-TC-035812.step1.purchase.json, TD-TC-035812.step2.timeout-reversal.json<br>TC-035843 → TD-TC-035843.step1.purchase.json, TD-TC-035843.step2.reversal.json<br>TC-035845 → TD-TC-035845.step1.purchase.json, TD-TC-035845.step2.timeout-reversal.json<br>TC-035866 → TD-TC-035866.step1.return.json, TD-TC-035866.step2.void-return.json<br>TC-035875 → TD-TC-035875.step1.return.json, TD-TC-035875.step2.void-return.json<br>TC-035885 → TD-TC-035885.step1.return.json, TD-TC-035885.step2.void-return.json<br>TC-035893 → TD-TC-035893.step1.return.json, TD-TC-035893.step2.void-return.json<br>TC-035901 → TD-TC-035901.step1.return.json, TD-TC-035901.step2.void-return.json<br>TC-035909 → TD-TC-035909.step1.return.json, TD-TC-035909.step2.void-return.json<br>TC-035917 → TD-TC-035917.step1.return.json, TD-TC-035917.step2.void-return.json<br>TC-035925 → TD-TC-035925.step1.return.json, TD-TC-035925.step2.void-return.json<br>TC-035997 → TD-TC-035997.json<br>TC-036004 → TD-TC-036004.json

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`C-07`

</td>
<td align="left" valign="top">

**The 'different terminal' is an environment value, not a test-data defect.**<br><br>The second terminal of a different-terminal test is generated; the recorded BA/dev decision classes it as an environment value assigned by BUYPASS. Where Segment 100 is deliberately omitted there is no terminal at all.<br><br>**Conclusion:** A second terminal assigned and set up by BUYPASS for execution<br><br>
**Recorded reviews:** `706f942b`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 7](<Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#d7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035599** (BR59_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-035599.step1.purchase.json`, `TD-TC-035599.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 -> TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1 JX41894821001)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened TD-TC-035599.step1.purchase.json, TD-TC-035599.step2.reversal.json and their sidecars. The different-terminal step deliberately uses a second generated Terminal Identifier (JX41894821002); the recorded BA/dev decision for C-07 classes this generated terminal as an environment value that BUYPASS assigns at execution, not a test-data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** A second terminal assigned and set up by BUYPASS for execution

</td>
</tr>
</tbody>
</table>
