# Run Set 27-11-2026: Defect Sheet (BR1 American Express Credit, ATL105 2026-4)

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

[`65_BR_dump_27_11\american_express_credit\test_cases\test_cases.jsonl`](<../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl>) (811 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

[`65_BR_dump_27_11\american_express_credit\test_data`](<../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data>) (1,404 files)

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

`atl105-full-generated-90d9c61eb6` (business requirement **BR1**, Credit card family; generator run `20261127T140204857886Z`, state `CANDIDATE`, dimension mapping `candidate`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

[American_Express_Credit_Defect_Demo_Sheet.md](<American_Express_Credit_Defect_Demo_Sheet.md>) (technical sheet) · [American_Express_Credit_Defect_Sheet_Easy_Read.md](<American_Express_Credit_Defect_Sheet_Easy_Read.md>) (easy-read sheet)

</td>
</tr>
<tr>
<td align="left" valign="top">

Validation

</td>
<td align="left" valign="top">

`atl105_kb.py validate-run`, run key `american_express_credit:main:20261130-165657-f86893`: FAIL 810 · REVIEW 1; AI review: 34 recorded results (NEEDS_SME 15 · REJECTED 10 · COMPLIANT 6 · CONFIRMED 3); `finalize` citation problems: 0

</td>
</tr>
</tbody>
</table>

**How to read the example test data:** a test-data file is the request message sent to BUYPASS. It is built from **segments** (numbered blocks such as **Segment 100** Standard Message, **Segment 111** Variable Information and **Segment 130** EMV chip data). **Segment 111** holds small **tables**. Each table has a **Table ID** (`VariableInformationIndicator`), a **Length** (`VariableInformationLength`) and the **Data** (`VariableInformation`). The test data of this BR uses **Segment 100** Standard Message, **Segment 102** Product Code, **Segment 105** Totals, **Segment 111** Variable Information, **Segment 130** EMV Request. The **Prompt Code** is the transaction type (Appendix G) plus the card type (Appendix E-2b); a **Totals Request** is **Segment 105** with one bucket per **Card Label**.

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

1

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

2-4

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

8-22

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

23-29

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

**Coverage of the main report:** every section of [American_Express_Credit_Defect_Demo_Sheet.md](<American_Express_Credit_Defect_Demo_Sheet.md>) and every card of [American_Express_Credit_Defect_Sheet_Easy_Read.md](<American_Express_Credit_Defect_Sheet_Easy_Read.md>) has a row here.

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

§ Purpose and scope: readiness of the 811 TCs (590 `needs_client_input`, 132 `pending_sme`, 84 `requires_review`, 3 `ready`, 2 `blocked_verification`)

</td>
<td align="left" valign="top">

22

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

21

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 1: Other negative tests that break a second rule besides the one under test (`D-09`; 270 TCs)

</td>
<td align="left" valign="top">

24-25

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 2: Card read from the chip or stripe, but the card data is only an MMYY expiry (`D-13`; 5 TCs)

</td>
<td align="left" valign="top">

10

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 3: Totals Request does not match the transactions of the flow (`D-01`; 28 TCs)

</td>
<td align="left" valign="top">

1

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 4: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready (`I-01`; 809 TCs)

</td>
<td align="left" valign="top">

18

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 5: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) (`D-11`; 538 TCs)

</td>
<td align="left" valign="top">

24-26

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 6: 'Different terminal' negative tests use a terminal BUYPASS does not know (`C-07`; 51 TCs)

</td>
<td align="left" valign="top">

27

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 7: Mail/Phone Authorization Only completed with Transaction Type 6 - the code is to be confirmed (`S-05`; 10 TCs)

</td>
<td align="left" valign="top">

14

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 8: EMV chip data is generated, not captured from a card or simulator (`I-04`; 241 TCs)

</td>
<td align="left" valign="top">

19

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 9: Expiry format for stored credentials (entry mode 10) not stated (`S-01`; 97 TCs)

</td>
<td align="left" valign="top">

12

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 10: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (`I-12`; 101 TCs)

</td>
<td align="left" valign="top">

21

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 11: Other points to confirm (`S-05`; 76 TCs)

</td>
<td align="left" valign="top">

15, 17

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 12: Totals Request device versions are generated placeholders (`I-05`; 74 TCs)

</td>
<td align="left" valign="top">

20

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 13: Totals: Authorization Only (AO) bucket after the flow (`S-02`; 10 TCs)

</td>
<td align="left" valign="top">

13

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 14: Expected Response Code not stated for a step, or several codes accepted (`C-04`; 291 TCs)

</td>
<td align="left" valign="top">

8

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 15: Same request as another test case (difference only on the device / response side) (`C-08`; 1 TCs)

</td>
<td align="left" valign="top">

29

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 16: Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts (`S-06`; 8 TCs)

</td>
<td align="left" valign="top">

16

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 17: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (`Q-03`; 88 TCs)

</td>
<td align="left" valign="top">

2-4

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Not defects (shown so they are not raised again)

</td>
<td align="left" valign="top">

No defect row: 1 × Information, 3 × Intended violation of a negative test (correct) in the sheet's examples; validator groups `INFO` 422 TC findings, `N-01` 121 TC findings, `V-01` 26 TC findings (N-01 = intended violation of a negative test, INFO = information, V-01 = rule not applicable)

</td>
</tr>
<tr>
<td align="left" valign="top">

§ AI review (Copilot): 34 recorded results

</td>
<td align="left" valign="top">

NEEDS_SME 15 (rows 8-16); REJECTED 10 (rows 24-29); COMPLIANT 6 (no defect; listed in the technical sheet); CONFIRMED 3 (rows 1, 21)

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

Easy-read card 2: Account Number is not valid (Other negative tests that break a second rule besides the one under test) (`D-09`)

</td>
<td align="left" valign="top">

24

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 3: The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test) (`D-09`)

</td>
<td align="left" valign="top">

25

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 4: Card read from the chip or stripe, but the card data is only an MMYY expiry (`D-13`)

</td>
<td align="left" valign="top">

10

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 5: Account Number is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

24

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 6: The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

25

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 7: Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

26

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 8: Expected Response Code not stated for a step, or several codes accepted (`C-04`)

</td>
<td align="left" valign="top">

8

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 9: The quote cited for p.87 comes from an unrelated section (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context) (`Q-04`)

</td>
<td align="left" valign="top">

2

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 10: The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context) (`Q-03`)

</td>
<td align="left" valign="top">

3

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 11: The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context) (`Q-04`)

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

22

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

