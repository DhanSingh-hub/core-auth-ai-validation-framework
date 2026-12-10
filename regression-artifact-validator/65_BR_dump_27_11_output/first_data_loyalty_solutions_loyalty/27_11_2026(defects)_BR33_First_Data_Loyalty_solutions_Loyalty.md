# Run Set 27-11-2026: Defect Sheet (BR33 First Data Loyalty solutions Loyalty, ATL105 2026-4)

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

[`65_BR_dump_27_11\first_data_loyalty_solutions_loyalty\test_cases\test_cases.jsonl`](<../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl>) (234 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

[`65_BR_dump_27_11\first_data_loyalty_solutions_loyalty\test_data`](<../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data>) (391 files)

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

`atl105-full-generated-dca57bd4bb` (business requirement **BR33**, Loyalty card family; generator run `20261127T140204857886Z`, state `CANDIDATE`, dimension mapping `candidate`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

[First_Data_Loyalty_solutions_Loyalty_Defect_Demo_Sheet.md](<First_Data_Loyalty_solutions_Loyalty_Defect_Demo_Sheet.md>) (technical sheet) · [First_Data_Loyalty_solutions_Loyalty_Defect_Sheet_Easy_Read.md](<First_Data_Loyalty_solutions_Loyalty_Defect_Sheet_Easy_Read.md>) (easy-read sheet)

</td>
</tr>
<tr>
<td align="left" valign="top">

Validation

</td>
<td align="left" valign="top">

`atl105_kb.py validate-run`, run key `first_data_loyalty_solutions_loyalty:main:20261130-173725-08f3db`: BLOCKED 2 · FAIL 231 · REVIEW 1; AI review: 16 recorded results (CONFIRMED 6 · COMPLIANT 4 · NEEDS_SME 3 · REJECTED 3); `finalize` citation problems: 0

</td>
</tr>
</tbody>
</table>

**How to read the example test data:** a test-data file is the request message sent to BUYPASS. It is built from **segments** (numbered blocks such as **Segment 100** Standard Message, **Segment 111** Variable Information and **Segment 130** EMV chip data). **Segment 111** holds small **tables**. Each table has a **Table ID** (`VariableInformationIndicator`), a **Length** (`VariableInformationLength`) and the **Data** (`VariableInformation`). The test data of this BR uses **Segment 100** Standard Message, **Segment 105** Totals, **Segment 108** Loyalty Card, **Segment 111** Variable Information, **Segment 130** EMV Request. The **Prompt Code** is the transaction type (Appendix G) plus the card type (Appendix E-2b); a **Totals Request** is **Segment 105** with one bucket per **Card Label**.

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

1-5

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

6-9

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

10-12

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

13-21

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

22-24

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

**Coverage of the main report:** every section of [First_Data_Loyalty_solutions_Loyalty_Defect_Demo_Sheet.md](<First_Data_Loyalty_solutions_Loyalty_Defect_Demo_Sheet.md>) and every card of [First_Data_Loyalty_solutions_Loyalty_Defect_Sheet_Easy_Read.md](<First_Data_Loyalty_solutions_Loyalty_Defect_Sheet_Easy_Read.md>) has a row here.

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

§ Purpose and scope: readiness of the 234 TCs (147 `blocked_verification`, 87 `pending_sme`)

</td>
<td align="left" valign="top">

21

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

20

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 1: Table 029 Universal Unique Identifier is claimed by the test but not sent in the request (`C-10`; 1 TCs)

</td>
<td align="left" valign="top">

6

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 2: Other negative tests that break a second rule besides the one under test (`D-09`; 60 TCs)

</td>
<td align="left" valign="top">

4-5, 23

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 3: Totals Request does not match the transactions of the flow (`D-01`; 10 TCs)

</td>
<td align="left" valign="top">

2

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 4: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready (`I-01`; 104 TCs)

</td>
<td align="left" valign="top">

16

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 5: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) (`D-11`; 171 TCs)

</td>
<td align="left" valign="top">

3, 23

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 6: Test data does not meet a rule check written in its own test case (`D-07`; 106 TCs)

</td>
<td align="left" valign="top">

1

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 7: 'Different terminal' negative tests use a terminal BUYPASS does not know (`C-07`; 17 TCs)

</td>
<td align="left" valign="top">

24

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 8: Network token data (Segment 153) is synthesized, and its indicator and length need confirmation (`S-03, I-06`; 147 TCs)

</td>
<td align="left" valign="top">

15, 19

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 9: EMV chip data is generated, not captured from a card or simulator (`I-04`; 85 TCs)

</td>
<td align="left" valign="top">

17

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 10: Expected Response Code not stated for a step, or several codes accepted (`C-04`; 79 TCs)

</td>
<td align="left" valign="top">

13

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 11: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (`I-12`; 233 TCs)

</td>
<td align="left" valign="top">

20

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 12: Totals Request device versions are generated placeholders (`I-05`; 22 TCs)

</td>
<td align="left" valign="top">

18

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 13: Same request as another test case (difference only on the device / response side) (`C-08`; 6 TCs)

</td>
<td align="left" valign="top">

7

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 14: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (`Q-03`; 28 TCs)

</td>
<td align="left" valign="top">

8-9

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Not defects (shown so they are not raised again)

</td>
<td align="left" valign="top">

No defect row: 1 × Information, 2 × Intended violation of a negative test (correct) in the sheet's examples; validator groups `INFO` 39 TC findings, `N-01` 33 TC findings (N-01 = intended violation of a negative test, INFO = information, V-01 = rule not applicable)

</td>
</tr>
<tr>
<td align="left" valign="top">

§ AI review (Copilot): 16 recorded results

</td>
<td align="left" valign="top">

CONFIRMED 6 (rows 1-2, 6-7, 20); COMPLIANT 4 (no defect; listed in the technical sheet); NEEDS_SME 3 (rows 13-15); REJECTED 3 (rows 23-24)

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 1: Table 029 Universal Unique Identifier is claimed by the test but not sent in the request (`C-10`)

</td>
<td align="left" valign="top">

6

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 2: Totals Request does not match the transactions of the flow (`D-01`)

</td>
<td align="left" valign="top">

2

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 3: Test data does not meet a rule check written in its own test case (`D-07`)

</td>
<td align="left" valign="top">

1

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 4: The file is not a Financial Transaction Request (Other negative tests that break a second rule besides the one under test) (`D-09`)

</td>
<td align="left" valign="top">

4

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 5: Test data does not meet the test case's own rule check LEG-ENTRY-MODE (Other negative tests that break a second rule besides the one under test) (`D-09`)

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

23

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 7: The file is not a Financial Transaction Request (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

3

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 8: Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

23

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 9: Same request as another test case (difference only on the device / response side) (`C-08`)

</td>
<td align="left" valign="top">

7

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 10: Expected Response Code not stated for a step, or several codes accepted (`C-04`)

</td>
<td align="left" valign="top">

13

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 11: The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context) (`Q-03`)

</td>
<td align="left" valign="top">

8

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 12: The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context) (`Q-04`)

</td>
<td align="left" valign="top">

9

</td>
</tr>
<tr>
<td align="left" valign="top">

Generator coverage report (`test_cases\coverage_report.json`)

</td>
<td align="left" valign="top">

10-12

</td>
</tr>
<tr>
<td align="left" valign="top">

Scenario mapping and SME questions (`requirements_scenarios\`)

</td>
<td align="left" valign="top">

21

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

**106 TCs**<br>TC-025960, TC-025961, TC-025976, TC-025979, TC-025980<br>TC-025983 to TC-025990 (8 TCs)<br>TC-025993 to TC-025999 (7 TCs)<br>TC-026014, TC-026017, TC-026018<br>TC-026021 to TC-026028 (8 TCs)<br>TC-026031, TC-026046, TC-026049, TC-026050<br>TC-026053 to TC-026060 (8 TCs)<br>TC-026063, TC-026078, TC-026081, TC-026082<br>TC-026085 to TC-026092 (8 TCs)<br>TC-026095, TC-026110, TC-026112, TC-026113<br>TC-026116 to TC-026122 (7 TCs)<br>TC-026126, TC-026127, TC-026142, TC-026145, TC-026146<br>TC-026149 to TC-026156 (8 TCs)<br>TC-026159, TC-026160, TC-026162, TC-026163, TC-026165, TC-026166<br>TC-026168, TC-026169, TC-026171, TC-026172, TC-026174, TC-026175<br>TC-026179 to TC-026183 (5 TCs)<br>TC-026190, TC-026192, TC-026194, TC-026196, TC-026198<br>TC-026202 to TC-026206 (5 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(The test data contradicts the test case's own rule check)<br>`D-07`

</td>
<td align="left" valign="top">

**The test data contradicts the test case's own rule check.**<br><br>The test case asserts 'Appendix J PAN Entry Mode (Table 005 positions 1-2, p.638; follow-on 90 → 02)' (table_slice_in, expect hold), but in the test data: Table 005 is not sent.<br><br>**Why (AI review):** Opened TD-TC-025960.step1.purchase.json, TD-TC-025960.step2.reversal.json: no step carries Table 005, while the test case's own rule check asserts its PAN entry mode. The test artifacts contradict each other.<br><br>**Review:** ❌ confirmed by the AI review on TC-025960 (result `9d8ff68b`, high confidence); the other 105 listed TCs carry the same validator finding and were not reviewed one by one.<br><br>**Fix:** Table 005 sent as the test case's own rule check asserts, or the rule check removed<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548)<br>
**Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=228)<br><br>
**Detailed report:** [easy-read card 3](<First_Data_Loyalty_solutions_Loyalty_Defect_Sheet_Easy_Read.md#p3>) · [technical sheet, Defect 6](<First_Data_Loyalty_solutions_Loyalty_Defect_Demo_Sheet.md#d6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025960** (BR33_TS3_TC1)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-025960.step1.purchase.json`, `TD-TC-025960.step2.reversal.json`, status `blocked_verification`<br><br>**Step 1 file: `TD-TC-025960.step1.purchase.json`**<br>`Loyalty Card Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 108). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `040`<br>• **Account Number** = **`5560943194688547`**<br>• **Card Discretionary Block Data** = **`31031019593388021110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Loyalty Card Data Segment (Segment 108)**, Length **`120`**<br>• **Loyalty Program ID** = **`076690`**<br>• **Pointsto Redeem** = **`963947`**<br>• **Coupon ID** = **`5220312399542668281`**<br>• **Coupon Amount** = **`54185511`**<br>• **Payment Tender Type** = **`VS`**<br>• **Loyalty Track2Data** = **`25053942068204728356593852548325402785`**<br>• **Loyalty Information Version** = **`1`**<br>• **Unit of Work** = **`3384975883098741951`**<br><br>**Step 2 file: `TD-TC-025960.step2.reversal.json`**<br>`Loyalty Card Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 108). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `040`<br>• **Account Number** = **`5560943194688547`**<br>• **Card Discretionary Block Data** = **`3103`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`QUF388`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Loyalty Card Data Segment (Segment 108)**, Length **`120`**<br>• **Loyalty Program ID** = **`659366`**<br>• **Pointsto Redeem** = **`404116`**<br>• **Coupon ID** = **`9893826249214870770`**<br>• **Coupon Amount** = **`11037145`**<br>• **Payment Tender Type** = **`VS`**<br>• **Loyalty Track2Data** = **`19375874138676354238218895019277009243`**<br>• **Loyalty Information Version** = **`1`**<br>• **Unit of Work** = **`5842202255131075654`**<br><br>**What is wrong.** The test case asserts 'Appendix J PAN Entry Mode (Table 005 positions 1-2, p.638; follow-on 90 → 02)' (table_slice_in, expect hold), but in the test data: Table 005 is not sent. ❌<br>• **Actual** = `rule_checks LEG-ENTRY-MODE (step 1)` = `null` ❌<br>• **Expected** = Correct the test data (or the rule check) so that the assertion holds.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 70](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70)) → `rule_checks LEG-ENTRY-MODE (step 1)`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r2"></a>2

</td>
<td align="left" valign="top">

**10 TCs**<br>TC-025915 → TD-TC-025915.step1.purchase.json, TD-TC-025915.step2.reversal.json, TD-TC-025915.step3.totals.json<br>TC-025916 → TD-TC-025916.step1.purchase.json, TD-TC-025916.step2.totals.json<br>TC-025952 → TD-TC-025952.step1.purchase.json, TD-TC-025952.step2.reversal.json, TD-TC-025952.step3.totals.json<br>TC-025953 → TD-TC-025953.step1.purchase.json, TD-TC-025953.step2.totals.json<br>TC-025986 → TD-TC-025986.step1.purchase.json, TD-TC-025986.step2.reversal.json, TD-TC-025986.step3.totals.json<br>TC-026024 → TD-TC-026024.step1.purchase.json, TD-TC-026024.step2.reversal.json, TD-TC-026024.step3.totals.json<br>TC-026056 → TD-TC-026056.step1.purchase.json, TD-TC-026056.step2.reversal.json, TD-TC-026056.step3.totals.json<br>TC-026088 → TD-TC-026088.step1.purchase.json, TD-TC-026088.step2.reversal.json, TD-TC-026088.step3.totals.json<br>TC-026119 → TD-TC-026119.step1.purchase.json, TD-TC-026119.step2.reversal.json, TD-TC-026119.step3.totals.json<br>TC-026152 → TD-TC-026152.step1.purchase.json, TD-TC-026152.step2.reversal.json, TD-TC-026152.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(The final totals do not add up the approved transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**The final totals do not add up the approved transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $15.00: count +1, amount +$15.00; step 2 reversal $15.00: count -1, amount -$15.00. The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000.<br><br>**Why (AI review):** Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 0 purchase 1500; step2 type 8 reversal 1500): the expected card bucket is bucket not sent, grand total 00000000, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation.<br><br>**Review:** ❌ confirmed by the AI review on TC-025915 (result `3ea3d770`, high confidence); the other 9 listed TCs carry the same validator finding and were not reviewed one by one.<br><br>**Fix:** bucket not sent, grand total 00000000 for this flow<br><br>**Specification check:**<br>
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
**Detailed report:** [easy-read card 2](<First_Data_Loyalty_solutions_Loyalty_Defect_Sheet_Easy_Read.md#p2>) · [technical sheet, Defect 3](<First_Data_Loyalty_solutions_Loyalty_Defect_Demo_Sheet.md#d3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025915** (BR33_TS1_TC30)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-025915.step1.purchase.json`, `TD-TC-025915.step2.reversal.json`, `TD-TC-025915.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-025915.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `040`<br>• **Account Number** = **`5560849898377990`**<br>• **Card Discretionary Block Data** = **`30042010917726595710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-025915.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `040`<br>• **Account Number** = **`5560849898377990`**<br>• **Card Discretionary Block Data** = **`3004`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`Z5WEY8`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-025915.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Card Label** = **`CC  `**<br>• **Card Type Total Count** = **`00001`** ❌<br>• **Card Type Total Amount** = **`00000000`**<br>• **Grand Total** = **`00000000`**<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $15.00: count +1, amount +$15.00; step 2 reversal $15.00: count -1, amount -$15.00. The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Leave out the CC bucket and send Grand Total 00000000<br><br>**Check by hand:** step 3, [TD-TC-025915.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step3.totals.json#L5) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r3"></a>3

</td>
<td align="left" valign="top">

**106 TCs**<br>TC-025960, TC-025961, TC-025976, TC-025979, TC-025980<br>TC-025983 to TC-025990 (8 TCs)<br>TC-025993 to TC-025999 (7 TCs)<br>TC-026014, TC-026017, TC-026018<br>TC-026021 to TC-026028 (8 TCs)<br>TC-026031, TC-026046, TC-026049, TC-026050<br>TC-026053 to TC-026060 (8 TCs)<br>TC-026063, TC-026078, TC-026081, TC-026082<br>TC-026085 to TC-026092 (8 TCs)<br>TC-026095, TC-026110, TC-026112, TC-026113<br>TC-026116 to TC-026122 (7 TCs)<br>TC-026126, TC-026127, TC-026142, TC-026145, TC-026146<br>TC-026149 to TC-026156 (8 TCs)<br>TC-026159, TC-026160, TC-026162, TC-026163, TC-026165, TC-026166<br>TC-026168, TC-026169, TC-026171, TC-026172, TC-026174, TC-026175<br>TC-026179 to TC-026183 (5 TCs)<br>TC-026190, TC-026192, TC-026194, TC-026196, TC-026198<br>TC-026202 to TC-026206 (5 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The checker expects a Financial Transaction Request, but the file is another request type)<br>`D-11`

</td>
<td align="left" valign="top">

**The checker expects a Financial Transaction Request, but the file is another request type.**<br><br>**What the checker reports:** The test data root must be 'Financial Transaction Request' or 'EMV Financial Transaction Request'.<br><br>**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Regenerate the test data file.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.164** (printed 11-4), Section 11.1 Financial Transactions (Data Section No. 1): "All Financial Transaction Requests contain Element Nos. 55 and 63." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=164)<br><br>
**Detailed report:** [easy-read card 7](<First_Data_Loyalty_solutions_Loyalty_Defect_Sheet_Easy_Read.md#p7>) · [technical sheet, Defect 5](<First_Data_Loyalty_solutions_Loyalty_Defect_Demo_Sheet.md#d5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025960** (BR33_TS3_TC1)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-025960.step1.purchase.json`, `TD-TC-025960.step2.reversal.json`, status `blocked_verification`<br><br>**Step 1 file: `TD-TC-025960.step1.purchase.json`**<br>`Loyalty Card Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 108). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `040`<br>• **Account Number** = **`5560943194688547`**<br>• **Card Discretionary Block Data** = **`31031019593388021110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Loyalty Card Data Segment (Segment 108)**, Length **`120`**<br>• **Loyalty Program ID** = **`076690`**<br>• **Pointsto Redeem** = **`963947`**<br>• **Coupon ID** = **`5220312399542668281`**<br>• **Coupon Amount** = **`54185511`**<br>• **Payment Tender Type** = **`VS`**<br>• **Loyalty Track2Data** = **`25053942068204728356593852548325402785`**<br>• **Loyalty Information Version** = **`1`**<br>• **Unit of Work** = **`3384975883098741951`**<br><br>**Step 2 file: `TD-TC-025960.step2.reversal.json`**<br>`Loyalty Card Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 108). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `040`<br>• **Account Number** = **`5560943194688547`**<br>• **Card Discretionary Block Data** = **`3103`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`QUF388`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Loyalty Card Data Segment (Segment 108)**, Length **`120`**<br>• **Loyalty Program ID** = **`659366`**<br>• **Pointsto Redeem** = **`404116`**<br>• **Coupon ID** = **`9893826249214870770`**<br>• **Coupon Amount** = **`11037145`**<br>• **Payment Tender Type** = **`VS`**<br>• **Loyalty Track2Data** = **`19375874138676354238218895019277009243`**<br>• **Loyalty Information Version** = **`1`**<br>• **Unit of Work** = **`5842202255131075654`**<br><br>**What the checker reports.** The test data root must be 'Financial Transaction Request' or 'EMV Financial Transaction Request'. ⚠️<br>• **Actual** = `Loyalty Card Transaction Request` ⚠️<br>• **Expected** = Regenerate the test data file.<br><br>**Check by hand:** TD-TC-025960.step1.purchase.json

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r4"></a>4

</td>
<td align="left" valign="top">

**41 TCs**<br>TC-025972 to TC-025975 (4 TCs)<br>TC-025981, TC-025982<br>TC-026010 to TC-026013 (4 TCs)<br>TC-026019, TC-026020<br>TC-026042 to TC-026045 (4 TCs)<br>TC-026051, TC-026052<br>TC-026074 to TC-026077 (4 TCs)<br>TC-026083, TC-026084<br>TC-026106 to TC-026109 (4 TCs)<br>TC-026114, TC-026115<br>TC-026138 to TC-026141 (4 TCs)<br>TC-026147, TC-026148, TC-026191, TC-026193, TC-026195, TC-026197<br>TC-026199<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The checker expects a Financial Transaction Request in a negative test, but the file is another request type)<br>`D-09`

</td>
<td align="left" valign="top">

**The checker expects a Financial Transaction Request in a negative test, but the file is another request type.**<br><br>**What the checker reports:** The test data root must be 'Financial Transaction Request' or 'EMV Financial Transaction Request'.<br><br>**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Regenerate the test data file.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.164** (printed 11-4), Section 11.1 Financial Transactions (Data Section No. 1): "All Financial Transaction Requests contain Element Nos. 55 and 63." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=164)<br><br>
**Detailed report:** [easy-read card 4](<First_Data_Loyalty_solutions_Loyalty_Defect_Sheet_Easy_Read.md#p4>) · [technical sheet, Defect 2](<First_Data_Loyalty_solutions_Loyalty_Defect_Demo_Sheet.md#d2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025972** (BR33_TS3_TC3)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-025972.step1.purchase.json`, `TD-TC-025972.step2.reversal.json`, status `blocked_verification`<br><br>**Step 1 file: `TD-TC-025972.step1.purchase.json`**<br>`Loyalty Card Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 108). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `040`<br>• **Account Number** = **`5561608126061068`**<br>• **Card Discretionary Block Data** = **`28041011454271708010`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Loyalty Card Data Segment (Segment 108)**, Length **`120`**<br>• **Loyalty Program ID** = **`697179`**<br>• **Pointsto Redeem** = **`423575`**<br>• **Coupon ID** = **`7244105998041045798`**<br>• **Coupon Amount** = **`72264468`**<br>• **Payment Tender Type** = **`VS`**<br>• **Loyalty Track2Data** = **`81841433859825561229438965383711143639`**<br>• **Loyalty Information Version** = **`1`**<br>• **Unit of Work** = **`7415175003305447919`**<br><br>**Step 2 file: `TD-TC-025972.step2.reversal.json`**<br>`Loyalty Card Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 108). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `040`<br>• **Account Number** = **`5561608126061068`**<br>• **Card Discretionary Block Data** = **`2804`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`N95U96`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Loyalty Card Data Segment (Segment 108)**, Length **`120`**<br>• **Loyalty Program ID** = **`820788`**<br>• **Pointsto Redeem** = **`031732`**<br>• **Coupon ID** = **`5182411478797203625`**<br>• **Coupon Amount** = **`67928256`**<br>• **Payment Tender Type** = **`VS`**<br>• **Loyalty Track2Data** = **`75407556969287018416743155861645923239`**<br>• **Loyalty Information Version** = **`1`**<br>• **Unit of Work** = **`4467392963301093625`**<br><br>**What the checker reports.** The test data root must be 'Financial Transaction Request' or 'EMV Financial Transaction Request'. ⚠️<br>• **Actual** = `Loyalty Card Transaction Request` ⚠️<br>• **Expected** = Regenerate the test data file.<br><br>**Check by hand:** TD-TC-025972.step1.purchase.json

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r5"></a>5

</td>
<td align="left" valign="top">

**24 TCs**<br>TC-025972 → TD-TC-025972.step1.purchase.json, TD-TC-025972.step2.reversal.json<br>TC-025973 → TD-TC-025973.step1.purchase.json, TD-TC-025973.step2.reversal.json<br>TC-025974 → TD-TC-025974.step1.purchase.json, TD-TC-025974.step2.timeout-reversal.json<br>TC-025975 → TD-TC-025975.step1.purchase.json, TD-TC-025975.step2.timeout-reversal.json<br>TC-026010 → TD-TC-026010.step1.purchase.json, TD-TC-026010.step2.reversal.json<br>TC-026011 → TD-TC-026011.step1.purchase.json, TD-TC-026011.step2.reversal.json<br>TC-026012 → TD-TC-026012.step1.purchase.json, TD-TC-026012.step2.timeout-reversal.json<br>TC-026013 → TD-TC-026013.step1.purchase.json, TD-TC-026013.step2.timeout-reversal.json<br>TC-026042 → TD-TC-026042.step1.purchase.json, TD-TC-026042.step2.reversal.json<br>TC-026043 → TD-TC-026043.step1.purchase.json, TD-TC-026043.step2.reversal.json<br>TC-026044 → TD-TC-026044.step1.purchase.json, TD-TC-026044.step2.timeout-reversal.json<br>TC-026045 → TD-TC-026045.step1.purchase.json, TD-TC-026045.step2.timeout-reversal.json<br>TC-026074 → TD-TC-026074.step1.purchase.json, TD-TC-026074.step2.reversal.json<br>TC-026075 → TD-TC-026075.step1.purchase.json, TD-TC-026075.step2.reversal.json<br>TC-026076 → TD-TC-026076.step1.purchase.json, TD-TC-026076.step2.timeout-reversal.json<br>TC-026077 → TD-TC-026077.step1.purchase.json, TD-TC-026077.step2.timeout-reversal.json<br>TC-026106 → TD-TC-026106.step1.purchase.json, TD-TC-026106.step2.reversal.json<br>TC-026107 → TD-TC-026107.step1.purchase.json, TD-TC-026107.step2.reversal.json<br>TC-026108 → TD-TC-026108.step1.purchase.json, TD-TC-026108.step2.timeout-reversal.json<br>TC-026109 → TD-TC-026109.step1.purchase.json, TD-TC-026109.step2.timeout-reversal.json<br>TC-026138 → TD-TC-026138.step1.purchase.json, TD-TC-026138.step2.reversal.json<br>TC-026139 → TD-TC-026139.step1.purchase.json, TD-TC-026139.step2.reversal.json<br>TC-026140 → TD-TC-026140.step1.purchase.json, TD-TC-026140.step2.timeout-reversal.json<br>TC-026141 → TD-TC-026141.step1.purchase.json, TD-TC-026141.step2.timeout-reversal.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(A negative test also breaks its own entry-mode rule check)<br>`D-09`

</td>
<td align="left" valign="top">

**A negative test also breaks its own entry-mode rule check.**<br><br>**What the checker reports:** The test case asserts 'Appendix J PAN Entry Mode (Table 005 positions 1-2, p.638; follow-on 90 → 02)' (table_slice_in, expect hold), but in the test data: Table 005 is not sent.<br><br>**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Correct the test data (or the rule check) so that the assertion holds.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548)<br>
**Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=228)<br><br>
**Detailed report:** [easy-read card 5](<First_Data_Loyalty_solutions_Loyalty_Defect_Sheet_Easy_Read.md#p5>) · [technical sheet, Defect 2](<First_Data_Loyalty_solutions_Loyalty_Defect_Demo_Sheet.md#d2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025972** (BR33_TS3_TC3)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-025972.step1.purchase.json`, `TD-TC-025972.step2.reversal.json`, status `blocked_verification`<br><br>**Step 1 file: `TD-TC-025972.step1.purchase.json`**<br>`Loyalty Card Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 108). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `040`<br>• **Account Number** = **`5561608126061068`**<br>• **Card Discretionary Block Data** = **`28041011454271708010`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Loyalty Card Data Segment (Segment 108)**, Length **`120`**<br>• **Loyalty Program ID** = **`697179`**<br>• **Pointsto Redeem** = **`423575`**<br>• **Coupon ID** = **`7244105998041045798`**<br>• **Coupon Amount** = **`72264468`**<br>• **Payment Tender Type** = **`VS`**<br>• **Loyalty Track2Data** = **`81841433859825561229438965383711143639`**<br>• **Loyalty Information Version** = **`1`**<br>• **Unit of Work** = **`7415175003305447919`**<br><br>**Step 2 file: `TD-TC-025972.step2.reversal.json`**<br>`Loyalty Card Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 108). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `040`<br>• **Account Number** = **`5561608126061068`**<br>• **Card Discretionary Block Data** = **`2804`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`N95U96`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Loyalty Card Data Segment (Segment 108)**, Length **`120`**<br>• **Loyalty Program ID** = **`820788`**<br>• **Pointsto Redeem** = **`031732`**<br>• **Coupon ID** = **`5182411478797203625`**<br>• **Coupon Amount** = **`67928256`**<br>• **Payment Tender Type** = **`VS`**<br>• **Loyalty Track2Data** = **`75407556969287018416743155861645923239`**<br>• **Loyalty Information Version** = **`1`**<br>• **Unit of Work** = **`4467392963301093625`**<br><br>**What the checker reports.** The test case asserts 'Appendix J PAN Entry Mode (Table 005 positions 1-2, p.638; follow-on 90 → 02)' (table_slice_in, expect hold), but in the test data: Table 005 is not sent. ⚠️<br>• **Actual** = `rule_checks LEG-ENTRY-MODE (step 1)` = `null` ⚠️<br>• **Expected** = Correct the test data (or the rule check) so that the assertion holds.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 72](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L72)) → `rule_checks LEG-ENTRY-MODE (step 1)`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r6"></a>6

</td>
<td align="left" valign="top">

**1 TC**<br>TC-025960 → TD-TC-025960.step1.purchase.json, TD-TC-025960.step2.reversal.json

</td>
<td align="left" valign="top">

**Test design / labelling defect**<br>(The test claims Table 029 but its requests do not send it)<br>`C-10`

</td>
<td align="left" valign="top">

**The test claims Table 029 but its requests do not send it.**<br><br>The objective "Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier" says the request carries Table 029 Universal Unique Identifier, but the test data does not contain it and the test case names no missing input (status `blocked_verification`). An approval would only prove that the request without Table 029 Universal Unique Identifier is approved - not that Table 029 Universal Unique Identifier is handled.<br><br>**Why (AI review):** Opened TD-TC-025960.step1.purchase.json, TD-TC-025960.step2.reversal.json and their sidecars. The objective says the flow sends Table 029, but no step carries it and the test case names no missing input, so an approval would not prove the claimed behaviour.<br><br>**Review:** ❌ confirmed by the AI review on TC-025960 (result `e805f88a`, high confidence).<br><br>**Fix:** Send Table 029 where the objective claims it, or correct the objective<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.415** (printed 13-82), Element 111 Variable Information Indicator (Chapter 13): "Fixed length of 3 alphanumeric characters" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=415)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)<br>
**ATL105 2026-3, PDF p.560** (printed Appendix I-18): definition of Table 029 Universal Unique Identifier (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=560)<br>
**Compendium p.232**: Table 029 Universal Unique Identifier, the table in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=232)<br><br>
**Detailed report:** [easy-read card 1](<First_Data_Loyalty_solutions_Loyalty_Defect_Sheet_Easy_Read.md#p1>) · [technical sheet, Defect 1](<First_Data_Loyalty_solutions_Loyalty_Defect_Demo_Sheet.md#d1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025960** (BR33_TS3_TC1)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-025960.step1.purchase.json`, `TD-TC-025960.step2.reversal.json`, status `blocked_verification`<br><br>**Step 1 file: `TD-TC-025960.step1.purchase.json`**<br>`Loyalty Card Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 108). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `040`<br>• **Account Number** = **`5560943194688547`**<br>• **Card Discretionary Block Data** = **`31031019593388021110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Loyalty Card Data Segment (Segment 108)**, Length **`120`**<br>• **Loyalty Program ID** = **`076690`**<br>• **Pointsto Redeem** = **`963947`**<br>• **Coupon ID** = **`5220312399542668281`**<br>• **Coupon Amount** = **`54185511`**<br>• **Payment Tender Type** = **`VS`**<br>• **Loyalty Track2Data** = **`25053942068204728356593852548325402785`**<br>• **Loyalty Information Version** = **`1`**<br>• **Unit of Work** = **`3384975883098741951`**<br><br>**Step 2 file: `TD-TC-025960.step2.reversal.json`**<br>`Loyalty Card Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 108). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `040`<br>• **Account Number** = **`5560943194688547`**<br>• **Card Discretionary Block Data** = **`3103`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`QUF388`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Loyalty Card Data Segment (Segment 108)**, Length **`120`**<br>• **Loyalty Program ID** = **`659366`**<br>• **Pointsto Redeem** = **`404116`**<br>• **Coupon ID** = **`9893826249214870770`**<br>• **Coupon Amount** = **`11037145`**<br>• **Payment Tender Type** = **`VS`**<br>• **Loyalty Track2Data** = **`19375874138676354238218895019277009243`**<br>• **Loyalty Information Version** = **`1`**<br>• **Unit of Work** = **`5842202255131075654`**<br><br>**What is wrong.** The objective "Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier" says the request carries Table 029 Universal Unique Identifier, but the test data does not contain it and the test case names no missing input (status `blocked_verification`). An approval would only prove that the request without Table 029 Universal Unique Identifier is approved - not that Table 029 Universal Unique Identifier is handled. ❌<br>• **Actual** = `Segment 111 tables sent: ` ❌<br>• **Expected** = Add Table 029 to Segment 111 with the data its Appendix I layout requires and recalculate the Segment 111 length - or keep the test out of 'ready' with the missing data named as an open item.<br><br>**Check by hand:** step 1, [TD-TC-025960.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step1.purchase.json) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r7"></a>7

</td>
<td align="left" valign="top">

**1 TC**<br>TC-025976 → TD-TC-025976.json

</td>
<td align="left" valign="top">

**Test design / labelling defect**<br>(Two tests send the same request but expect different response codes)<br>`C-08`

</td>
<td align="left" valign="top">

**Two tests send the same request but expect different response codes.**<br><br>Apart from the Sequence Number the message is identical to TC-025961 (all segments compared). TC-025961 expects 0; this test expects 4. What makes the two tests different is not in the message sent to BUYPASS.<br><br>**Why (AI review):** Opened both definitions, requests and sidecars. 'alty MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved' and 'ty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved' send the same message apart from the Sequence Number, yet expect Response Code 4 and 0; the condition that should make them differ is not in the request.<br><br>**Review:** ❌ confirmed by the AI review on TC-025976 (result `0c407f7a`, high confidence).<br><br>**Fix:** The request of TC-025976 must carry the condition it tests, or the two tests must not expect different results<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [easy-read card 9](<First_Data_Loyalty_solutions_Loyalty_Defect_Sheet_Easy_Read.md#p9>) · [technical sheet, Defect 13](<First_Data_Loyalty_solutions_Loyalty_Defect_Demo_Sheet.md#d13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025976** (BR33_TS3_TC7)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved"*<br>**Goal:** Decision table: Purchase/Capture with avs = true<br>**File:** `TD-TC-025976.json`, status `blocked_verification`<br><br>**Step 1: Message type.** `Loyalty Card Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 108). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `040`<br>• **Account Number** = **`5569741381310276`**<br>• **Card Discretionary Block Data** = **`32071012796528502410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 108 (Loyalty Card), Length `120`.**<br>• **Loyalty Program ID** = **`952249`**<br>• **Pointsto Redeem** = **`280778`**<br>• **Coupon ID** = **`1953227481757723232`**<br>• **Coupon Amount** = **`94214483`**<br>• **Payment Tender Type** = **`VS`**<br>• **Loyalty Track2Data** = **`13942483966465884607167639622614494851`**<br>• **Loyalty Information Version** = **`1`**<br>• **Unit of Work** = **`8118602509591055728`**<br><br>**What is wrong.** Apart from the Sequence Number the message is identical to TC-025961 (all segments compared). TC-025961 expects 0; this test expects 4. What makes the two tests different is not in the message sent to BUYPASS. ❌<br>• **Actual** = `expected 4 vs 0` ❌<br>• **Expected** = Check the difference on the device / in the response; optionally use another card.<br><br>**Check by hand:** TD-TC-025976.json vs TD-TC-025961.json

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r8"></a>8

</td>
<td align="left" valign="top">

**27 TCs**<br>TC-025890 → TD-TC-025890.json<br>TC-025896 → TD-TC-025896.json<br>TC-025897 → TD-TC-025897.json<br>TC-025905 → TD-TC-025905.json<br>TC-025926 → TD-TC-025926.json<br>TC-025932 → TD-TC-025932.json<br>TC-025933 → TD-TC-025933.json<br>TC-025941 → TD-TC-025941.json<br>TC-025961 → TD-TC-025961.json<br>TC-025976 → TD-TC-025976.json<br>TC-025999 → TD-TC-025999.json<br>TC-026014 → TD-TC-026014.json<br>TC-026031 → TD-TC-026031.json<br>TC-026046 → TD-TC-026046.json<br>TC-026063 → TD-TC-026063.json<br>TC-026078 → TD-TC-026078.json<br>TC-026095 → TD-TC-026095.json<br>TC-026110 → TD-TC-026110.json<br>TC-026127 → TD-TC-026127.json<br>TC-026142 → TD-TC-026142.json<br>TC-026207 → TD-TC-026207.json<br>TC-026208 → TD-TC-026208.json<br>TC-026209 → TD-TC-026209.json<br>TC-026210 → TD-TC-026210.json<br>TC-026212 → TD-TC-026212.json<br>TC-026213 → TD-TC-026213.json<br>TC-026215 → TD-TC-026215.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 quote cited in the test case is not word for word on its page)<br>`Q-03`

</td>
<td align="left" valign="top">

**The ATL105 quote cited in the test case is not word for word on its page.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [easy-read card 11](<First_Data_Loyalty_solutions_Loyalty_Defect_Sheet_Easy_Read.md#p11>) · [technical sheet, Defect 14](<First_Data_Loyalty_solutions_Loyalty_Defect_Demo_Sheet.md#d14>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025890** (BR33_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-025890.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `040`<br>• **Account Number** = **`5533294894393242`**<br>• **Card Discretionary Block Data** = **`29022013975403846910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What the checker reports.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L2)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r9"></a>9

</td>
<td align="left" valign="top">

**1 TC**<br>TC-026216 → TD-TC-026216.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 rule exists, but the cited page does not state it)<br>`Q-04`

</td>
<td align="left" valign="top">

**The ATL105 rule exists, but the cited page does not state it.**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.96 (printed 10-17) does not say so.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203)<br><br>
**Detailed report:** [easy-read card 12](<First_Data_Loyalty_solutions_Loyalty_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026216** (BR33_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-026216.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `040`<br>• **Account Number** = **`5533043263220811`**<br>• **Card Discretionary Block Data** = **`28042014651363857110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**What the checker reports.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 234](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L234)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r10"></a>10

</td>
<td align="left" valign="top">

**No TC exists** for these codes<br>Source: `first_data_loyalty_solutions_loyalty\test_cases\coverage_report.json` →<br>• `dimension_codes.transaction_type.missing` = `4`<br>• `dimension_codes.entry_mode.missing` = `01`, `02`, `10`, `79`, `80`, `82`, `86`, `90`, `91`, `95`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(spec values never tested)

</td>
<td align="left" valign="top">

**Transaction type `4` and POS entry modes `01`, `02`, `10`, `79`, `80`, `82`, `86`, `90`, `91`, `95` are expected but never used by a positive test case.**<br><br>The generator's own coverage report lists, per dimension, the codes it **expects** for this BR and the codes that appear **in a positive** test:<br>• **Transaction types** (Appendix G, compendium p.276): expects 3, positive tests use 2; missing: **`4`** = *Customer-activated Purchase/Capture Customer-activated purchase completion*<br>• **POS entry modes** (Appendix J, compendium p.280): expects 12, positive tests use 2; missing: **`01`** = *Manual/keyed*; **`02`** = *Magnetic stripe read with partial track data sent to the host*; **`10`** = *Credential on file*; **`79`** = *Contact and Contactless chip fallback to manual*; **`80`** = *Chip card capable – unaltered track data read (contact EMV fallback to swiped)*; **`82`** = *Contactless mobile commerce device*; **`86`** = *Dual interface contactless chip to contact chip*; **`90`** = *Magnetic stripe read with full track data sent to the host*; **`91`** = *Full contactless magnetic stripe read with track data sent to the host*; **`95`** = *ICC read – CVV data unreliable*<br><br>**Effect:** if the host mishandles these values, no positive test of this BR would catch it.<br><br>**Fix:** add at least one happy-path TC per missing code, or record an SME decision that the code is out of scope for this BR.

</td>
<td align="left" valign="top">

**Reference test case:** **TC-025889** (BR33_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Why this one:** it is the BR's first happy path; a test for a missing code would be this message with only that code changed.<br>**File:** `TD-TC-025889.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `040`<br>• **Account Number** = **`5533294894393242`**<br>• **Card Discretionary Block Data** = **`29022013975403846910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is missing.** no positive TC uses transaction types `4` (coverage report `in_a_positive` = `0`, `V`); no positive TC uses POS entry modes `01`, `02`, `10`, `79`, `80`, `82`, `86`, `90`, `91`, `95` (coverage report `in_a_positive` = `05`, `07`) ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r11"></a>11

</td>
<td align="left" valign="top">

**36 scenarios with no test cases** (no TD files exist)<br>• 12 × `@SUPERMARKET-ATTENDED`<br>• 12 × `@MAIL_ORDER-ATTENDED`<br>• 12 × `@UTILITIES-ATTENDED`<br>Source: `first_data_loyalty_solutions_loyalty\test_cases\coverage_report.json` → `scenarios.without_test_cases`; `skips_by_reason`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(scenarios deferred / skipped)

</td>
<td align="left" valign="top">

**36 of the 71 planned scenarios (51%) produced no test cases.**<br><br>A **scenario** is a combination of card program, transaction, entry mode and merchant context. The generator planned **71** for this BR and built test cases for **35**.<br><br>**Why the others are missing:**<br>• **12 scenarios**: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **12 scenarios**: *"deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **12 scenarios**: *"deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br><br>**Effect:** whole merchant contexts are untested until the SME decides.<br><br>**Fix:** get the SME decision on the deferred contexts, then regenerate.

</td>
<td align="left" valign="top">

**Example scenario (no test data):** **`TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED`**<br><br>**Step 1: Is there a TC?** No. The coverage report lists it under `scenarios.without_test_cases`, so no `TD-TC-…json` file exists.<br><br>**Step 2: Why not?** The coverage report gives the reason: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*.<br><br>**Step 3: Action.** The SME decides on the context → the generator regenerates → TCs and TDs are created.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r12"></a>12

</td>
<td align="left" valign="top">

**All 234 TCs** (rules are only checked inside other tests)<br>Source: `first_data_loyalty_solutions_loyalty\test_cases\coverage_report.json` → `rules`:<br>• `linked_request_rules` = **363**<br>• `tested_by_own_test_case` = **0**<br>• `referenced_on_happy_paths` = **363**<br>• `response_check_rules` = **14**

</td>
<td align="left" valign="top">

**Coverage gap**<br>(no dedicated test per spec rule)

</td>
<td align="left" valign="top">

**None of the 363 request rules has its own dedicated test case.**<br><br>The generator linked **363** spec rules to the request messages of this BR. `referenced_on_happy_paths` = 363: they are checked as side conditions inside happy-path tests, and `tested_by_own_test_case` = **0**. This BR has 63 negative / boundary TCs (`negative_share` = 0.269).<br><br>**Effect:** a happy path proves that a correct message is accepted; it does not prove that a wrong one is rejected.<br><br>**Fix:** treat the rule coverage as indirect only, and add focused negative TCs for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry), each breaking **one** rule.

</td>
<td align="left" valign="top">

**Example test case:** **TC-025889** (BR33_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**File:** `TD-TC-025889.json`<br><br>**Step 1: What the TC carries.** **8 `rule_checks`**, for example:<br>• **`LEG-TXN-TYPE`**: Prompt Code positions 1-1 must be in `0` (*Appendix G Transaction Type of the leg (element 78 p.400-401)*); sent `0` ✅<br>• **`LEG-CARD-TYPE`**: Prompt Code positions 2-4 must be in `040` (*Appendix E card type (element 78 p.400-401)*); sent `040` ✅<br>• **`LEG-ENTRY-MODE`**: Table 005 positions 1-2 must be in `05` (*Appendix J PAN Entry Mode (Table 005 positions 1-2, p.638; follow-on 90 → 02)*); sent `05` ✅<br><br>**Step 2: What this proves.** Only that a **correct** value is accepted.<br><br>**Step 3: What is missing.** The coverage report counts `tested_by_own_test_case` = 0: no TC was built to break one of these rules on its own and expect the decline.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r13"></a>13

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-025915 → TD-TC-025915.step1.purchase.json, TD-TC-025915.step2.reversal.json, TD-TC-025915.step3.totals.json (NEEDS_SME `4ac36d5a`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (78):**<br>TC-025908 to TC-025910 (3 TCs)<br>TC-025912 to TC-025914 (3 TCs)<br>TC-025945 to TC-025947 (3 TCs)<br>TC-025949 to TC-025952 (4 TCs)<br>TC-025960<br>TC-025979 to TC-025981 (3 TCs)<br>TC-025983 to TC-025986 (4 TCs)<br>TC-025996 to TC-025998 (3 TCs)<br>TC-026017 to TC-026019 (3 TCs)<br>TC-026021 to TC-026024 (4 TCs)<br>TC-026049 to TC-026051 (3 TCs)<br>TC-026053 to TC-026056 (4 TCs)<br>TC-026081 to TC-026083 (3 TCs)<br>TC-026085 to TC-026088 (4 TCs)<br>TC-026112 to TC-026114 (3 TCs)<br>TC-026116 to TC-026119 (4 TCs)<br>TC-026145 to TC-026147 (3 TCs)<br>TC-026149 to TC-026152 (4 TCs)<br>TC-026159, TC-026160, TC-026162, TC-026163, TC-026165, TC-026166<br>TC-026168, TC-026169, TC-026171, TC-026172, TC-026174, TC-026175<br>TC-026185, TC-026188, TC-026191, TC-026193, TC-026195, TC-026197<br>TC-026199<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`C-04`

</td>
<td align="left" valign="top">

**The test case accepts several response codes or leaves the expected code open.**<br><br>The definition accepts more than one Response Code (or none) for a step. Without a verified single code the test cannot fail for the right reason; the code must come from BUYPASS or a reference run.<br><br>**Action:** An operation-specific Response Code oracle<br><br>
**Recorded reviews:** `4ac36d5a`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<First_Data_Loyalty_solutions_Loyalty_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 10](<First_Data_Loyalty_solutions_Loyalty_Defect_Demo_Sheet.md#d10>) · [easy-read card 10](<First_Data_Loyalty_solutions_Loyalty_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025915** (BR33_TS1_TC30)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-025915.step1.purchase.json`, `TD-TC-025915.step2.reversal.json`, `TD-TC-025915.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Expected Response Code`<br><br>**Step 2: What the test data sends / setup.** `? (FLAG)` ⚠️<br><br>**Step 3: Conclusion.** Opened the test case definition, its request(s) and sidecar(s); the definition leaves the expected Response Code open (? (FLAG)). Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-025915.step1.purchase.json, TD-TC-025915.step2.reversal.json, TD-TC-025915.step3.totals.json. ⚠️<br><br>**Step 4: Action.** An operation-specific Response Code oracle

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r14"></a>14

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-025907 → TD-TC-025907.json (NEEDS_SME `22a151a0`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The Incremental Authorization transaction number is still a client / simulator value.**<br><br>Table 082 carries an awaited client value. A single original request with a provisional value cannot show that the number is unique per terminal or that it is repeated on every follow-on of the series.<br><br>**Action:** Unique TTN per open original IA; retained across its series<br><br>**Specification check:**<br>
**VARINFO-RULE-196** (compendium p.263) [AI review]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=263>)<br><br>
**Recorded reviews:** `22a151a0`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<First_Data_Loyalty_solutions_Loyalty_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025907** (BR33_TS1_TC22)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-025907.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 -> Table 082`<br><br>**Step 2: What the test data sends / setup.** `9150; awaiting_client_value` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-025907.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. ⚠️<br><br>**Step 4: Action.** Unique TTN per open original IA; retained across its series

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r15"></a>15

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-025960 → TD-TC-025960.step1.purchase.json, TD-TC-025960.step2.reversal.json (NEEDS_SME `8436ccef`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (146):**<br>TC-025961<br>TC-025972 to TC-025976 (5 TCs)<br>TC-025979 to TC-025990 (12 TCs)<br>TC-025993 to TC-025999 (7 TCs)<br>TC-026010 to TC-026014 (5 TCs)<br>TC-026017 to TC-026028 (12 TCs)<br>TC-026031<br>TC-026042 to TC-026046 (5 TCs)<br>TC-026049 to TC-026060 (12 TCs)<br>TC-026063<br>TC-026074 to TC-026078 (5 TCs)<br>TC-026081 to TC-026092 (12 TCs)<br>TC-026095<br>TC-026106 to TC-026110 (5 TCs)<br>TC-026112 to TC-026122 (11 TCs)<br>TC-026126, TC-026127<br>TC-026138 to TC-026142 (5 TCs)<br>TC-026145 to TC-026156 (12 TCs)<br>TC-026159, TC-026160, TC-026162, TC-026163, TC-026165, TC-026166<br>TC-026168, TC-026169, TC-026171, TC-026172, TC-026174, TC-026175<br>TC-026179 to TC-026183 (5 TCs)<br>TC-026190 to TC-026199 (10 TCs)<br>TC-026202 to TC-026206 (5 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-03`

</td>
<td align="left" valign="top">

**The Loyalty segment length depends on an unclear Field Separator rule.**<br><br>Two readings of the separator rule give two different lengths; the evidence read does not settle it.<br><br>**Action:** BUYPASS-confirmed Field Separator rule (and so the length) of this segment<br><br>
**Recorded reviews:** `8436ccef`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<First_Data_Loyalty_solutions_Loyalty_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 8](<First_Data_Loyalty_solutions_Loyalty_Defect_Demo_Sheet.md#d8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025960** (BR33_TS3_TC1)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-025960.step1.purchase.json`, `TD-TC-025960.step2.reversal.json`, status `blocked_verification`<br><br>**Step 1: What the TC carries.** `Loyalty Card Data Segment -> SegmentLength`<br><br>**Step 2: What the test data sends / setup.** `120` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-025960.step1.purchase.json, TD-TC-025960.step2.reversal.json. '120' assumes a Field Separator after every field (120). ATL105 reads differently for this segment - Field Separators up to Field 13 only (literal reading of p.238): 118. The two readings give different lengths and the separator rule of this segment is not settled by the evidence read, so no length is asserted. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed Field Separator rule (and so the length) of this segment

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r16"></a>16

</td>
<td align="left" valign="top">

**104 TCs** (validator rule `TERMINAL_PLACEHOLDER`)<br>TC-025889 to TC-025922 (34 TCs)<br>TC-025924 to TC-025957 (34 TCs)<br>TC-025959, TC-025986, TC-025987, TC-026024, TC-026025, TC-026056<br>TC-026057, TC-026088, TC-026089, TC-026119, TC-026120, TC-026152<br>TC-026153, TC-026160, TC-026163, TC-026166, TC-026169, TC-026172<br>TC-026175, TC-026177, TC-026178<br>TC-026184 to TC-026189 (6 TCs)<br>TC-026200, TC-026201<br>TC-026208 to TC-026210 (3 TCs)<br>TC-026212, TC-026213, TC-026215, TC-026216<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Terminal Identifier is a generated placeholder)<br>`I-01`

</td>
<td align="left" valign="top">

**The Terminal Identifier is a generated placeholder, yet the test cases are marked ready.**<br><br>**What the validator reports:**<br>• The Terminal Identifier is a placeholder: The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.<br><br>**BA explanation:** *"Every request uses a made-up terminal. BUYPASS only accepts terminals it has set up, so these tests cannot run until the real Terminal ID is supplied - and they should not be 'ready' until then."*<br><br>**Expected:** Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.<br><br>**How to check:** merchant_provenance = placeholder; flags MERCHANT_PLACEHOLDER.<br><br>**Action:**<br>• Client / BUYPASS supply the real Terminal Identifier of the merchant's terminal; every step uses it and the Segment 100 length is recalculated.<br>• A test case with a placeholder terminal has a status other than 'ready'.<br>• A regression check flags 'ready' test cases whose merchant is a placeholder.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "The Terminal Identifier must be assigned by and set up at BUYPASS." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code)." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br><br>
**Detailed report:** [technical sheet, Defect 4](<First_Data_Loyalty_solutions_Loyalty_Defect_Demo_Sheet.md#d4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025889** (BR33_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-025889.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `040`<br>• **Account Number** = **`5533294894393242`**<br>• **Card Discretionary Block Data** = **`29022013975403846910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`** ⚠️<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is awaited.** The Terminal Identifier is a placeholder ⚠️<br>• **Where** = `Standard Message Data Segment -> TerminalIdentifier (every step)`<br>• **Actual** = `JX41894821001` ⚠️<br>• **Expected** = Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location.<br><br>**Why:** The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r17"></a>17

</td>
<td align="left" valign="top">

**85 TCs** (validator rules: `EMV_CA_CHECKSUM_SAMPLE` 85, `EMV_PLACEHOLDER_CRYPTO` 85, `EMV_CONTACTLESS_TEMPLATE` 41)<br>TC-025889 to TC-025922 (34 TCs)<br>TC-025924 to TC-025957 (34 TCs)<br>TC-025959, TC-026177, TC-026178<br>TC-026184 to TC-026189 (6 TCs)<br>TC-026200, TC-026201<br>TC-026208 to TC-026210 (3 TCs)<br>TC-026212, TC-026213, TC-026215<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(EMV chip data is generated, not from a card / simulator)<br>`I-04`

</td>
<td align="left" valign="top">

**EMV chip data is generated, not captured from a card or simulator.**<br><br>**What the validator reports:**<br>• The CA Public Key File Checksum is a sample value: The format is right (25 digits), but the value must be the checksum received in the device's last CA Public Key File Load; the test case marks it as a configured test-data value.<br>• Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders: ATL105 requires the exact values from the card-to-terminal interface; generated values cannot be authenticated by the issuer.<br>• Contactless chip data reuses the contact tag set: The contactless request carries the same tags as the contact requests and no contactless-specific tag (9F6E, 9F6D, 9F7C, 9F66). ATL105 Appendix R lists an example only, so this cannot be decided from the spec.<br><br>**BA explanation:** *"Cryptogram, counters and terminal results in the chip data are generated values. The issuer cannot validate them, so the test needs chip data from the client's test card or simulator."*<br><br>**Expected:** Confirm the checksum of the host's current CA Public Key file before execution. Produce the chip data with a card simulator / HSM before execution.<br><br>**How to check:** See the EMV finding text in the guide / sheet.<br><br>**Action:**<br>• Element 190 comes from the client's test card or simulator; the CA Public Key checksum comes from the current key load.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.470** (printed 13-137), Element 187 CA Public Key File Checksum (Chapter 13): "Once received, the checksum must be used for all subsequent EMV transaction requests from this device." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=470>)<br>
**ATL105 2026-3, PDF p.471** (printed 13-138), Element 190 EMV Chip Data (Chapter 13): "All data elements must contain the exact values that were present on the card to terminal interface." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=471>)<br>
**ATL105 2026-3, PDF p.690** (printed Appendix R-1), Appendix R. EMV Chip Data Example: "The below table does not contain complete list of tags." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=690>)<br><br>
**Detailed report:** [technical sheet, Defect 9](<First_Data_Loyalty_solutions_Loyalty_Defect_Demo_Sheet.md#d9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025889** (BR33_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-025889.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `040`<br>• **Account Number** = **`5533294894393242`**<br>• **Card Discretionary Block Data** = **`29022013975403846910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.** ⚠️<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is awaited.** The CA Public Key File Checksum is a sample value ⚠️<br>• **Where** = `EMV Request Data Segment -> CAPublicKeyFileChecksum (every EMV request)`<br>• **Actual** = `2012091700000100000102171` ⚠️<br>• **Expected** = Confirm the checksum of the host's current CA Public Key file before execution.<br><br>**Why:** The format is right (25 digits), but the value must be the checksum received in the device's last CA Public Key File Load; the test case marks it as a configured test-data value.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r18"></a>18

</td>
<td align="left" valign="top">

**22 TCs** (validator rule `TOTALS_VERSION_PLACEHOLDER`)<br>TC-025915 → TD-TC-025915.step1.purchase.json, TD-TC-025915.step2.reversal.json, TD-TC-025915.step3.totals.json<br>TC-025916 → TD-TC-025916.step1.purchase.json, TD-TC-025916.step2.totals.json<br>TC-025952 → TD-TC-025952.step1.purchase.json, TD-TC-025952.step2.reversal.json, TD-TC-025952.step3.totals.json<br>TC-025953 → TD-TC-025953.step1.purchase.json, TD-TC-025953.step2.totals.json<br>TC-025986 → TD-TC-025986.step1.purchase.json, TD-TC-025986.step2.reversal.json, TD-TC-025986.step3.totals.json<br>TC-025987 → TD-TC-025987.step1.purchase.json, TD-TC-025987.step2.totals.json<br>TC-026024 → TD-TC-026024.step1.purchase.json, TD-TC-026024.step2.reversal.json, TD-TC-026024.step3.totals.json<br>TC-026025 → TD-TC-026025.step1.purchase.json, TD-TC-026025.step2.totals.json<br>TC-026056 → TD-TC-026056.step1.purchase.json, TD-TC-026056.step2.reversal.json, TD-TC-026056.step3.totals.json<br>TC-026057 → TD-TC-026057.step1.purchase.json, TD-TC-026057.step2.totals.json<br>TC-026088 → TD-TC-026088.step1.purchase.json, TD-TC-026088.step2.reversal.json, TD-TC-026088.step3.totals.json<br>TC-026089 → TD-TC-026089.step1.purchase.json, TD-TC-026089.step2.totals.json<br>TC-026119 → TD-TC-026119.step1.purchase.json, TD-TC-026119.step2.reversal.json, TD-TC-026119.step3.totals.json<br>TC-026120 → TD-TC-026120.step1.purchase.json, TD-TC-026120.step2.totals.json<br>TC-026152 → TD-TC-026152.step1.purchase.json, TD-TC-026152.step2.reversal.json, TD-TC-026152.step3.totals.json<br>TC-026153 → TD-TC-026153.step1.purchase.json, TD-TC-026153.step2.totals.json<br>TC-026160 → TD-TC-026160.step1.loyalty-advice.json, TD-TC-026160.step2.totals.json<br>TC-026163 → TD-TC-026163.step1.loyalty-advice.json, TD-TC-026163.step2.totals.json<br>TC-026166 → TD-TC-026166.step1.loyalty-advice.json, TD-TC-026166.step2.totals.json<br>TC-026169 → TD-TC-026169.step1.loyalty-advice.json, TD-TC-026169.step2.totals.json<br>TC-026172 → TD-TC-026172.step1.loyalty-advice.json, TD-TC-026172.step2.totals.json<br>TC-026175 → TD-TC-026175.step1.loyalty-advice.json, TD-TC-026175.step2.totals.json

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Totals Request device versions are generated placeholders)<br>`I-05`