**28 TCs**<br>TC-011983 → TD-TC-011983.step1.auth-only.json, TD-TC-011983.step2.completion.json, TD-TC-011983.step3.totals.json<br>TC-011984 → TD-TC-011984.step1.auth-only.json, TD-TC-011984.step2.totals.json<br>TC-012006 → TD-TC-012006.step1.auth-only.json, TD-TC-012006.step2.completion.json, TD-TC-012006.step3.totals.json<br>TC-012007 → TD-TC-012007.step1.auth-only.json, TD-TC-012007.step2.totals.json<br>TC-012029 → TD-TC-012029.step1.auth-only.json, TD-TC-012029.step2.completion.json, TD-TC-012029.step3.totals.json<br>TC-012030 → TD-TC-012030.step1.auth-only.json, TD-TC-012030.step2.totals.json<br>TC-012049 → TD-TC-012049.step1.auth-only.json, TD-TC-012049.step2.completion.json, TD-TC-012049.step3.totals.json<br>TC-012050 → TD-TC-012050.step1.auth-only.json, TD-TC-012050.step2.totals.json<br>TC-012069 → TD-TC-012069.step1.auth-only.json, TD-TC-012069.step2.completion.json, TD-TC-012069.step3.totals.json<br>TC-012070 → TD-TC-012070.step1.auth-only.json, TD-TC-012070.step2.totals.json<br>TC-012089 → TD-TC-012089.step1.auth-only.json, TD-TC-012089.step2.completion.json, TD-TC-012089.step3.totals.json<br>TC-012090 → TD-TC-012090.step1.auth-only.json, TD-TC-012090.step2.totals.json<br>TC-012109 → TD-TC-012109.step1.auth-only.json, TD-TC-012109.step2.completion.json, TD-TC-012109.step3.totals.json<br>TC-012110 → TD-TC-012110.step1.auth-only.json, TD-TC-012110.step2.totals.json<br>TC-012129 → TD-TC-012129.step1.auth-only.json, TD-TC-012129.step2.completion.json, TD-TC-012129.step3.totals.json<br>TC-012130 → TD-TC-012130.step1.auth-only.json, TD-TC-012130.step2.totals.json<br>TC-012143 → TD-TC-012143.step1.moto-auth-only.json, TD-TC-012143.step2.completion.json, TD-TC-012143.step3.totals.json<br>TC-012144 → TD-TC-012144.step1.moto-auth-only.json, TD-TC-012144.step2.totals.json<br>TC-012170 → TD-TC-012170.step1.moto-auth-only.json, TD-TC-012170.step2.completion.json, TD-TC-012170.step3.totals.json<br>TC-012171 → TD-TC-012171.step1.moto-auth-only.json, TD-TC-012171.step2.totals.json<br>TC-012180 → TD-TC-012180.step1.return.json, TD-TC-012180.step2.void-return.json, TD-TC-012180.step3.totals.json<br>TC-012189 → TD-TC-012189.step1.return.json, TD-TC-012189.step2.void-return.json, TD-TC-012189.step3.totals.json<br>TC-012198 → TD-TC-012198.step1.return.json, TD-TC-012198.step2.void-return.json, TD-TC-012198.step3.totals.json<br>TC-012207 → TD-TC-012207.step1.return.json, TD-TC-012207.step2.void-return.json, TD-TC-012207.step3.totals.json<br>TC-012215 → TD-TC-012215.step1.return.json, TD-TC-012215.step2.void-return.json, TD-TC-012215.step3.totals.json<br>TC-012223 → TD-TC-012223.step1.return.json, TD-TC-012223.step2.void-return.json, TD-TC-012223.step3.totals.json<br>TC-012231 → TD-TC-012231.step1.return.json, TD-TC-012231.step2.void-return.json, TD-TC-012231.step3.totals.json<br>TC-012239 → TD-TC-012239.step1.return.json, TD-TC-012239.step2.void-return.json, TD-TC-012239.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(The final totals do not add up the approved transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**The final totals do not add up the approved transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Why (AI review):** Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation.<br><br>**Review:** ❌ confirmed by the AI review on TC-011983 (result `52a59c1f`, high confidence); the other 27 listed TCs carry the same validator finding and were not reviewed one by one.<br><br>**Fix:** count 00001, amount 00001500, grand total 00001500 for this flow<br><br>**Specification check:**<br>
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
**Detailed report:** [easy-read card 1](<American_Express_Credit_Defect_Sheet_Easy_Read.md#p1>) · [technical sheet, Defect 3](<American_Express_Credit_Defect_Demo_Sheet.md#d3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011983** (BR1_TS11_TC20)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-011983.step1.auth-only.json`, `TD-TC-011983.step2.completion.json`, `TD-TC-011983.step3.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-011983.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`082`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `3` + `020`<br>• **Account Number** = **`346484592237332`**<br>• **Card Discretionary Block Data** = **`301220107023819`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0202`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`145`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-011983.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`077`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`346484592237332`**<br>• **Card Discretionary Block Data** = **`3012`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`3Y50XH`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-011983.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Card Label** = **`TE  `**<br>• **Card Type Total Count** = **`00001`** ✅ (matches the expected value)<br>• **Card Type Total Amount** = **`00000000`** ❌<br>• **Grand Total** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-011983.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step3.totals.json#L5) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r2"></a>2

</td>
<td align="left" valign="top">

**50 TCs**<br>TC-011638, TC-011639, TC-011643, TC-011682, TC-011683, TC-011687<br>TC-011723, TC-011724, TC-011728, TC-011762, TC-011763, TC-011767<br>TC-011800, TC-011801, TC-011805, TC-011839, TC-011840, TC-011844<br>TC-011879, TC-011880, TC-011884, TC-011921, TC-011922, TC-011926<br>TC-011976, TC-011977, TC-011999, TC-012000, TC-012024, TC-012025<br>TC-012044, TC-012045, TC-012064, TC-012065, TC-012084, TC-012085<br>TC-012104, TC-012105, TC-012124, TC-012125, TC-012373, TC-012374<br>TC-012385, TC-012386, TC-012399, TC-012400, TC-012409, TC-012410<br>TC-012419, TC-012420<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 quote cited in the test case comes from an unrelated section)<br>`Q-04`

</td>
<td align="left" valign="top">

**The ATL105 quote cited in the test case comes from an unrelated section.**<br><br>**What the checker reports:** The quote is word-for-word, but it comes from Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service), 2026-4 PDF p.87 (printed 10-8); that section is about FSA/HRA healthcare benefit cards.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Cite Section 10.1.2.1 Partial Approval Transaction, 2026-4 PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.85** (printed 10-8), Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service): "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=85)<br>
**ATL105 2026-3, PDF p.82** (printed 10-5), Section 10.1.2.1 Partial Approval Transaction: "Approved Amount (Element No. 6) contains the approved partial amount, and the POS device must prompt for payment of the remaining balance due on the sale." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=82)<br><br>
**Detailed report:** [easy-read card 9](<American_Express_Credit_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011638** (BR1_TS1_TC28)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved"*<br>**Goal:** Valid flow: Purchase/Capture partially approved → Purchase Reversal for the approved amount<br>**File:** `TD-TC-011638.step1.purchase.json`, `TD-TC-011638.step2.void.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-011638.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`082`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`345548675598132`**<br>• **Card Discretionary Block Data** = **`300520121179636`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0202`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`145`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-011638.step2.void.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`076`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `020`<br>• **Account Number** = **`345548675598132`**<br>• **Card Discretionary Block Data** = **`3005`**<br>• **Nonfuel Amount** = **`750`**<br>• **Approval Number** = **`OFQP1E`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What the checker reports.** The quote is word-for-word, but it comes from Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service), 2026-4 PDF p.87 (printed 10-8); that section is about FSA/HRA healthcare benefit cards. ⚠️<br>• **Actual** = `spec_basis[1]` = p.87: "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." ⚠️<br>• **Expected** = Cite Section 10.1.2.1 Partial Approval Transaction, 2026-4 PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 26](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L26)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r3"></a>3

</td>
<td align="left" valign="top">

**37 TCs**<br>TC-011614, TC-011620, TC-011621, TC-011657, TC-011663, TC-011664<br>TC-011699, TC-011706, TC-011738, TC-011745, TC-011776, TC-011783<br>TC-011815, TC-011822, TC-011854, TC-011861, TC-011872, TC-011873<br>TC-011897, TC-011904, TC-012424, TC-012430<br>TC-012447 to TC-012449 (3 TCs)<br>TC-012451 to TC-012455 (5 TCs)<br>TC-012457 to TC-012461 (5 TCs)<br>TC-012463, TC-012464<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 quote cited in the test case is not word for word on its page)<br>`Q-03`

</td>
<td align="left" valign="top">

**The ATL105 quote cited in the test case is not word for word on its page.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [easy-read card 10](<American_Express_Credit_Defect_Sheet_Easy_Read.md#p10>) · [technical sheet, Defect 17](<American_Express_Credit_Defect_Demo_Sheet.md#d17>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011614** (BR1_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-011614.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `082`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`348632195076683`**<br>• **Card Discretionary Block Data** = **`280820136098417`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0202`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`145`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What the checker reports.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L2)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r4"></a>4

</td>
<td align="left" valign="top">

**1 TC**<br>TC-012462 → TD-TC-012462.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 rule exists, but the cited page does not state it)<br>`Q-04`

</td>
<td align="left" valign="top">

**The ATL105 rule exists, but the cited page does not state it.**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.77 (printed 9-13) does not say so.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203)<br><br>
**Detailed report:** [easy-read card 11](<American_Express_Credit_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012462** (BR1_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-012462.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `082`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`340000269818729`**<br>• **Card Discretionary Block Data** = **`270820102212936`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**What the checker reports.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 809](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L809)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r5"></a>5

</td>
<td align="left" valign="top">

**No TC exists** for these codes<br>Source: `american_express_credit\test_cases\coverage_report.json` →<br>• `dimension_codes.entry_mode.missing` = `80`, `86`, `95`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(spec values never tested)

</td>
<td align="left" valign="top">

**POS entry modes `80`, `86`, `95` are expected but never used by a positive test case.**<br><br>The generator's own coverage report lists, per dimension, the codes it **expects** for this BR and the codes that appear **in a positive** test:<br>• **POS entry modes** (Appendix J, compendium p.280): expects 12, positive tests use 9; missing: **`80`** = *Chip card capable – unaltered track data read (contact EMV fallback to swiped)*; **`86`** = *Dual interface contactless chip to contact chip*; **`95`** = *ICC read – CVV data unreliable*<br><br>**Effect:** if the host mishandles these values, no positive test of this BR would catch it.<br><br>**Fix:** add at least one happy-path TC per missing code, or record an SME decision that the code is out of scope for this BR.

</td>
<td align="left" valign="top">

**Reference test case:** **TC-011613** (BR1_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Why this one:** it is the BR's first happy path; a test for a missing code would be this message with only that code changed.<br>**File:** `TD-TC-011613.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `082`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`348632195076683`**<br>• **Card Discretionary Block Data** = **`280820136098417`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0202`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`145`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is missing.** no positive TC uses POS entry modes `80`, `86`, `95` (coverage report `in_a_positive` = `01`, `02`, `05`, `07`, `10`, `79`, `82`, `90`, `91`) ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r6"></a>6

</td>
<td align="left" valign="top">

**96 scenarios with no test cases** (no TD files exist)<br>• 28 × `@SUPERMARKET-ATTENDED`<br>• 28 × `@UTILITIES-ATTENDED`<br>• 10 × `@GENERAL_RETAIL-UNATTENDED`<br>• 10 × `@HOSPITALITY-UNATTENDED`<br>• 10 × `@SUPERMARKET-UNATTENDED`<br>• 10 × `@UTILITIES-UNATTENDED`<br>Plus **22 skipped templates** whose leg is not allowed for the context<br>Source: `american_express_credit\test_cases\coverage_report.json` → `scenarios.without_test_cases`; `skips_by_reason`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(scenarios deferred / skipped)

</td>
<td align="left" valign="top">

**96 of the 182 planned scenarios (53%) produced no test cases.**<br><br>A **scenario** is a combination of card program, transaction, entry mode and merchant context. The generator planned **182** for this BR and built test cases for **86**.<br><br>**Why the others are missing:**<br>• **28 scenarios**: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **28 scenarios**: *"deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **10 scenarios**: *"deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **10 scenarios**: *"deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **10 scenarios**: *"deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **10 scenarios**: *"deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br><br>**Skipped templates** (spec-based exclusions, not gaps):<br>• 16 × *"S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)"*<br>• 6 × *"S-MCC_5542-01: a leg category is not CAT-allowed (p.83)"*<br><br>**Effect:** whole merchant contexts are untested until the SME decides.<br><br>**Fix:** get the SME decision on the deferred contexts, then regenerate.

</td>
<td align="left" valign="top">

**Example scenario (no test data):** **`TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED`**<br><br>**Step 1: Is there a TC?** No. The coverage report lists it under `scenarios.without_test_cases`, so no `TD-TC-…json` file exists.<br><br>**Step 2: Why not?** The coverage report gives the reason: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*.<br><br>**Step 3: Action.** The SME decides on the context → the generator regenerates → TCs and TDs are created.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r7"></a>7

</td>
<td align="left" valign="top">

**All 811 TCs** (rules are only checked inside other tests)<br>Source: `american_express_credit\test_cases\coverage_report.json` → `rules`:<br>• `linked_request_rules` = **497**<br>• `tested_by_own_test_case` = **0**<br>• `referenced_on_happy_paths` = **497**<br>• `response_check_rules` = **13**

</td>
<td align="left" valign="top">

**Coverage gap**<br>(no dedicated test per spec rule)

</td>
<td align="left" valign="top">

**None of the 497 request rules has its own dedicated test case.**<br><br>The generator linked **497** spec rules to the request messages of this BR. `referenced_on_happy_paths` = 497: they are checked as side conditions inside happy-path tests, and `tested_by_own_test_case` = **0**. This BR has 273 negative / boundary TCs (`negative_share` = 0.337).<br><br>**Effect:** a happy path proves that a correct message is accepted; it does not prove that a wrong one is rejected.<br><br>**Fix:** treat the rule coverage as indirect only, and add focused negative TCs for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry), each breaking **one** rule.