</td>
<td align="left" valign="top">

**Totals Request device versions are generated placeholders.**<br><br>**What the validator reports:**<br>• The device version fields of the Totals Request are generated values: ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.<br><br>**Expected:** Use the versions of the certified device that runs the test.<br><br>**How to check:** Hardware/Software/Firmware Version hold random strings.<br><br>**Action:**<br>• Client to supply the versions of the certified device.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.379** (printed 13-46), Element 43 Hardware Version (Chapter 13): "Fixed length of four or eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=379>)<br>
**ATL105 2026-3, PDF p.407** (printed 13-74), Element 96 Software Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=407>)<br>
**ATL105 2026-3, PDF p.377** (printed 13-44), Element 39 Firmware Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=377>)<br><br>
**Detailed report:** [technical sheet, Defect 12](<First_Data_Loyalty_solutions_Loyalty_Defect_Demo_Sheet.md#d12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025915** (BR33_TS1_TC30)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-025915.step1.purchase.json`, `TD-TC-025915.step2.reversal.json`, `TD-TC-025915.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-025915.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `040`<br>• **Account Number** = **`5560849898377990`**<br>• **Card Discretionary Block Data** = **`30042010917726595710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-025915.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `040`<br>• **Account Number** = **`5560849898377990`**<br>• **Card Discretionary Block Data** = **`3004`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`Z5WEY8`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-025915.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`** ⚠️<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Card Label** = **`CC  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`**<br>• **Grand Total** = **`00000000`**<br><br>**What is awaited.** The device version fields of the Totals Request are generated values ⚠️<br>• **Where** = `TD-TC-025915.step3.totals.json -> Totals Data Segment`<br>• **Actual** = `REXCJU5R, GZHE3U6N, 7PGHTZ5S` ⚠️<br>• **Expected** = Use the versions of the certified device that runs the test.<br><br>**Why:** ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r19"></a>19

</td>
<td align="left" valign="top">

**106 TCs** (validator rule `X_SYNTHESIZED_CONTENT`)<br>TC-025960, TC-025961, TC-025976, TC-025979, TC-025980<br>TC-025983 to TC-025990 (8 TCs)<br>TC-025993 to TC-025999 (7 TCs)<br>TC-026014, TC-026017, TC-026018<br>TC-026021 to TC-026028 (8 TCs)<br>TC-026031, TC-026046, TC-026049, TC-026050<br>TC-026053 to TC-026060 (8 TCs)<br>TC-026063, TC-026078, TC-026081, TC-026082<br>TC-026085 to TC-026092 (8 TCs)<br>TC-026095, TC-026110, TC-026112, TC-026113<br>TC-026116 to TC-026122 (7 TCs)<br>TC-026126, TC-026127, TC-026142, TC-026145, TC-026146<br>TC-026149 to TC-026156 (8 TCs)<br>TC-026159, TC-026160, TC-026162, TC-026163, TC-026165, TC-026166<br>TC-026168, TC-026169, TC-026171, TC-026172, TC-026174, TC-026175<br>TC-026179 to TC-026183 (5 TCs)<br>TC-026190, TC-026192, TC-026194, TC-026196, TC-026198<br>TC-026202 to TC-026206 (5 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Optional segment content is synthesized - real client data needed before an approval can be expected)<br>`I-06`

</td>
<td align="left" valign="top">

**Network token data (Segment 153) is synthesized, and its indicator and length need confirmation.**<br><br>**What the validator reports:**<br>• Loyalty Card Data Segment: content is synthesized, not client data: The test case generated the Segment 108 values itself (format_synthesis); they are placeholders, so BUYPASS cannot be expected to approve them. Needed: the merchant's loyalty program data and loyalty card.<br><br>**How to check:** In test_cases.jsonl the segment fields have method format_synthesis / spec_tlv_composite.<br><br>**Action:**<br>• Client to supply the merchant's loyalty program data and loyalty card; keep the test case out of 'ready' until then.<br><br>
**Detailed report:** [technical sheet, Defect 8](<First_Data_Loyalty_solutions_Loyalty_Defect_Demo_Sheet.md#d8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025960** (BR33_TS3_TC1)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-025960.step1.purchase.json`, `TD-TC-025960.step2.reversal.json`, status `blocked_verification`<br><br>**Step 1 file: `TD-TC-025960.step1.purchase.json`**<br>`Loyalty Card Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 108). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `040`<br>• **Account Number** = **`5560943194688547`**<br>• **Card Discretionary Block Data** = **`31031019593388021110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Loyalty Card Data Segment (Segment 108)**, Length **`120`** ⚠️<br>• **Loyalty Program ID** = **`076690`**<br>• **Pointsto Redeem** = **`963947`**<br>• **Coupon ID** = **`5220312399542668281`**<br>• **Coupon Amount** = **`54185511`**<br>• **Payment Tender Type** = **`VS`**<br>• **Loyalty Track2Data** = **`25053942068204728356593852548325402785`**<br>• **Loyalty Information Version** = **`1`**<br>• **Unit of Work** = **`3384975883098741951`**<br><br>**Step 2 file: `TD-TC-025960.step2.reversal.json`**<br>`Loyalty Card Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 108). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `040`<br>• **Account Number** = **`5560943194688547`**<br>• **Card Discretionary Block Data** = **`3103`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`QUF388`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Loyalty Card Data Segment (Segment 108)**, Length **`120`**<br>• **Loyalty Program ID** = **`659366`**<br>• **Pointsto Redeem** = **`404116`**<br>• **Coupon ID** = **`9893826249214870770`**<br>• **Coupon Amount** = **`11037145`**<br>• **Payment Tender Type** = **`VS`**<br>• **Loyalty Track2Data** = **`19375874138676354238218895019277009243`**<br>• **Loyalty Information Version** = **`1`**<br>• **Unit of Work** = **`5842202255131075654`**<br><br>**What is awaited.** Loyalty Card Data Segment: content is synthesized, not client data ⚠️<br>• **Where** = `TD-TC-025960.step1.purchase.json -> Loyalty Card Data Segment`<br>• **Actual** = `format_synthesis` ⚠️<br>• **Expected** = Client to supply the merchant's loyalty program data and loyalty card; keep the test case out of 'ready' until then.<br><br>**Why:** The test case generated the Segment 108 values itself (format_synthesis); they are placeholders, so BUYPASS cannot be expected to approve them. Needed: the merchant's loyalty program data and loyalty card.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r20"></a>20

</td>
<td align="left" valign="top">

**233 TCs** (validator rule `KB_DECLARED_STAND_IN`)<br>Reviewed by the AI: TC-025889 (CONFIRMED `54563c21`), TC-025901 (CONFIRMED `f8366cfb`)<br>TC-025889 to TC-025922 (34 TCs)<br>TC-025924 to TC-025957 (34 TCs)<br>TC-025959 to TC-025961 (3 TCs)<br>TC-025972 to TC-025976 (5 TCs)<br>TC-025979 to TC-025990 (12 TCs)<br>TC-025993 to TC-025999 (7 TCs)<br>TC-026010 to TC-026014 (5 TCs)<br>TC-026017 to TC-026028 (12 TCs)<br>TC-026031<br>TC-026042 to TC-026046 (5 TCs)<br>TC-026049 to TC-026060 (12 TCs)<br>TC-026063<br>TC-026074 to TC-026078 (5 TCs)<br>TC-026081 to TC-026092 (12 TCs)<br>TC-026095<br>TC-026106 to TC-026110 (5 TCs)<br>TC-026112 to TC-026122 (11 TCs)<br>TC-026126, TC-026127<br>TC-026138 to TC-026142 (5 TCs)<br>TC-026145 to TC-026156 (12 TCs)<br>TC-026159, TC-026160, TC-026162, TC-026163, TC-026165, TC-026166<br>TC-026168, TC-026169, TC-026171, TC-026172, TC-026174, TC-026175<br>TC-026177 to TC-026206 (30 TCs)<br>TC-026208 to TC-026210 (3 TCs)<br>TC-026212, TC-026213, TC-026215, TC-026216<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value))<br>`I-12`