</td>
<td align="left" valign="top">

**Example test case:** **TC-011613** (BR1_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**File:** `TD-TC-011613.json`<br><br>**Step 1: What the TC carries.** **8 `rule_checks`**, for example:<br>• **`LEG-TXN-TYPE`**: Prompt Code positions 1-1 must be in `0` (*Appendix G Transaction Type of the leg (element 78 p.400-401)*); sent `0` ✅<br>• **`LEG-CARD-TYPE`**: Prompt Code positions 2-4 must be in `020` (*Appendix E card type (element 78 p.400-401)*); sent `020` ✅<br>• **`LEG-ENTRY-MODE`**: Table 005 positions 1-2 must be in `05` (*Appendix J PAN Entry Mode (Table 005 positions 1-2, p.638; follow-on 90 → 02)*); sent `05` ✅<br><br>**Step 2: What this proves.** Only that a **correct** value is accepted.<br><br>**Step 3: What is missing.** The coverage report counts `tested_by_own_test_case` = 0: no TC was built to break one of these rules on its own and expect the decline.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r8"></a>8

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-011636 → TD-TC-011636.step1.purchase.json, TD-TC-011636.step2.reversal.json (NEEDS_SME `f78d9afc`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (290):**<br>TC-011637, TC-011638, TC-011640<br>TC-011642 to TC-011646 (5 TCs)<br>TC-011680 to TC-011682 (3 TCs)<br>TC-011684<br>TC-011686 to TC-011690 (5 TCs)<br>TC-011698<br>TC-011721 to TC-011723 (3 TCs)<br>TC-011725<br>TC-011727 to TC-011731 (5 TCs)<br>TC-011737<br>TC-011760 to TC-011762 (3 TCs)<br>TC-011764<br>TC-011766 to TC-011770 (5 TCs)<br>TC-011798 to TC-011800 (3 TCs)<br>TC-011802<br>TC-011804 to TC-011808 (5 TCs)<br>TC-011837 to TC-011839 (3 TCs)<br>TC-011841<br>TC-011843 to TC-011847 (5 TCs)<br>TC-011877 to TC-011879 (3 TCs)<br>TC-011881<br>TC-011883 to TC-011887 (5 TCs)<br>TC-011919 to TC-011921 (3 TCs)<br>TC-011923<br>TC-011925 to TC-011929 (5 TCs)<br>TC-011935<br>TC-011942 to TC-011947 (6 TCs)<br>TC-011956 to TC-011961 (6 TCs)<br>TC-011970, TC-011972, TC-011973, TC-011976<br>TC-011980 to TC-011982 (3 TCs)<br>TC-011993, TC-011995, TC-011996, TC-011999<br>TC-012003 to TC-012005 (3 TCs)<br>TC-012011, TC-012018, TC-012020, TC-012021, TC-012024<br>TC-012026 to TC-012028 (3 TCs)<br>TC-012038, TC-012040, TC-012041, TC-012044<br>TC-012046 to TC-012048 (3 TCs)<br>TC-012058, TC-012060, TC-012061, TC-012064<br>TC-012066 to TC-012068 (3 TCs)<br>TC-012078, TC-012080, TC-012081, TC-012084<br>TC-012086 to TC-012088 (3 TCs)<br>TC-012098, TC-012100, TC-012101, TC-012104<br>TC-012106 to TC-012108 (3 TCs)<br>TC-012118, TC-012120, TC-012121, TC-012124<br>TC-012126 to TC-012128 (3 TCs)<br>TC-012138<br>TC-012140 to TC-012142 (3 TCs)<br>TC-012147 to TC-012153 (7 TCs)<br>TC-012165<br>TC-012167 to TC-012169 (3 TCs)<br>TC-012175 to TC-012182 (8 TCs)<br>TC-012184 to TC-012191 (8 TCs)<br>TC-012193 to TC-012199 (7 TCs)<br>TC-012201 to TC-012208 (8 TCs)<br>TC-012210 to TC-012216 (7 TCs)<br>TC-012218 to TC-012224 (7 TCs)<br>TC-012226 to TC-012232 (7 TCs)<br>TC-012234 to TC-012240 (7 TCs)<br>TC-012242 to TC-012244 (3 TCs)<br>TC-012246 to TC-012248 (3 TCs)<br>TC-012250, TC-012251, TC-012253, TC-012254, TC-012256, TC-012257<br>TC-012259, TC-012260, TC-012262, TC-012263, TC-012265, TC-012266<br>TC-012297, TC-012301, TC-012305, TC-012308, TC-012311, TC-012314<br>TC-012317<br>TC-012333 to TC-012339 (7 TCs)<br>TC-012341, TC-012342, TC-012347, TC-012348, TC-012353, TC-012354<br>TC-012358, TC-012359, TC-012363, TC-012364, TC-012368, TC-012370<br>TC-012373, TC-012377, TC-012380, TC-012382, TC-012385, TC-012389<br>TC-012391, TC-012394, TC-012396, TC-012399, TC-012401, TC-012404<br>TC-012406, TC-012409, TC-012411, TC-012414, TC-012416, TC-012419<br>TC-012421, TC-012425, TC-012426, TC-012431, TC-012432, TC-012436<br>TC-012437, TC-012440, TC-012441, TC-012444, TC-012445<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`C-04`

</td>
<td align="left" valign="top">

**The test case accepts several response codes or leaves the expected code open.**<br><br>The definition accepts more than one Response Code (or none) for a step. Without a verified single code the test cannot fail for the right reason; the code must come from BUYPASS or a reference run.<br><br>**Action:** An operation-specific Response Code oracle<br><br>
**Recorded reviews:** `f78d9afc`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<American_Express_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 14](<American_Express_Credit_Defect_Demo_Sheet.md#d14>) · [easy-read card 8](<American_Express_Credit_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011636** (BR1_TS1_TC26)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-011636.step1.purchase.json`, `TD-TC-011636.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Expected Response Code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-011636.step1.purchase.json, TD-TC-011636.step2.reversal.json. ⚠️<br><br>**Step 4: Action.** An operation-specific Response Code oracle

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r9"></a>9

</td>
<td align="left" valign="top">

**1 reviewed TC** (7 results)<br>TC-011854 → TD-TC-011854.json (NEEDS_SME `28c461d7`, NEEDS_SME `daa1ff12`, NEEDS_SME `454be6a7`, NEEDS_SME `7d8a333e`, NEEDS_SME `c925beee`, NEEDS_SME `3b8614a3`, NEEDS_SME `d49967e8`)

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
**Recorded reviews:** `28c461d7` · `daa1ff12` · `454be6a7` · `7d8a333e` · `c925beee` · `3b8614a3` · `d49967e8`; **NEEDS_SME** 7; confidence `medium` 7<br>**Detailed report:** [technical sheet, AI review](<American_Express_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011854** (BR1_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-011854.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Request I-049/18; response K-034`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; gating sub-table 18 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-011854.json and its sidecar. The request lacks Table 049 sub-table 18, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Check a returned Table 034 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r10"></a>10

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-012458 → TD-TC-012458.json (NEEDS_SME `d909ca03`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (4):**<br>TC-012459 → TD-TC-012459.json<br>TC-012460 → TD-TC-012460.json<br>TC-012463 → TD-TC-012463.json<br>TC-012464 → TD-TC-012464.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`D-13`

</td>
<td align="left" valign="top">

**Chip-read requests carry only a 4-digit expiry, and the compendium does not define chip card data.**<br><br>The requests are chip, contactless or partial-track reads whose card data is only 4 digits. The basis rules describe Track 2 parsing of a swipe and the keyed expiry, so no chip card-data layout is invented.<br><br>**Action:** Resolve the card-data layout against the actual source card data<br><br>**Specification check:**<br>
**ELEM-A-RULE-010** (compendium p.79) [AI review]: "Track 2 swipe → data between sentinels split at =" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=79>)<br><br>
**Recorded reviews:** `d909ca03`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<American_Express_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 2](<American_Express_Credit_Defect_Demo_Sheet.md#d2>) · [easy-read card 4](<American_Express_Credit_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012458** (BR1_TS147_TC1)<br>**Name:** *"BUYPASS ATL105 American Express Credit SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Prompt Code omitted → declined"*<br>**Goal:** Required field Prompt Code omitted<br>**File:** `TD-TC-012458.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Step 1 Segment 100 -> CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0330; Table 005=051` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-012458.json (line 12) and the sidecar. The request is a contact chip test (Table 005 = 051, a negative test: Required field Prompt Code omitted). The basis rules describe Track 2 parsing of a swipe and the keyed expiry; they do not directly define this card-data content, so no layout is invented. ⚠️<br><br>**Step 4: Action.** Resolve the card-data layout against the actual source card data

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r11"></a>11

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-011634 → TD-TC-011634.json (NEEDS_SME `dcdb606a`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The Incremental Authorization transaction number is still a client / simulator value.**<br><br>Table 082 carries an awaited client value. A single original request with a provisional value cannot show that the number is unique per terminal or that it is repeated on every follow-on of the series.<br><br>**Action:** Unique TTN per open original IA; retained across its series<br><br>**Specification check:**<br>
**VARINFO-RULE-196** (compendium p.263) [AI review]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=263>)<br><br>
**Recorded reviews:** `dcdb606a`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<American_Express_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011634** (BR1_TS1_TC24)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-011634.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 111 -> Table 082`<br><br>**Step 2: What the test data sends / setup.** `1610; awaiting_client_value` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-011634.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. ⚠️<br><br>**Step 4: Action.** Unique TTN per open original IA; retained across its series

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r12"></a>12

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-011854 → TD-TC-011854.json (NEEDS_SME `25a82243`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (96):**<br>TC-011856 to TC-011859 (4 TCs)<br>TC-011861 to TC-011864 (4 TCs)<br>TC-011868 to TC-011890 (23 TCs)<br>TC-011892 to TC-011895 (4 TCs)<br>TC-011950 to TC-011964 (15 TCs)<br>TC-012093 to TC-012112 (20 TCs)<br>TC-012160 to TC-012174 (15 TCs)<br>TC-012226 to TC-012233 (8 TCs)<br>TC-012262 to TC-012264 (3 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-01`

</td>
<td align="left" valign="top">

**The expiry format for stored credentials (entry mode 10) is not stated in ATL105.**<br><br>The requests use stored-credential entry mode 10. The only expiry-format rule read (MMYY) is for manually keyed cards and cannot decide the stored-credential layout.<br><br>**Action:** Clarify the expiry format for stored credentials<br><br>**Specification check:**<br>
**ELEM-A-RULE-036** (compendium p.80) [AI review]: "Manually keyed card → expiration date MMYY in No. 12" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=80>)<br><br>
**Recorded reviews:** `25a82243`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<American_Express_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 9](<American_Express_Credit_Defect_Demo_Sheet.md#d9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011854** (BR1_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-011854.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 100 -> CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0329` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-011854.json. The opened request uses stored-credential entry mode 10, not manual entry. The cited MMYY rule is conditional on manually keyed cards and cannot decide the stored-credential layout. ⚠️<br><br>**Step 4: Action.** Clarify the expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r13"></a>13

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-011983 → TD-TC-011983.step1.auth-only.json, TD-TC-011983.step2.completion.json, TD-TC-011983.step3.totals.json (NEEDS_SME `e94bd05d`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (9):**<br>TC-012006 → TD-TC-012006.step1.auth-only.json, TD-TC-012006.step2.completion.json, TD-TC-012006.step3.totals.json<br>TC-012029 → TD-TC-012029.step1.auth-only.json, TD-TC-012029.step2.completion.json, TD-TC-012029.step3.totals.json<br>TC-012049 → TD-TC-012049.step1.auth-only.json, TD-TC-012049.step2.completion.json, TD-TC-012049.step3.totals.json<br>TC-012069 → TD-TC-012069.step1.auth-only.json, TD-TC-012069.step2.completion.json, TD-TC-012069.step3.totals.json<br>TC-012089 → TD-TC-012089.step1.auth-only.json, TD-TC-012089.step2.completion.json, TD-TC-012089.step3.totals.json<br>TC-012109 → TD-TC-012109.step1.auth-only.json, TD-TC-012109.step2.completion.json, TD-TC-012109.step3.totals.json<br>TC-012129 → TD-TC-012129.step1.auth-only.json, TD-TC-012129.step2.completion.json, TD-TC-012129.step3.totals.json<br>TC-012143 → TD-TC-012143.step1.moto-auth-only.json, TD-TC-012143.step2.completion.json, TD-TC-012143.step3.totals.json<br>TC-012170 → TD-TC-012170.step1.moto-auth-only.json, TD-TC-012170.step2.completion.json, TD-TC-012170.step3.totals.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-02`

</td>
<td align="left" valign="top">

**The AO bucket after an Authorization Only flow is not settled.**<br><br>The grand total excludes the AO category, but the rules read do not settle a separate AO bucket after the flow; the arithmetic finding of the same flow is reviewed separately.<br><br>**Action:** Clarify the AO bucket treatment after the flow<br><br>**Specification check:**<br>
**CODE-RULE-053** (compendium p.292) [AI review]: "Grand total excludes AO, SV1, SV3, SV4, HD" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=292>)<br><br>
**Recorded reviews:** `e94bd05d`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<American_Express_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 13](<American_Express_Credit_Defect_Demo_Sheet.md#d13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011983** (BR1_TS11_TC20)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-011983.step1.auth-only.json`, `TD-TC-011983.step2.completion.json`, `TD-TC-011983.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Segment 105 -> AO bucket`<br><br>**Step 2: What the test data sends / setup.** `TE  ` ⚠️<br><br>**Step 3: Conclusion.** Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-011983.step1.auth-only.json, TD-TC-011983.step2.completion.json, TD-TC-011983.step3.totals.json. ⚠️<br><br>**Step 4: Action.** Clarify the AO bucket treatment after the flow

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r14"></a>14

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-012136 → TD-TC-012136.step1.moto-auth-only.json, TD-TC-012136.step2.completion.json (NEEDS_SME `72f2557b`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (9):**<br>TC-012137 → TD-TC-012137.step1.moto-auth-only.json, TD-TC-012137.step2.completion.json<br>TC-012139 → TD-TC-012139.step1.moto-auth-only.json, TD-TC-012139.step2.completion.json<br>TC-012143 → TD-TC-012143.step1.moto-auth-only.json, TD-TC-012143.step2.completion.json, TD-TC-012143.step3.totals.json<br>TC-012145 → TD-TC-012145.step1.moto-auth-only.json, TD-TC-012145.step2.completion.json<br>TC-012163 → TD-TC-012163.step1.moto-auth-only.json, TD-TC-012163.step2.completion.json<br>TC-012164 → TD-TC-012164.step1.moto-auth-only.json, TD-TC-012164.step2.completion.json<br>TC-012166 → TD-TC-012166.step1.moto-auth-only.json, TD-TC-012166.step2.completion.json<br>TC-012170 → TD-TC-012170.step1.moto-auth-only.json, TD-TC-012170.step2.completion.json, TD-TC-012170.step3.totals.json<br>TC-012172 → TD-TC-012172.step1.moto-auth-only.json, TD-TC-012172.step2.completion.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-05`

</td>
<td align="left" valign="top">

**The Mail/Phone completion transaction type needs BUYPASS confirmation.**<br><br>The completion of a Mail/Phone Authorization Only is sent with Transaction Type 6; no rule read decides the completion code, so no other code is substituted.<br><br>**Action:** BUYPASS-confirmed Mail/Phone completion Transaction Type<br><br>
**Recorded reviews:** `72f2557b`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<American_Express_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 7](<American_Express_Credit_Defect_Demo_Sheet.md#d7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012136** (BR1_TS19_TC4)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Authorization Only → Mail/Phone Purchase with Sequence Number not matching the original → declined<br>**File:** `TD-TC-012136.step1.moto-auth-only.json`, `TD-TC-012136.step2.completion.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 -> PromptCode`<br><br>**Step 2: What the test data sends / setup.** `6020` ⚠️<br><br>**Step 3: Conclusion.** Opened both Mail/Phone requests and sidecars. The completion step sends Transaction Type 6; the worklist names the completion-code choice as unresolved and no compendium rule read here decides it, so no other code is substituted. Files opened: TD-TC-012136.step1.moto-auth-only.json, TD-TC-012136.step2.completion.json. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed Mail/Phone completion Transaction Type

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r15"></a>15

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-011983 → TD-TC-011983.step1.auth-only.json, TD-TC-011983.step2.completion.json, TD-TC-011983.step3.totals.json (NEEDS_SME `2148dd3b`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (33):**<br>TC-011968, TC-011969<br>TC-011971 to TC-011975 (5 TCs)<br>TC-011978, TC-011979, TC-011986, TC-011991, TC-011992<br>TC-011994 to TC-011998 (5 TCs)<br>TC-012001, TC-012002, TC-012006, TC-012009<br>TC-012369 to TC-012372 (4 TCs)<br>TC-012375, TC-012376<br>TC-012381 to TC-012384 (4 TCs)<br>TC-012387, TC-012388<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-05`

</td>
<td align="left" valign="top">

**Chip data on an EMV completion: the requirement is to be confirmed.**<br><br>The completion of an EMV authorization carries no chip-data segment; no compendium rule read decides this completion-specific requirement.<br><br>**Action:** BUYPASS-confirmed chip-data requirements for this EMV completion<br><br>
**Recorded reviews:** `2148dd3b`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<American_Express_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 11](<American_Express_Credit_Defect_Demo_Sheet.md#d11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011983** (BR1_TS11_TC20)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-011983.step1.auth-only.json`, `TD-TC-011983.step2.completion.json`, `TD-TC-011983.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Step 2 -> Segment 130`<br><br>**Step 2: What the test data sends / setup.** `(absent)` ⚠️<br><br>**Step 3: Conclusion.** Opened the original EMV request, the completion and their sidecars. The completion carries no chip-data segment; the worklist supplies no compendium basis that decides this completion-specific requirement. Files opened: TD-TC-011983.step1.auth-only.json, TD-TC-011983.step2.completion.json, TD-TC-011983.step3.totals.json. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed chip-data requirements for this EMV completion

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r16"></a>16

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-012181 → TD-TC-012181.step1.return.json, TD-TC-012181.step2.totals.json (NEEDS_SME `2f7aea40`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (7):**<br>TC-012190 → TD-TC-012190.step1.return.json, TD-TC-012190.step2.totals.json<br>TC-012199 → TD-TC-012199.step1.return.json, TD-TC-012199.step2.totals.json<br>TC-012208 → TD-TC-012208.step1.return.json, TD-TC-012208.step2.totals.json<br>TC-012216 → TD-TC-012216.step1.return.json, TD-TC-012216.step2.totals.json<br>TC-012224 → TD-TC-012224.step1.return.json, TD-TC-012224.step2.totals.json<br>TC-012232 → TD-TC-012232.step1.return.json, TD-TC-012232.step2.totals.json<br>TC-012240 → TD-TC-012240.step1.return.json, TD-TC-012240.step2.totals.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-06`

</td>
<td align="left" valign="top">

**ATL105 does not define the sign of a negative totals amount after a return.**<br><br>A Merchandise Return reduces the dollar total; no signed representation of a negative amount is defined and the sidecars await the device totals.<br><br>**Action:** BUYPASS-confirmed encoding of a negative amount after the return<br><br>**Specification check:**<br>
**CODE-RULE-052** (compendium p.292) [AI review]: "Merchandise Return +count/−amount" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=292>)<br><br>
**Recorded reviews:** `2f7aea40`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<American_Express_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 16](<American_Express_Credit_Defect_Demo_Sheet.md#d16>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012181** (BR1_TS21_TC8)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-012181.step1.return.json`, `TD-TC-012181.step2.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Segment 105 -> totals`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-012181.step1.return.json, TD-TC-012181.step2.totals.json. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed encoding of a negative amount after the return

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r17"></a>17

</td>
<td align="left" valign="top">

**42 TCs** (validator rule `PARTIAL_APPROVAL_PRECONDITION`)<br>TC-011638, TC-011639, TC-011682, TC-011683, TC-011723, TC-011724<br>TC-011762, TC-011763, TC-011800, TC-011801, TC-011839, TC-011840<br>TC-011879, TC-011880, TC-011921, TC-011922, TC-011976, TC-011977<br>TC-011999, TC-012000, TC-012024, TC-012025, TC-012044, TC-012045<br>TC-012064, TC-012065, TC-012084, TC-012085, TC-012104, TC-012105<br>TC-012124, TC-012125, TC-012373, TC-012374, TC-012385, TC-012386<br>TC-012399, TC-012400, TC-012409, TC-012410, TC-012419, TC-012420<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME confirmation**<br>(Other points to confirm)<br>`S-05`

</td>
<td align="left" valign="top">

**A partial approval needs a client test card with a balance below the amount.**<br><br>**What the validator reports:**<br>• Step 1 needs a partial-approval test card: Step 1 expects Response Code F (partial approval). BUYPASS returns F only when Partial Approval Indicator 1 is sent and the network approves less than the $15.00 requested, so the test needs a card whose available balance is below $15.00.<br><br>**How to check:** See finding text.<br><br>**Action:**<br>• Client to supply a partial-approval test card or simulator trigger (the test case is already 'needs_client_input').<br><br>
**Detailed report:** [technical sheet, Defect 11](<American_Express_Credit_Defect_Demo_Sheet.md#d11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011638** (BR1_TS1_TC28)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved"*<br>**Goal:** Valid flow: Purchase/Capture partially approved → Purchase Reversal for the approved amount<br>**File:** `TD-TC-011638.step1.purchase.json`, `TD-TC-011638.step2.void.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-011638.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`082`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`345548675598132`**<br>• **Card Discretionary Block Data** = **`300520121179636`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0202`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`145`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-011638.step2.void.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`076`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `020`<br>• **Account Number** = **`345548675598132`**<br>• **Card Discretionary Block Data** = **`3005`**<br>• **Nonfuel Amount** = **`750`**<br>• **Approval Number** = **`OFQP1E`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** Step 1 needs a partial-approval test card ⚠️<br>• **Where** = `test case step 1 expected Response Code`<br>• **Actual** = `F` ⚠️<br>• **Expected** = Client to supply a partial-approval test card or simulator trigger (the test case is already 'needs_client_input').<br><br>**Why:** Step 1 expects Response Code F (partial approval). BUYPASS returns F only when Partial Approval Indicator 1 is sent and the network approves less than the $15.00 requested, so the test needs a card whose available balance is below $15.00.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r18"></a>18

</td>
<td align="left" valign="top">

**809 TCs** (validator rule `TERMINAL_PLACEHOLDER`)<br>TC-011613 to TC-011699 (87 TCs)<br>TC-011701 to TC-011704 (4 TCs)<br>TC-011706 to TC-011709 (4 TCs)<br>TC-011713 to TC-011717 (5 TCs)<br>TC-011719 to TC-011738 (20 TCs)<br>TC-011740 to TC-011743 (4 TCs)<br>TC-011745 to TC-011748 (4 TCs)<br>TC-011752 to TC-011756 (5 TCs)<br>TC-011758 to TC-011776 (19 TCs)<br>TC-011778 to TC-011781 (4 TCs)<br>TC-011783 to TC-011786 (4 TCs)<br>TC-011790 to TC-011794 (5 TCs)<br>TC-011796<br>TC-011798 to TC-011815 (18 TCs)<br>TC-011817 to TC-011820 (4 TCs)<br>TC-011822 to TC-011825 (4 TCs)<br>TC-011829 to TC-011833 (5 TCs)<br>TC-011835<br>TC-011837 to TC-011854 (18 TCs)<br>TC-011856 to TC-011859 (4 TCs)<br>TC-011861 to TC-011864 (4 TCs)<br>TC-011868 to TC-011890 (23 TCs)<br>TC-011892 to TC-011895 (4 TCs)<br>TC-011897<br>TC-011899 to TC-011902 (4 TCs)<br>TC-011904 to TC-011907 (4 TCs)<br>TC-011911 to TC-011915 (5 TCs)<br>TC-011917<br>TC-011919 to TC-012449 (531 TCs)<br>TC-012451<br>TC-012453 to TC-012455 (3 TCs)<br>TC-012457 to TC-012464 (8 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Terminal Identifier is a generated placeholder)<br>`I-01`

</td>
<td align="left" valign="top">

**The Terminal Identifier is a generated placeholder, yet the test cases are marked ready.**<br><br>**What the validator reports:**<br>• The Terminal Identifier is a placeholder: The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.<br><br>**BA explanation:** *"Every request uses a made-up terminal. BUYPASS only accepts terminals it has set up, so these tests cannot run until the real Terminal ID is supplied - and they should not be 'ready' until then."*<br><br>**Expected:** Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.<br><br>**How to check:** merchant_provenance = placeholder; flags MERCHANT_PLACEHOLDER.<br><br>**Action:**<br>• Client / BUYPASS supply the real Terminal Identifier of the merchant's terminal; every step uses it and the Segment 100 length is recalculated.<br>• A test case with a placeholder terminal has a status other than 'ready'.<br>• A regression check flags 'ready' test cases whose merchant is a placeholder.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "The Terminal Identifier must be assigned by and set up at BUYPASS." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code)." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br><br>
**Detailed report:** [technical sheet, Defect 4](<American_Express_Credit_Defect_Demo_Sheet.md#d4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011613** (BR1_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-011613.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `082`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`348632195076683`**<br>• **Card Discretionary Block Data** = **`280820136098417`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`** ⚠️<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0202`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`145`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is awaited.** The Terminal Identifier is a placeholder ⚠️<br>• **Where** = `Standard Message Data Segment -> TerminalIdentifier (every step)`<br>• **Actual** = `JX41894821001` ⚠️<br>• **Expected** = Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location.<br><br>**Why:** The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r19"></a>19

</td>
<td align="left" valign="top">

**241 TCs** (validator rules: `EMV_CA_CHECKSUM_SAMPLE` 241, `EMV_PLACEHOLDER_CRYPTO` 241, `EMV_CONTACTLESS_TEMPLATE` 123)<br>TC-011613 to TC-011697 (85 TCs)<br>TC-011965 to TC-012010 (46 TCs)<br>TC-012175 to TC-012192 (18 TCs)<br>TC-012242 to TC-012249 (8 TCs)<br>TC-012268 to TC-012271 (4 TCs)<br>TC-012282 to TC-012285 (4 TCs)<br>TC-012296 to TC-012303 (8 TCs)<br>TC-012319 to TC-012322 (4 TCs)<br>TC-012333, TC-012334<br>TC-012340 to TC-012351 (12 TCs)<br>TC-012367 to TC-012390 (24 TCs)<br>TC-012423 to TC-012434 (12 TCs)<br>TC-012447 to TC-012449 (3 TCs)<br>TC-012451<br>TC-012453 to TC-012455 (3 TCs)<br>TC-012457 to TC-012461 (5 TCs)<br>TC-012463, TC-012464<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(EMV chip data is generated, not from a card / simulator)<br>`I-04`

</td>
<td align="left" valign="top">

**EMV chip data is generated, not captured from a card or simulator.**<br><br>**What the validator reports:**<br>• The CA Public Key File Checksum is a sample value: The format is right (25 digits), but the value must be the checksum received in the device's last CA Public Key File Load; the test case marks it as a configured test-data value.<br>• Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders: ATL105 requires the exact values from the card-to-terminal interface; generated values cannot be authenticated by the issuer.<br>• Contactless chip data reuses the contact tag set: The contactless request carries the same tags as the contact requests and no contactless-specific tag (9F6E, 9F6D, 9F7C, 9F66). ATL105 Appendix R lists an example only, so this cannot be decided from the spec.<br><br>**BA explanation:** *"Cryptogram, counters and terminal results in the chip data are generated values. The issuer cannot validate them, so the test needs chip data from the client's test card or simulator."*<br><br>**Expected:** Confirm the checksum of the host's current CA Public Key file before execution. Produce the chip data with a card simulator / HSM before execution.<br><br>**How to check:** See the EMV finding text in the guide / sheet.<br><br>**Action:**<br>• Element 190 comes from the client's test card or simulator; the CA Public Key checksum comes from the current key load.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.470** (printed 13-137), Element 187 CA Public Key File Checksum (Chapter 13): "Once received, the checksum must be used for all subsequent EMV transaction requests from this device." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=470>)<br>
**ATL105 2026-3, PDF p.471** (printed 13-138), Element 190 EMV Chip Data (Chapter 13): "All data elements must contain the exact values that were present on the card to terminal interface." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=471>)<br>
**ATL105 2026-3, PDF p.690** (printed Appendix R-1), Appendix R. EMV Chip Data Example: "The below table does not contain complete list of tags." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=690>)<br><br>
**Detailed report:** [technical sheet, Defect 8](<American_Express_Credit_Defect_Demo_Sheet.md#d8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011613** (BR1_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-011613.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `082`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`348632195076683`**<br>• **Card Discretionary Block Data** = **`280820136098417`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0202`.** ⚠️<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`145`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is awaited.** The CA Public Key File Checksum is a sample value ⚠️<br>• **Where** = `EMV Request Data Segment -> CAPublicKeyFileChecksum (every EMV request)`<br>• **Actual** = `2012091700000100000102171` ⚠️<br>• **Expected** = Confirm the checksum of the host's current CA Public Key file before execution.<br><br>**Why:** The format is right (25 digits), but the value must be the checksum received in the device's last CA Public Key File Load; the test case marks it as a configured test-data value.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r20"></a>20

</td>
<td align="left" valign="top">

**74 TCs** (validator rule `TOTALS_VERSION_PLACEHOLDER`)<br>TC-011646, TC-011647, TC-011690, TC-011691, TC-011731, TC-011732<br>TC-011770, TC-011771, TC-011808, TC-011809, TC-011847, TC-011848<br>TC-011887, TC-011888, TC-011929, TC-011930, TC-011947, TC-011948<br>TC-011961, TC-011962<br>TC-011982 to TC-011984 (3 TCs)<br>TC-012005 to TC-012007 (3 TCs)<br>TC-012028 to TC-012030 (3 TCs)<br>TC-012048 to TC-012050 (3 TCs)<br>TC-012068 to TC-012070 (3 TCs)<br>TC-012088 to TC-012090 (3 TCs)<br>TC-012108 to TC-012110 (3 TCs)<br>TC-012128 to TC-012130 (3 TCs)<br>TC-012142 to TC-012144 (3 TCs)<br>TC-012169 to TC-012171 (3 TCs)<br>TC-012180, TC-012181, TC-012189, TC-012190, TC-012198, TC-012199<br>TC-012207, TC-012208, TC-012215, TC-012216, TC-012223, TC-012224<br>TC-012231, TC-012232, TC-012239, TC-012240, TC-012243, TC-012247<br>TC-012251, TC-012254, TC-012257, TC-012260, TC-012263, TC-012266<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Totals Request device versions are generated placeholders)<br>`I-05`

</td>
<td align="left" valign="top">

**Totals Request device versions are generated placeholders.**<br><br>**What the validator reports:**<br>• The device version fields of the Totals Request are generated values: ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.<br><br>**Expected:** Use the versions of the certified device that runs the test.<br><br>**How to check:** Hardware/Software/Firmware Version hold random strings.<br><br>**Action:**<br>• Client to supply the versions of the certified device.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.379** (printed 13-46), Element 43 Hardware Version (Chapter 13): "Fixed length of four or eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=379>)<br>
**ATL105 2026-3, PDF p.407** (printed 13-74), Element 96 Software Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=407>)<br>
**ATL105 2026-3, PDF p.377** (printed 13-44), Element 39 Firmware Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=377>)<br><br>
**Detailed report:** [technical sheet, Defect 12](<American_Express_Credit_Defect_Demo_Sheet.md#d12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011646** (BR1_TS1_TC36)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-011646.step1.purchase.json`, `TD-TC-011646.step2.reversal.json`, `TD-TC-011646.step3.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-011646.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`082`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`348887262171482`**<br>• **Card Discretionary Block Data** = **`320320114343564`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0202`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`145`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-011646.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`077`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `020`<br>• **Account Number** = **`348887262171482`**<br>• **Card Discretionary Block Data** = **`3203`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`V0ABGC`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-011646.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`084`** ⚠️<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br><br>**What is awaited.** The device version fields of the Totals Request are generated values ⚠️<br>• **Where** = `TD-TC-011646.step3.totals.json -> Totals Data Segment`<br>• **Actual** = `0COF8WDJ, H6DBYK5N, H8J4239U` ⚠️<br>• **Expected** = Use the versions of the certified device that runs the test.<br><br>**Why:** ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r21"></a>21

</td>
<td align="left" valign="top">

**101 TCs** (validator rule `KB_DECLARED_STAND_IN`)<br>Reviewed by the AI: TC-011654 (CONFIRMED `f1a3829f`), TC-011648 (CONFIRMED `1daf1bec`)<br>TC-011648, TC-011654, TC-011677, TC-011696, TC-011733, TC-011736<br>TC-011772, TC-011775, TC-011810, TC-011813, TC-011849, TC-011852<br>TC-011892, TC-011931, TC-011934, TC-011949, TC-011963, TC-011986<br>TC-011987, TC-012009, TC-012010, TC-012031, TC-012032, TC-012051<br>TC-012052, TC-012071, TC-012072, TC-012091, TC-012092, TC-012111<br>TC-012112, TC-012131, TC-012132<br>TC-012145 to TC-012153 (9 TCs)<br>TC-012172, TC-012173, TC-012183, TC-012192, TC-012200, TC-012209<br>TC-012217, TC-012225, TC-012233, TC-012241, TC-012245, TC-012249<br>TC-012252, TC-012255, TC-012258, TC-012261, TC-012264, TC-012267<br>TC-012269, TC-012271, TC-012273, TC-012275, TC-012277, TC-012279<br>TC-012281, TC-012283, TC-012285, TC-012287, TC-012289, TC-012291<br>TC-012293, TC-012295, TC-012299, TC-012303, TC-012306, TC-012309<br>TC-012312, TC-012315, TC-012318, TC-012320, TC-012322, TC-012324<br>TC-012326, TC-012328, TC-012330, TC-012332, TC-012345, TC-012351<br>TC-012356, TC-012361, TC-012366, TC-012378, TC-012390, TC-012402<br>TC-012412, TC-012422<br>TC-012458 to TC-012460 (3 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value))<br>`I-12`

</td>
<td align="left" valign="top">

**Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value).**<br><br>**What the validator reports:**<br>• Declared stand-in (awaiting_client_value): Account Number: Declared stand-in: test_data_meta/TD-TC-011654.meta.json lists AccountNumber = '340553249610608' as awaiting_client_value (replaced by client outcome test card (config/test_data/issuer_outcome_profiles.json)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '340553249610608'.<br><br>**Why it matters:** Declared stand-in: test_data_meta/TD-TC-012458.meta.json lists AccountNumber = '344702613570775' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '344702613570775'.<br><br>**Expected:** Client to supply the value; recalculate the segment length when it is filled in.<br><br>**How to check:** Open the step's test_data_meta/&lt;file&gt;.meta.json: valueSubstitutions lists the field with kind awaiting_client_value; the test case lists it in awaiting_inputs.<br><br>**Action:**<br>• Client to supply the value; recalculate the segment length when it is filled in.<br><br>**AI review:** **CONFIRMED** for TC-011654 (`f1a3829f`): Opened TD-TC-011654.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.; **CONFIRMED** for TC-011648 (`1daf1bec`): Opened TD-TC-011648.json (line 16) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.<br><br>
**Detailed report:** [technical sheet, Defect 10](<American_Express_Credit_Defect_Demo_Sheet.md#d10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011654** (BR1_TS1_TC44)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** Response / oracle check: Purchase/Capture → declined (issuer decline)<br>**File:** `TD-TC-011654.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `082`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`340553249610608`** ⚠️<br>• **Card Discretionary Block Data** = **`290320112751239`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0202`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`145`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is awaited.** Declared stand-in (awaiting_client_value): Account Number ⚠️<br>• **Where** = `TD-TC-011654.json -> Standard Message Data Segment -> AccountNumber`<br>• **Actual** = `340553249610608` ⚠️<br>• **Expected** = Client to supply the value; recalculate the segment length when it is filled in.<br><br>**Why:** Declared stand-in: test_data_meta/TD-TC-011654.meta.json lists AccountNumber = '340553249610608' as awaiting_client_value (replaced by client outcome test card (config/test_data/issuer_outcome_profiles.json)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '340553249610608'.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r22"></a>22

</td>
<td align="left" valign="top">

**All 811 TCs** by status (`status` field in `test_cases.jsonl`):<br>• **`pending_sme`**: **132**<br>• **`needs_client_input`**: **590**<br>• **`requires_review`**: **84**<br>• **`blocked_verification`**: **2** (TC-011720, TC-011759)<br>• **`ready`**: **3** (TC-012450, TC-012452, TC-012453)<br><br>Scenario mapping (`requirements_scenarios\business_scenarios.json`): `valid` 143, `unconfirmed` 32, `spec_implied` 7; open SME questions: 9<br><br>Validator result: FAIL 810 · REVIEW 1

</td>
<td align="left" valign="top">

**Execution readiness blocker**

</td>
<td align="left" valign="top">

**Only 3 of 811 test cases are marked ready to run.**<br><br>The generator gives every TC a **status**:<br>• **`pending_sme`** (132): the TC's scenario is not confirmed (`scenario_status` = `unconfirmed` on 132 TCs, `requires_sme` = true on 132). The generator's mapping of this BR's dimension pairs waits for an SME answer: `open_pair_questions.json` lists **9** questions (`txn_category-entry_mode` 8, `program-entry_mode` 1).<br>• **`needs_client_input`** (590): waiting for client values (rows 18-21).<br>• **`requires_review`** (84): a reviewer must check the TC before it runs.<br>• **`blocked_verification`** (2): the generator's own verification failed, e.g. TC-011720: *"FORMAT_INVALID: 1 sent value(s) outside their element's character type / length (TC-011720 Card Discretionary Block Data='TEST/CARDHOLDER^28081013' (AN, max 51))"*.<br>• **`ready`** (3): TC-012450, TC-012452, TC-012453.<br><br>**Client inputs named in the TCs** (`awaiting_inputs`, TCs that name them):<br>• Terminal Identifier registered with BUYPASS (the merchant is a placeholder): 624<br>• Segment 114 client capability: Does the merchant send SKU data?: 184<br>• Segment 153 client capability: Is the merchant entitled to First Data provisioned Network Tokens?: 184<br>• Segment 104 client capability: Purchase-card (commercial) test card and the merchant's purchase-card data (Purchase Code, tax/freight/duty, ship-to).: 132<br>• Segment 108 client capability: Loyalty program data (loyalty card / unit of work) for loyalty-with-payment tests.: 132<br>• Segment 123 SME decision: SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized' (MasterCard Token / DSRP / Visa TAVV), making Segment 123 re…: 91<br><br>**SME notes in the TCs** (`conformance_notes`): *"American Express default track is Track 1 (p.81, p.94); Track 2 is sent (allowed when Track 1 cannot be read) - Track 1 variant pending SME "* (523 TCs)<br><br>**Effect:** the run set is generated and validated, but almost none of it can be executed yet.<br><br>**Action:** the SME answers the open mapping questions (unblocks the `pending_sme` TCs), the client supplies the awaited values (rows 18-21), and the generator rechecks the blocked TCs.

</td>
<td align="left" valign="top">

**Test case:** **TC-012450** (BR1_TS21_TC1), a `ready` TC<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return required Standard Message Data Segment omitted → declined"*<br>**Goal:** required segment 100 Standard Message Data Segment omitted<br>**File:** `TD-TC-012450.json`, status `ready`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 3: Segment 130 (EMV Request), Length `0202`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`145`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Why it is ready.**<br>• `status` = `ready` ✅ - the only status that can run as delivered<br>• Test type: `Single rule broken`, polarity `Negative`; `scenario_status` = `valid`<br>• `awaiting_inputs`: none - no client value to wait for ✅<br>• Contrast: the BR's first happy path TC-011613 is `needs_client_input`, awaiting *"Terminal Identifier of merchant M01 registered with the host (merchants.json terminal_id); JX41894821001 is a same-layout generated value"* ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r23"></a>23

</td>
<td align="left" valign="top">

**808 TCs** affected; **1,546 findings** (no test-data change for the rejected examples)<br>Validator rule → findings / TCs:<br>• `FIELD_2` (D-09/D-11) → 1,327 / 808<br>• `FIELD_105_13` (D-11) → 54 / 54<br>• `COF_INDICATORS_MISSING` (D-09/D-11) → 165 / 97

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(rules written for MasterCard Credit)

</td>
<td align="left" valign="top">

**The validator applies MasterCard Credit rules to this credit BR, so these findings do not fit the card family under test.**<br><br>Validator result of this BR: FAIL 810 of 811 TCs (MasterCard Credit itself: FAIL 34 of 839). The rules concerned:<br>• **`FIELD_2`** expects the MasterCard account range 51-55 / 2221-2720 on every card (row 24)<br>• **`FIELD_105_13`** expects the CC (MasterCard / Visa) bucket on every Totals Request (row 26)<br>• **`COF_INDICATORS_MISSING`** expects the MasterCard MIT/CIT table (Table 056 sub-table 09) on credential-on-file requests (row 25)<br><br>**Review:** the AI review rejected the reviewed example of each rule (rows named above). The other findings of the same rules were not reviewed one by one; they stay listed in the easy-read sheet. This is a validator limitation, not proof that every listed request is correct.<br><br>**Action (framework owners):** make these rules network-aware before the next run. **Don't raise them as test-data defects** without checking the card family's own rules.

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** network-specific validation<br><br>**Step 1: Which rules?** The 3 validator rules in column 2. ⚠️<br><br>**Step 2: What was checked.** One reviewed example per rule, rejected with the evidence in its own row.<br><br>**Step 3: What is missing.** The other findings of those rules were not reviewed one by one.<br><br>**Step 4: Action.** Read the rows named in the description, then check the remaining TCs of a rule only if the rule is made network-aware.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r24"></a>24

</td>
<td align="left" valign="top">

**4 reviewed TCs**<br>TC-011628 → TD-TC-011628.step1.purchase.json, TD-TC-011628.step2.reversal.json (REJECTED `b570a9d5`)<br>TC-011613 → TD-TC-011613.json (REJECTED `284d7007`)<br>TC-011654 → TD-TC-011654.json (REJECTED `bf2ef3bb`)<br>TC-012147 → TD-TC-012147.json (REJECTED `d90e3162`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (804):**<br>TC-011614 to TC-011627 (14 TCs)<br>TC-011629 to TC-011653 (25 TCs)<br>TC-011655 to TC-011699 (45 TCs)<br>TC-011701 to TC-011704 (4 TCs)<br>TC-011706 to TC-011709 (4 TCs)<br>TC-011713 to TC-011717 (5 TCs)<br>TC-011719 to TC-011738 (20 TCs)<br>TC-011740 to TC-011743 (4 TCs)<br>TC-011745 to TC-011748 (4 TCs)<br>TC-011752 to TC-011756 (5 TCs)<br>TC-011758 to TC-011776 (19 TCs)<br>TC-011778 to TC-011781 (4 TCs)<br>TC-011783 to TC-011786 (4 TCs)<br>TC-011790 to TC-011794 (5 TCs)<br>TC-011796<br>TC-011798 to TC-011815 (18 TCs)<br>TC-011817 to TC-011820 (4 TCs)<br>TC-011822 to TC-011825 (4 TCs)<br>TC-011829 to TC-011833 (5 TCs)<br>TC-011835<br>TC-011837 to TC-011854 (18 TCs)<br>TC-011856 to TC-011859 (4 TCs)<br>TC-011861 to TC-011864 (4 TCs)<br>TC-011868 to TC-011890 (23 TCs)<br>TC-011892 to TC-011895 (4 TCs)<br>TC-011897<br>TC-011899 to TC-011902 (4 TCs)<br>TC-011904 to TC-011907 (4 TCs)<br>TC-011911 to TC-011915 (5 TCs)<br>TC-011917<br>TC-011919 to TC-012146 (228 TCs)<br>TC-012148 to TC-012449 (302 TCs)<br>TC-012451 to TC-012455 (5 TCs)<br>TC-012457 to TC-012462 (6 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-09`, `D-11`

</td>
<td align="left" valign="top">

**The account number fits its own card brand; the MasterCard range does not apply.**<br><br>The validator applies the MasterCard range 51-55 / 2221-2720 to every card. The reviewed numbers belong to the network's own brand, are up to 24 digits and pass the check-digit test.<br><br>**Conclusion:** A 15-digit American Express Credit account number with a valid check digit; the MasterCard range does not apply<br><br>**Specification check:**<br>
**ELEM-A-RULE-003** (compendium p.79) [AI review]: "variable, ≤24 bytes" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=79>)<br><br>
**Recorded reviews:** `b570a9d5` · `284d7007` · `bf2ef3bb` · `d90e3162`; **REJECTED** 4; confidence `high` 4<br>**Detailed report:** [technical sheet, AI review](<American_Express_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 1](<American_Express_Credit_Defect_Demo_Sheet.md#d1>) · [technical sheet, Defect 5](<American_Express_Credit_Defect_Demo_Sheet.md#d5>) · [easy-read card 2](<American_Express_Credit_Defect_Sheet_Easy_Read.md#p2>) · [easy-read card 5](<American_Express_Credit_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011628** (BR1_TS1_TC18)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-011628.step1.purchase.json`, `TD-TC-011628.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 100 -> AccountNumber`<br><br>**Step 2: What the test data sends / setup.** `349839402248133 (BIN 349839, 15 digits, check digit valid)` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-011628.step1.purchase.json line 14. The validator applies the MasterCard range 51-55 / 2221-2720 to every card, but this is a test of American Express Credit; the ATL105 Account Number format is variable up to 24 bytes and the value passes the check-digit test, so the MasterCard-range finding is a framework false positive for this network.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** A 15-digit American Express Credit account number with a valid check digit; the MasterCard range does not apply

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r25"></a>25

</td>
<td align="left" valign="top">

**2 reviewed TCs**<br>TC-011868 → TD-TC-011868.step1.purchase.json, TD-TC-011868.step2.reversal.json (REJECTED `4f8e5cd6`)<br>TC-011854 → TD-TC-011854.json (REJECTED `5693a255`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (95):**<br>TC-011856 to TC-011859 (4 TCs)<br>TC-011861 to TC-011864 (4 TCs)<br>TC-011869 to TC-011890 (22 TCs)<br>TC-011892 to TC-011895 (4 TCs)<br>TC-011950 to TC-011964 (15 TCs)<br>TC-012093 to TC-012112 (20 TCs)<br>TC-012160 to TC-012174 (15 TCs)<br>TC-012226 to TC-012233 (8 TCs)<br>TC-012262 to TC-012264 (3 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-09`, `D-11`

</td>
<td align="left" valign="top">

**The MasterCard MIT/CIT table is not required for this card brand.**<br><br>The credential-on-file requests already send Table 032/08 and Table 049/02; the only missing item the validator names is Table 056 sub-table 09, which ATL105 describes for the MasterCard card type.<br><br>**Conclusion:** No Table 056 sub-table 09 for an American Express Credit card; the COF indicators 032/08 and 049/02 are sent<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.142** (printed 10-65) [AI review]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=142>)<br><br>
**Recorded reviews:** `4f8e5cd6` · `5693a255`; **REJECTED** 2; confidence `high` 2<br>**Detailed report:** [technical sheet, AI review](<American_Express_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 5](<American_Express_Credit_Defect_Demo_Sheet.md#d5>) · [technical sheet, Defect 1](<American_Express_Credit_Defect_Demo_Sheet.md#d1>) · [easy-read card 3](<American_Express_Credit_Defect_Sheet_Easy_Read.md#p3>) · [easy-read card 6](<American_Express_Credit_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011868** (BR1_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-011868.step1.purchase.json`, `TD-TC-011868.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Step 1 Segment 111 -> Table 056 sub-table 09`<br><br>**Step 2: What the test data sends / setup.** `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-011868.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is an American Express Credit test.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** No Table 056 sub-table 09 for an American Express Credit card; the COF indicators 032/08 and 049/02 are sent

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r26"></a>26

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-011647 → TD-TC-011647.step1.purchase.json, TD-TC-011647.step2.totals.json (REJECTED `c6773a91`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (53):**<br>TC-011691, TC-011732, TC-011771, TC-011809, TC-011848, TC-011888<br>TC-011930, TC-011948, TC-011962, TC-011983, TC-011984, TC-012006<br>TC-012007, TC-012029, TC-012030, TC-012049, TC-012050, TC-012069<br>TC-012070, TC-012089, TC-012090, TC-012109, TC-012110, TC-012129<br>TC-012130, TC-012143, TC-012144, TC-012170, TC-012171, TC-012180<br>TC-012181, TC-012189, TC-012190, TC-012198, TC-012199, TC-012207<br>TC-012208, TC-012215, TC-012216, TC-012223, TC-012224, TC-012231<br>TC-012232, TC-012239, TC-012240, TC-012243, TC-012247, TC-012251<br>TC-012254, TC-012257, TC-012260, TC-012263, TC-012266<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-11`

</td>
<td align="left" valign="top">

**The totals card label matches this card family; the CC bucket does not apply.**<br><br>The validator expects the CC bucket of a MasterCard Credit card on every Totals Request; Section 9.2 lists the category that the reviewed label names (AO, TE, DS, DB, FL, PR, CK, EF).<br><br>**Conclusion:** 'TE' (Section 9.2 category of this flow), as sent<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.69** (printed 9-7) [AI review]: "TE American Express" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=69>)<br><br>
**Recorded reviews:** `c6773a91`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<American_Express_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 5](<American_Express_Credit_Defect_Demo_Sheet.md#d5>) · [easy-read card 7](<American_Express_Credit_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011647** (BR1_TS1_TC37)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-011647.step1.purchase.json`, `TD-TC-011647.step2.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 105 -> CardLabel`<br><br>**Step 2: What the test data sends / setup.** `'TE'` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-011647.step1.purchase.json, TD-TC-011647.step2.totals.json. The totals request (line 20) uses the 'TE' category and American Express transactions, which Section 9.2 groups under 'TE'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** 'TE' (Section 9.2 category of this flow), as sent

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r27"></a>27

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-012450 → TD-TC-012450.json (REJECTED `c9a2668a`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (50):**<br>TC-011629, TC-011631, TC-011672, TC-011674, TC-011714, TC-011716<br>TC-011753, TC-011755, TC-011791, TC-011793, TC-011830, TC-011832<br>TC-011869, TC-011871, TC-011912, TC-011914, TC-011938, TC-011940<br>TC-011952, TC-011954, TC-011967, TC-011969, TC-011990, TC-011992<br>TC-012015, TC-012017, TC-012035, TC-012037, TC-012055, TC-012057<br>TC-012075, TC-012077, TC-012095, TC-012097, TC-012115, TC-012117<br>TC-012135, TC-012137, TC-012162, TC-012164, TC-012177, TC-012186<br>TC-012195, TC-012204, TC-012212, TC-012220, TC-012228, TC-012236<br>TC-012452, TC-012453<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`C-07`

</td>
<td align="left" valign="top">

**The 'different terminal' is an environment value, not a test-data defect.**<br><br>The second terminal of a different-terminal test is generated; the recorded BA/dev decision classes it as an environment value assigned by BUYPASS. Where Segment 100 is deliberately omitted there is no terminal at all.<br><br>**Conclusion:** Do not infer a different generated terminal from an omitted segment<br><br>
**Recorded reviews:** `c9a2668a`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<American_Express_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 6](<American_Express_Credit_Defect_Demo_Sheet.md#d6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012450** (BR1_TS21_TC1)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return required Standard Message Data Segment omitted → declined"*<br>**Goal:** required segment 100 Standard Message Data Segment omitted<br>**File:** `TD-TC-012450.json`, status `ready`<br><br>**Step 1: What the TC carries.** `Segment 100 -> TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `Segment 100 omitted; no TerminalIdentifier` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened TD-TC-012450.json. The negative objective (required segment 100 Standard Message Data Segment omitted) omits Segment 100; the finding's empty value comes from that design, not from an unregistered terminal. The recorded C-07 filter also treats the generated terminal as an environment value, not a test-data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** Do not infer a different generated terminal from an omitted segment

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r28"></a>28

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-012453 → TD-TC-012453.json (REJECTED `7a797a5a`)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`C-03`

</td>
<td align="left" valign="top">

**The 'ready' status is not affected by the generated or deliberately malformed terminal.**<br><br>The status is questioned only because of the Terminal Identifier, which is either the generated environment value or the deliberate violation of the test.<br><br>**Conclusion:** No change: the terminal is an environment value or the deliberate violation of the test<br><br>
**Recorded reviews:** `7a797a5a`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<American_Express_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012453** (BR1_TS22_TC2)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Terminal Identifier one byte over its documented maximum length (22) → declined"*<br>**Goal:** Terminal Identifier one byte over its documented maximum length (22)<br>**File:** `TD-TC-012453.json`, status `ready`<br><br>**Step 1: What the TC carries.** `Test case status vs Segment 100 -> TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `status ready; TerminalIdentifier AAAAAAAAAAAAAAAAAAAAAAA` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened the definition, TD-TC-012453.json and the sidecar. The negative objective is 'Terminal Identifier one byte over its documented maximum length (22)': the Terminal Identifier 'AAAAAAAAAAAAAAAAAAAAAAA' is the intentionally malformed value under test, not a generated valid terminal that needs registration, and the recorded C-03 filter applies.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** No change: the terminal is an environment value or the deliberate violation of the test

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r29"></a>29

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-011873 → TD-TC-011873.json (REJECTED `efaacd37`)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`C-08`

</td>
<td align="left" valign="top">

**The CVV2 tests differ through their declared client values.**<br><br>Both requests share one awaited stand-in for Table 004; the sidecars declare that the client supplies the real code and, for the mismatch test, a code that differs from it.<br><br>**Conclusion:** No test-data change: the client supplies the matching / differing codes<br><br>
**Recorded reviews:** `efaacd37`; **REJECTED** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<American_Express_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 15](<American_Express_Credit_Defect_Demo_Sheet.md#d15>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011873** (BR1_TS7_TC15)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture with cvv2 = true → approved"*<br>**Goal:** Decision table: Purchase/Capture with cvv2 = true<br>**File:** `TD-TC-011873.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 111 -> Table 004 (TC-011873 vs TC-011872)`<br><br>**Step 2: What the test data sends / setup.** `identical stand-in 2697; expected 0 vs 0` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened both definitions ('with cvv2 = true → approved' and 'with cvv2 = mismatch → approved (to confirm)'), both requests and sidecars. The requests share the same awaited stand-in for Table 004, and the sidecars declare that the client supplies the card's real code and, for the mismatch test, a code that differs from it - the difference is documented on the input side, as in the earlier documented-setup decision for this finding.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** No test-data change: the client supplies the matching / differing codes

</td>
</tr>
</tbody>
</table>