</td>
<td align="left" valign="top">

**Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value).**<br><br>**What the validator reports:**<br>• Declared stand-in (awaiting_client_value): Account Number: Declared stand-in: test_data_meta/TD-TC-025889.meta.json lists AccountNumber = '5533294894393242' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5533294894393242'.<br><br>**Why it matters:** Declared stand-in: test_data_meta/TD-TC-025960.step1.purchase.meta.json lists AccountNumber = '5560943194688547' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560943194688547'.<br><br>**Expected:** Client to supply the value; recalculate the segment length when it is filled in.<br><br>**How to check:** Open the step's test_data_meta/&lt;file&gt;.meta.json: valueSubstitutions lists the field with kind awaiting_client_value; the test case lists it in awaiting_inputs.<br><br>**Action:**<br>• Client to supply the value; recalculate the segment length when it is filled in.<br><br>**AI review:** **CONFIRMED** for TC-025889 (`54563c21`): Opened TD-TC-025889.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.; **CONFIRMED** for TC-025901 (`f8366cfb`): Opened TD-TC-025901.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.<br><br>
**Detailed report:** [technical sheet, Defect 11](<First_Data_Loyalty_solutions_Loyalty_Defect_Demo_Sheet.md#d11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025889** (BR33_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-025889.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `040`<br>• **Account Number** = **`5533294894393242`** ⚠️<br>• **Card Discretionary Block Data** = **`29022013975403846910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is awaited.** Declared stand-in (awaiting_client_value): Account Number ⚠️<br>• **Where** = `TD-TC-025889.json -> Standard Message Data Segment -> AccountNumber`<br>• **Actual** = `5533294894393242` ⚠️<br>• **Expected** = Client to supply the value; recalculate the segment length when it is filled in.<br><br>**Why:** Declared stand-in: test_data_meta/TD-TC-025889.meta.json lists AccountNumber = '5533294894393242' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5533294894393242'.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r21"></a>21

</td>
<td align="left" valign="top">

**All 234 TCs** by status (`status` field in `test_cases.jsonl`):<br>• **`pending_sme`**: **87**<br>• **`blocked_verification`**: **147**<br><br>Scenario mapping (`requirements_scenarios\business_scenarios.json`): `unconfirmed` 71; open SME questions: 19<br><br>Validator result: BLOCKED 2 · FAIL 231 · REVIEW 1

</td>
<td align="left" valign="top">

**Execution readiness blocker**

</td>
<td align="left" valign="top">

**None of the 234 test cases is marked ready to run.**<br><br>The generator gives every TC a **status**:<br>• **`pending_sme`** (87): the TC's scenario is not confirmed (`scenario_status` = `unconfirmed` on 234 TCs, `requires_sme` = true on 234). The generator's mapping of this BR's dimension pairs waits for an SME answer: `open_pair_questions.json` lists **19** questions (`txn_category-entry_mode` 11, `program-entry_mode` 8).<br>• **`blocked_verification`** (147): the generator's own verification failed, e.g. TC-025960: *"PARAMETER_NOT_PLACED: composer's own completeness check found the scenario's own parameter never landed in the composed message — SCENARIO_PARAMETER_NOT_PLACED: segment 111 with elements 111/112/113 is not in this composed message (Table 005)"*.<br><br>**Client inputs named in the TCs** (`awaiting_inputs`, TCs that name them):<br>• Segment 100 Account Number - awaiting a client-supplied value: 233<br>• Segment 100 Card Discretionary Block Data - data read from the card (p.371) of the client's test card, together with its Account Number: 233<br>• Terminal Identifier registered with BUYPASS (the merchant is a placeholder): 200<br>• Segment 108 Loyalty Track 2 Data - awaiting a client-supplied value: 147<br>• Segment 114 client capability: Does the merchant send SKU data?: 33<br>• Segment 105 Card Type Total Amount - the device's totals after this flow (step 1 (PURCHASE) has no card type bucket): 22<br><br>**SME notes in the TCs** (`conformance_notes`): *"EMV AID for FIRST_DATA_LOYALTY_SOLUTIONS LOYALTY pending SME (SME-EMV-01)"* (86 TCs)<br><br>**Effect:** the run set is generated and validated, but almost none of it can be executed yet.<br><br>**Action:** the SME answers the open mapping questions (unblocks the `pending_sme` TCs), the client supplies the awaited values (rows 16-20), and the generator rechecks the blocked TCs.

</td>
<td align="left" valign="top">

**Test case:** **TC-025889** (BR33_TS1_TC4), the BR's first happy path<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-025889.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `040`<br>• **Account Number** = **`5533294894393242`**<br>• **Card Discretionary Block Data** = **`29022013975403846910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Why it cannot run yet.**<br>• `status` = `pending_sme`; `scenario_status` = `unconfirmed`; `requires_sme` = `true` ⚠️<br>• Open SME question for scenario `BR33_TS1`: `Q-program-entry_mode-LOYALTY-EMV_CONTACT` (pair `program-entry_mode`: *Loyalty* × *EMV Contact Chip*) ⚠️<br>• Awaiting: *"Terminal Identifier of merchant M01 registered with the host (merchants.json terminal_id); JX41894821001 is a same-layout generated value"* ⚠️<br>• Awaiting: *"step 1: 100 Account Number - awaiting a client-supplied value"* ⚠️<br>• Awaiting: *"step 1: 100 Card Discretionary Block Data - data read from the card (p.371) of the client's test card, together with its Account Number"* ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r22"></a>22

</td>
<td align="left" valign="top">

**84 TCs** affected; **118 findings** (no test-data change for the rejected examples)<br>Validator rule → findings / TCs:<br>• `FIELD_78` (D-09/D-11) → 118 / 84

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(rules written for MasterCard Credit)

</td>
<td align="left" valign="top">

**The validator applies MasterCard Credit rules to this loyalty BR, so these findings do not fit the card family under test.**<br><br>Validator result of this BR: FAIL 231 of 234 TCs (MasterCard Credit itself: FAIL 34 of 839). The rules concerned:<br>• **`FIELD_78`** expects Prompt Code card type 020 (Credit) on every request (row 23)<br><br>**Review:** the AI review rejected the reviewed example of each rule (rows named above). The other findings of the same rules were not reviewed one by one; they stay listed in the easy-read sheet. This is a validator limitation, not proof that every listed request is correct.<br><br>**Action (framework owners):** make these rules network-aware before the next run. **Don't raise them as test-data defects** without checking the card family's own rules.

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** network-specific validation<br><br>**Step 1: Which rules?** The 1 validator rule in column 2. ⚠️<br><br>**Step 2: What was checked.** One reviewed example per rule, rejected with the evidence in its own row.<br><br>**Step 3: What is missing.** The other findings of those rules were not reviewed one by one.<br><br>**Step 4: Action.** Read the rows named in the description, then check the remaining TCs of a rule only if the rule is made network-aware.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r23"></a>23

</td>
<td align="left" valign="top">

**2 reviewed TCs**<br>TC-025901 → TD-TC-025901.step1.purchase.json, TD-TC-025901.step2.reversal.json (REJECTED `d654aeeb`)<br>TC-025889 → TD-TC-025889.json (REJECTED `d5ee8727`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (82):**<br>TC-025890 to TC-025900 (11 TCs)<br>TC-025902 to TC-025922 (21 TCs)<br>TC-025924 to TC-025957 (34 TCs)<br>TC-025959, TC-026177, TC-026178<br>TC-026184 to TC-026189 (6 TCs)<br>TC-026200, TC-026201<br>TC-026208 to TC-026210 (3 TCs)<br>TC-026215, TC-026216<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-09`, `D-11`

</td>
<td align="left" valign="top">

**The card type belongs to this card family; 020 Credit is not required.**<br><br>The validator expects Prompt Code card type 020 (Credit) on every request; Appendix E-2b lists the sent card type in the network's own card family (debit, EBT, fleet, proprietary, stored value, check, loyalty).<br><br>**Conclusion:** An Appendix E-2b financial card type of the loyalty card family (040 is listed as '040 Loyalty Proprietary'); not 020 Credit<br><br>**Specification check:**<br>
**compendium p.274** [AI review]: "040 Loyalty Proprietary" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=274>)<br><br>
**Recorded reviews:** `d654aeeb` · `d5ee8727`; **REJECTED** 2; confidence `high` 2<br>**Detailed report:** [technical sheet, AI review](<First_Data_Loyalty_solutions_Loyalty_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 2](<First_Data_Loyalty_solutions_Loyalty_Defect_Demo_Sheet.md#d2>) · [technical sheet, Defect 5](<First_Data_Loyalty_solutions_Loyalty_Defect_Demo_Sheet.md#d5>) · [easy-read card 6](<First_Data_Loyalty_solutions_Loyalty_Defect_Sheet_Easy_Read.md#p6>) · [easy-read card 8](<First_Data_Loyalty_solutions_Loyalty_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025901** (BR33_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-025901.step1.purchase.json`, `TD-TC-025901.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 -> PromptCode -> CardType`<br><br>**Step 2: What the test data sends / setup.** `0040 (card type 040)` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-025901.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a First Data Loyalty solutions Loyalty test and Appendix E-2b lists 040 as a financial Prompt Code card type of the loyalty card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** An Appendix E-2b financial card type of the loyalty card family (040 is listed as '040 Loyalty Proprietary'); not 020 Credit

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r24"></a>24

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-025902 → TD-TC-025902.step1.purchase.json, TD-TC-025902.step2.reversal.json (REJECTED `d1c4acf9`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (16):**<br>TC-025904 → TD-TC-025904.step1.purchase.json, TD-TC-025904.step2.timeout-reversal.json<br>TC-025938 → TD-TC-025938.step1.purchase.json, TD-TC-025938.step2.reversal.json<br>TC-025940 → TD-TC-025940.step1.purchase.json, TD-TC-025940.step2.timeout-reversal.json<br>TC-025973 → TD-TC-025973.step1.purchase.json, TD-TC-025973.step2.reversal.json<br>TC-025975 → TD-TC-025975.step1.purchase.json, TD-TC-025975.step2.timeout-reversal.json<br>TC-026011 → TD-TC-026011.step1.purchase.json, TD-TC-026011.step2.reversal.json<br>TC-026013 → TD-TC-026013.step1.purchase.json, TD-TC-026013.step2.timeout-reversal.json<br>TC-026043 → TD-TC-026043.step1.purchase.json, TD-TC-026043.step2.reversal.json<br>TC-026045 → TD-TC-026045.step1.purchase.json, TD-TC-026045.step2.timeout-reversal.json<br>TC-026075 → TD-TC-026075.step1.purchase.json, TD-TC-026075.step2.reversal.json<br>TC-026077 → TD-TC-026077.step1.purchase.json, TD-TC-026077.step2.timeout-reversal.json<br>TC-026107 → TD-TC-026107.step1.purchase.json, TD-TC-026107.step2.reversal.json<br>TC-026109 → TD-TC-026109.step1.purchase.json, TD-TC-026109.step2.timeout-reversal.json<br>TC-026139 → TD-TC-026139.step1.purchase.json, TD-TC-026139.step2.reversal.json<br>TC-026141 → TD-TC-026141.step1.purchase.json, TD-TC-026141.step2.timeout-reversal.json<br>TC-026207 → TD-TC-026207.json

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`C-07`

</td>
<td align="left" valign="top">

**The 'different terminal' is an environment value, not a test-data defect.**<br><br>The second terminal of a different-terminal test is generated; the recorded BA/dev decision classes it as an environment value assigned by BUYPASS. Where Segment 100 is deliberately omitted there is no terminal at all.<br><br>**Conclusion:** A second terminal assigned and set up by BUYPASS for execution<br><br>
**Recorded reviews:** `d1c4acf9`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<First_Data_Loyalty_solutions_Loyalty_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 7](<First_Data_Loyalty_solutions_Loyalty_Defect_Demo_Sheet.md#d7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025902** (BR33_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-025902.step1.purchase.json`, `TD-TC-025902.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 -> TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1 JX41894821001)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened TD-TC-025902.step1.purchase.json, TD-TC-025902.step2.reversal.json and their sidecars. The different-terminal step deliberately uses a second generated Terminal Identifier (JX41894821002); the recorded BA/dev decision for C-07 classes this generated terminal as an environment value that BUYPASS assigns at execution, not a test-data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** A second terminal assigned and set up by BUYPASS for execution

</td>
</tr>
</tbody>
</table>
