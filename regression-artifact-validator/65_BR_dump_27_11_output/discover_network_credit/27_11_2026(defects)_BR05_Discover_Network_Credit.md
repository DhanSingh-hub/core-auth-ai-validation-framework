# Run Set 27-11-2026: Defect Sheet (BR5 Discover Network Credit, ATL105 2026-4)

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

[`65_BR_dump_27_11\discover_network_credit\test_cases\test_cases.jsonl`](<../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl>) (820 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

[`65_BR_dump_27_11\discover_network_credit\test_data`](<../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data>) (1,413 files)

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

`atl105-full-generated-7dacbd0a37` (business requirement **BR5**, Credit card family; generator run `20261127T140204857886Z`, state `CANDIDATE`, dimension mapping `candidate`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

[Discover_Network_Credit_Defect_Demo_Sheet.md](<Discover_Network_Credit_Defect_Demo_Sheet.md>) (technical sheet) · [Discover_Network_Credit_Defect_Sheet_Easy_Read.md](<Discover_Network_Credit_Defect_Sheet_Easy_Read.md>) (easy-read sheet)

</td>
</tr>
<tr>
<td align="left" valign="top">

Validation

</td>
<td align="left" valign="top">

`atl105_kb.py validate-run`, run key `discover_network_credit:main:20261130-165656-71b39c`: FAIL 819 · REVIEW 1; AI review: 27 recorded results (NEEDS_SME 10 · REJECTED 10 · COMPLIANT 4 · CONFIRMED 3); `finalize` citation problems: 0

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

3-5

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

9-24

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

25-31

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

**Coverage of the main report:** every section of [Discover_Network_Credit_Defect_Demo_Sheet.md](<Discover_Network_Credit_Defect_Demo_Sheet.md>) and every card of [Discover_Network_Credit_Defect_Sheet_Easy_Read.md](<Discover_Network_Credit_Defect_Sheet_Easy_Read.md>) has a row here.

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

§ Purpose and scope: readiness of the 820 TCs (602 `needs_client_input`, 132 `pending_sme`, 82 `requires_review`, 3 `ready`, 1 `blocked_verification`)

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

§ Defect 1: Other negative tests that break a second rule besides the one under test (`D-09`; 272 TCs)

</td>
<td align="left" valign="top">

26-27

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 2: Card read from the chip or stripe, but the card data is only an MMYY expiry (`D-13`; 7 TCs)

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

§ Defect 4: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready (`I-01`; 818 TCs)

</td>
<td align="left" valign="top">

19

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 5: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) (`D-11`; 545 TCs)

</td>
<td align="left" valign="top">

26-28

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 6: 'Different terminal' negative tests use a terminal BUYPASS does not know (`C-07`; 51 TCs)

</td>
<td align="left" valign="top">

29

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 7: Mail/Phone Authorization Only completed with Transaction Type 6 - the code is to be confirmed (`S-05`; 10 TCs)

</td>
<td align="left" valign="top">

15

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 8: EMV chip data is generated, not captured from a card or simulator (`I-04`; 243 TCs)

</td>
<td align="left" valign="top">

20

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 9: Expiry format for stored credentials (entry mode 10) not stated (`S-01`; 94 TCs)

</td>
<td align="left" valign="top">

13

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 10: Other points to confirm (`S-05`; 76 TCs)

</td>
<td align="left" valign="top">

16, 18

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 11: Totals Request device versions are generated placeholders (`I-05`; 74 TCs)

</td>
<td align="left" valign="top">

21

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 12: Totals: Authorization Only (AO) bucket after the flow (`S-02`; 10 TCs)

</td>
<td align="left" valign="top">

14

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 13: Expected Response Code not stated for a step, or several codes accepted (`C-04`; 294 TCs)

</td>
<td align="left" valign="top">

9

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 14: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (`I-12`; 104 TCs)

</td>
<td align="left" valign="top">

23

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 15: Claimed table not in the test data yet - the test case lists it as client data to supply (`I-10`; 8 TCs)

</td>
<td align="left" valign="top">

22

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 16: Same request as another test case (difference only on the device / response side) (`C-08`; 1 TCs)

</td>
<td align="left" valign="top">

31

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 17: Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts (`S-06`; 8 TCs)

</td>
<td align="left" valign="top">

17

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 18: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (`Q-03`; 100 TCs)

</td>
<td align="left" valign="top">

3-5

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Not defects (shown so they are not raised again)

</td>
<td align="left" valign="top">

No defect row: 1 × Information, 4 × Intended violation of a negative test (correct) in the sheet's examples; validator groups `INFO` 421 TC findings, `N-01` 125 TC findings, `V-01` 26 TC findings (N-01 = intended violation of a negative test, INFO = information, V-01 = rule not applicable)

</td>
</tr>
<tr>
<td align="left" valign="top">

§ AI review (Copilot): 27 recorded results

</td>
<td align="left" valign="top">

NEEDS_SME 10 (rows 9-17); REJECTED 10 (rows 26-31); COMPLIANT 4 (no defect; listed in the technical sheet); CONFIRMED 3 (rows 1, 23)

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

26

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 3: The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test) (`D-09`)

</td>
<td align="left" valign="top">

27

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 4: The terminal is described two different ways in the same message (Other negative tests that break a second rule besides the one under test) (`D-09`)

</td>
<td align="left" valign="top">

2

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 5: Card read from the chip or stripe, but the card data is only an MMYY expiry (`D-13`)

</td>
<td align="left" valign="top">

10

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 6: Account Number is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

26

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 7: The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

27

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 8: Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

28

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 9: Expected Response Code not stated for a step, or several codes accepted (`C-04`)

</td>
<td align="left" valign="top">

9

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 10: The quote cited for p.87 comes from an unrelated section (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context) (`Q-04`)

</td>
<td align="left" valign="top">

3

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 11: The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context) (`Q-03`)

</td>
<td align="left" valign="top">

4

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 12: The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context) (`Q-04`)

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

**28 TCs**<br>TC-011127 → TD-TC-011127.step1.auth-only.json, TD-TC-011127.step2.completion.json, TD-TC-011127.step3.totals.json<br>TC-011128 → TD-TC-011128.step1.auth-only.json, TD-TC-011128.step2.totals.json<br>TC-011150 → TD-TC-011150.step1.auth-only.json, TD-TC-011150.step2.completion.json, TD-TC-011150.step3.totals.json<br>TC-011151 → TD-TC-011151.step1.auth-only.json, TD-TC-011151.step2.totals.json<br>TC-011173 → TD-TC-011173.step1.auth-only.json, TD-TC-011173.step2.completion.json, TD-TC-011173.step3.totals.json<br>TC-011174 → TD-TC-011174.step1.auth-only.json, TD-TC-011174.step2.totals.json<br>TC-011193 → TD-TC-011193.step1.auth-only.json, TD-TC-011193.step2.completion.json, TD-TC-011193.step3.totals.json<br>TC-011194 → TD-TC-011194.step1.auth-only.json, TD-TC-011194.step2.totals.json<br>TC-011213 → TD-TC-011213.step1.auth-only.json, TD-TC-011213.step2.completion.json, TD-TC-011213.step3.totals.json<br>TC-011214 → TD-TC-011214.step1.auth-only.json, TD-TC-011214.step2.totals.json<br>TC-011233 → TD-TC-011233.step1.auth-only.json, TD-TC-011233.step2.completion.json, TD-TC-011233.step3.totals.json<br>TC-011234 → TD-TC-011234.step1.auth-only.json, TD-TC-011234.step2.totals.json<br>TC-011253 → TD-TC-011253.step1.auth-only.json, TD-TC-011253.step2.completion.json, TD-TC-011253.step3.totals.json<br>TC-011254 → TD-TC-011254.step1.auth-only.json, TD-TC-011254.step2.totals.json<br>TC-011273 → TD-TC-011273.step1.auth-only.json, TD-TC-011273.step2.completion.json, TD-TC-011273.step3.totals.json<br>TC-011274 → TD-TC-011274.step1.auth-only.json, TD-TC-011274.step2.totals.json<br>TC-011287 → TD-TC-011287.step1.moto-auth-only.json, TD-TC-011287.step2.completion.json, TD-TC-011287.step3.totals.json<br>TC-011288 → TD-TC-011288.step1.moto-auth-only.json, TD-TC-011288.step2.totals.json<br>TC-011317 → TD-TC-011317.step1.moto-auth-only.json, TD-TC-011317.step2.completion.json, TD-TC-011317.step3.totals.json<br>TC-011318 → TD-TC-011318.step1.moto-auth-only.json, TD-TC-011318.step2.totals.json<br>TC-011326 → TD-TC-011326.step1.return.json, TD-TC-011326.step2.void-return.json, TD-TC-011326.step3.totals.json<br>TC-011335 → TD-TC-011335.step1.return.json, TD-TC-011335.step2.void-return.json, TD-TC-011335.step3.totals.json<br>TC-011344 → TD-TC-011344.step1.return.json, TD-TC-011344.step2.void-return.json, TD-TC-011344.step3.totals.json<br>TC-011353 → TD-TC-011353.step1.return.json, TD-TC-011353.step2.void-return.json, TD-TC-011353.step3.totals.json<br>TC-011361 → TD-TC-011361.step1.return.json, TD-TC-011361.step2.void-return.json, TD-TC-011361.step3.totals.json<br>TC-011369 → TD-TC-011369.step1.return.json, TD-TC-011369.step2.void-return.json, TD-TC-011369.step3.totals.json<br>TC-011377 → TD-TC-011377.step1.return.json, TD-TC-011377.step2.void-return.json, TD-TC-011377.step3.totals.json<br>TC-011385 → TD-TC-011385.step1.return.json, TD-TC-011385.step2.void-return.json, TD-TC-011385.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(The final totals do not add up the approved transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**The final totals do not add up the approved transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Why (AI review):** Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation.<br><br>**Review:** ❌ confirmed by the AI review on TC-011127 (result `63395d7c`, high confidence); the other 27 listed TCs carry the same validator finding and were not reviewed one by one.<br><br>**Fix:** count 00001, amount 00001500, grand total 00001500 for this flow<br><br>**Specification check:**<br>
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
**Detailed report:** [easy-read card 1](<Discover_Network_Credit_Defect_Sheet_Easy_Read.md#p1>) · [technical sheet, Defect 3](<Discover_Network_Credit_Defect_Demo_Sheet.md#d3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011127** (BR5_TS11_TC20)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-011127.step1.auth-only.json`, `TD-TC-011127.step2.completion.json`, `TD-TC-011127.step3.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-011127.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`083`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `3` + `020`<br>• **Account Number** = **`6011852176754164`**<br>• **Card Discretionary Block Data** = **`290120169902780`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-011127.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`6011852176754164`**<br>• **Card Discretionary Block Data** = **`2901`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`IYHBXU`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-011127.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Card Label** = **`DS  `**<br>• **Card Type Total Count** = **`00001`** ✅ (matches the expected value)<br>• **Card Type Total Amount** = **`00000000`** ❌<br>• **Grand Total** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-011127.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step3.totals.json#L5) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r2"></a>2

</td>
<td align="left" valign="top">

**1 TC**<br>TC-011596 → TD-TC-011596.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The entry-mode capability digit and the terminal capability disagree)<br>`D-09`

</td>
<td align="left" valign="top">

**The entry-mode capability digit and the terminal capability disagree.**<br><br>**What the checker reports:** Table 005 '398' says: 39 entry on a terminal with code 8 (contactless magnetic stripe read capability), which Appendix J note 1 reserves for a terminal with a contactless magstripe reader and no chip. Table 031 '12' says: hybrid reader: contact chip and contactless chip, so the terminal has a chip reader. Both cannot be true for the same terminal: a chip-capable terminal must send 1 (not 8), and a terminal without a chip cannot be 12.<br><br>**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Keep Table 005 = 398 and change Table 031 to 07, which means contactless magnetic stripe read (no contact or contactless chip). Use a separate RFID terminal, not the hybrid chip terminal used by the other test cases.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.562** (printed Appendix I-20), Appendix I. Variable Information Data Layouts - Point-of-Service Terminal Capability Codes (Table 031): "12 = Hybrid Integrated Circuit Card Reader (Contact Chip & Contactless Chip) Capabilities" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=562)<br>
**ATL105 2026-3, PDF p.562** (printed Appendix I-20), Appendix I. Variable Information Data Layouts - Point-of-Service Terminal Capability Codes (Table 031): "07 = Contactless magnetic stripe read capability (no contact or contactless chip capability)" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=562)<br>
**ATL105 2026-3, PDF p.632** (printed Appendix J-2), Appendix J. Valid Point-of-Service Entry Mode Codes: "If a Contactless MSR is attached to the POS device and it has no chip capability, then all transactions will use Terminal PIN Entry Capability Mode code 8" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=632)<br>
**ATL105 2026-3, PDF p.632** (printed Appendix J-2), Appendix J. Valid Point-of-Service Entry Mode Codes: "8 Contactless Magnetic Stripe Read Capability" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=632)<br>
**ATL105 2026-3, PDF p.632** (printed Appendix J-2), Appendix J. Valid Point-of-Service Entry Mode Codes: "For EMV Contact and Contactless the valid PIN Entry Capability Mode code is 1 and not 8." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=632)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)<br>
**ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548)<br>
**ATL105 2026-3, PDF p.562** (printed Appendix I-20): definition of Table 031 POS Terminal Capability Code (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=562)<br>
**Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=228)<br>
**Compendium p.232**: Table 031 POS Terminal Capability Code, the table in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=232)<br><br>
**Detailed report:** [easy-read card 4](<Discover_Network_Credit_Defect_Sheet_Easy_Read.md#p4>) · [technical sheet, Defect 1](<Discover_Network_Credit_Defect_Demo_Sheet.md#d1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011596** (BR5_TS12_TC2)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only Variable Information Indicator value not in its documented valid values → declined"*<br>**Goal:** Variable Information Indicator value not in its documented valid values<br>**File:** `TD-TC-011596.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `3` + `020`<br>• **Account Number** = **`6011272762999950`**<br>• **Card Discretionary Block Data** = **`0927`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `051`.** ⚠️<br>• Table `AAA` **Table AAA**: Length = **`003`**, Data = **`000`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`398`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What the checker reports.** Table 005 '398' says: 39 entry on a terminal with code 8 (contactless magnetic stripe read capability), which Appendix J note 1 reserves for a terminal with a contactless magstripe reader and no chip. Table 031 '12' says: hybrid reader: contact chip and contactless chip, so the terminal has a chip reader. Both cannot be true for the same terminal: a chip-capable terminal must send 1 (not 8), and a terminal without a chip cannot be 12. ⚠️<br>• **Actual** = `Table 005 = 398, Table 031 = 12` ⚠️<br>• **Expected** = Keep Table 005 = 398 and change Table 031 to 07, which means contactless magnetic stripe read (no contact or contactless chip). Use a separate RFID terminal, not the hybrid chip terminal used by the other test cases.<br><br>**Check by hand:** step 1, [TD-TC-011596.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011596.json#L27) → Variable Information Data Segment (Segment 111) → `Table 005 and Table 031`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r3"></a>3

</td>
<td align="left" valign="top">

**50 TCs**<br>TC-010782, TC-010783, TC-010787, TC-010826, TC-010827, TC-010831<br>TC-010868, TC-010869, TC-010873, TC-010907, TC-010908, TC-010912<br>TC-010946, TC-010947, TC-010951, TC-010985, TC-010986, TC-010990<br>TC-011026, TC-011027, TC-011031, TC-011064, TC-011065, TC-011069<br>TC-011120, TC-011121, TC-011143, TC-011144, TC-011168, TC-011169<br>TC-011188, TC-011189, TC-011208, TC-011209, TC-011228, TC-011229<br>TC-011248, TC-011249, TC-011268, TC-011269, TC-011519, TC-011520<br>TC-011531, TC-011532, TC-011545, TC-011546, TC-011555, TC-011556<br>TC-011565, TC-011566<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 quote cited in the test case comes from an unrelated section)<br>`Q-04`

</td>
<td align="left" valign="top">

**The ATL105 quote cited in the test case comes from an unrelated section.**<br><br>**What the checker reports:** The quote is word-for-word, but it comes from Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service), 2026-4 PDF p.87 (printed 10-8); that section is about FSA/HRA healthcare benefit cards.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Cite Section 10.1.2.1 Partial Approval Transaction, 2026-4 PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.85** (printed 10-8), Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service): "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=85)<br>
**ATL105 2026-3, PDF p.82** (printed 10-5), Section 10.1.2.1 Partial Approval Transaction: "Approved Amount (Element No. 6) contains the approved partial amount, and the POS device must prompt for payment of the remaining balance due on the sale." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=82)<br><br>
**Detailed report:** [easy-read card 10](<Discover_Network_Credit_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010782** (BR5_TS1_TC26)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved"*<br>**Goal:** Valid flow: Purchase/Capture partially approved → Purchase Reversal for the approved amount<br>**File:** `TD-TC-010782.step1.purchase.json`, `TD-TC-010782.step2.void.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-010782.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`083`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`6011554611364530`**<br>• **Card Discretionary Block Data** = **`290120126945928`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-010782.step2.void.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`077`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `020`<br>• **Account Number** = **`6011554611364530`**<br>• **Card Discretionary Block Data** = **`2901`**<br>• **Nonfuel Amount** = **`750`**<br>• **Approval Number** = **`TH4XC7`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What the checker reports.** The quote is word-for-word, but it comes from Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service), 2026-4 PDF p.87 (printed 10-8); that section is about FSA/HRA healthcare benefit cards. ⚠️<br>• **Actual** = `spec_basis[1]` = p.87: "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." ⚠️<br>• **Expected** = Cite Section 10.1.2.1 Partial Approval Transaction, 2026-4 PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 24](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L24)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r4"></a>4

</td>
<td align="left" valign="top">

**49 TCs**<br>TC-010760, TC-010766, TC-010767, TC-010803, TC-010809, TC-010810<br>TC-010845, TC-010852, TC-010885, TC-010892, TC-010923, TC-010930<br>TC-010963, TC-010970, TC-011002, TC-011009, TC-011019, TC-011020<br>TC-011042, TC-011049<br>TC-011291 to TC-011300 (10 TCs)<br>TC-011570, TC-011576<br>TC-011593 to TC-011597 (5 TCs)<br>TC-011599 to TC-011603 (5 TCs)<br>TC-011605 to TC-011609 (5 TCs)<br>TC-011611, TC-011612<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 quote cited in the test case is not word for word on its page)<br>`Q-03`

</td>
<td align="left" valign="top">

**The ATL105 quote cited in the test case is not word for word on its page.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [easy-read card 11](<Discover_Network_Credit_Defect_Sheet_Easy_Read.md#p11>) · [technical sheet, Defect 18](<Discover_Network_Credit_Defect_Demo_Sheet.md#d18>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010760** (BR5_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-010760.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`6011732442251890`**<br>• **Card Discretionary Block Data** = **`320820158451887`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What the checker reports.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L2)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r5"></a>5

</td>
<td align="left" valign="top">

**1 TC**<br>TC-011610 → TD-TC-011610.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 rule exists, but the cited page does not state it)<br>`Q-04`

</td>
<td align="left" valign="top">

**The ATL105 rule exists, but the cited page does not state it.**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.77 (printed 9-13) does not say so.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203)<br><br>
**Detailed report:** [easy-read card 12](<Discover_Network_Credit_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011610** (BR5_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-011610.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`6011403645114984`**<br>• **Card Discretionary Block Data** = **`311220166488439`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**What the checker reports.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 818](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L818)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r6"></a>6

</td>
<td align="left" valign="top">

**No TC exists** for these codes<br>Source: `discover_network_credit\test_cases\coverage_report.json` →<br>• `dimension_codes.entry_mode.missing` = `80`, `86`, `95`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(spec values never tested)

</td>
<td align="left" valign="top">

**POS entry modes `80`, `86`, `95` are expected but never used by a positive test case.**<br><br>The generator's own coverage report lists, per dimension, the codes it **expects** for this BR and the codes that appear **in a positive** test:<br>• **POS entry modes** (Appendix J, compendium p.280): expects 12, positive tests use 9; missing: **`80`** = *Chip card capable – unaltered track data read (contact EMV fallback to swiped)*; **`86`** = *Dual interface contactless chip to contact chip*; **`95`** = *ICC read – CVV data unreliable*<br><br>**Effect:** if the host mishandles these values, no positive test of this BR would catch it.<br><br>**Fix:** add at least one happy-path TC per missing code, or record an SME decision that the code is out of scope for this BR.

</td>
<td align="left" valign="top">

**Reference test case:** **TC-010759** (BR5_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Why this one:** it is the BR's first happy path; a test for a missing code would be this message with only that code changed.<br>**File:** `TD-TC-010759.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`6011732442251890`**<br>• **Card Discretionary Block Data** = **`320820158451887`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is missing.** no positive TC uses POS entry modes `80`, `86`, `95` (coverage report `in_a_positive` = `01`, `02`, `05`, `07`, `10`, `79`, `82`, `90`, `91`) ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r7"></a>7

</td>
<td align="left" valign="top">

**96 scenarios with no test cases** (no TD files exist)<br>• 28 × `@SUPERMARKET-ATTENDED`<br>• 28 × `@UTILITIES-ATTENDED`<br>• 10 × `@GENERAL_RETAIL-UNATTENDED`<br>• 10 × `@HOSPITALITY-UNATTENDED`<br>• 10 × `@SUPERMARKET-UNATTENDED`<br>• 10 × `@UTILITIES-UNATTENDED`<br>Plus **22 skipped templates** whose leg is not allowed for the context<br>Source: `discover_network_credit\test_cases\coverage_report.json` → `scenarios.without_test_cases`; `skips_by_reason`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(scenarios deferred / skipped)

</td>
<td align="left" valign="top">

**96 of the 182 planned scenarios (53%) produced no test cases.**<br><br>A **scenario** is a combination of card program, transaction, entry mode and merchant context. The generator planned **182** for this BR and built test cases for **86**.<br><br>**Why the others are missing:**<br>• **28 scenarios**: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **28 scenarios**: *"deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **10 scenarios**: *"deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **10 scenarios**: *"deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **10 scenarios**: *"deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **10 scenarios**: *"deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br><br>**Skipped templates** (spec-based exclusions, not gaps):<br>• 16 × *"S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)"*<br>• 6 × *"S-MCC_5542-01: a leg category is not CAT-allowed (p.83)"*<br><br>**Effect:** whole merchant contexts are untested until the SME decides.<br><br>**Fix:** get the SME decision on the deferred contexts, then regenerate.

</td>
<td align="left" valign="top">

**Example scenario (no test data):** **`TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED`**<br><br>**Step 1: Is there a TC?** No. The coverage report lists it under `scenarios.without_test_cases`, so no `TD-TC-…json` file exists.<br><br>**Step 2: Why not?** The coverage report gives the reason: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*.<br><br>**Step 3: Action.** The SME decides on the context → the generator regenerates → TCs and TDs are created.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r8"></a>8

</td>
<td align="left" valign="top">

**All 820 TCs** (rules are only checked inside other tests)<br>Source: `discover_network_credit\test_cases\coverage_report.json` → `rules`:<br>• `linked_request_rules` = **548**<br>• `tested_by_own_test_case` = **0**<br>• `referenced_on_happy_paths` = **548**<br>• `response_check_rules` = **14**

</td>
<td align="left" valign="top">

**Coverage gap**<br>(no dedicated test per spec rule)

</td>
<td align="left" valign="top">

**None of the 548 request rules has its own dedicated test case.**<br><br>The generator linked **548** spec rules to the request messages of this BR. `referenced_on_happy_paths` = 548: they are checked as side conditions inside happy-path tests, and `tested_by_own_test_case` = **0**. This BR has 275 negative / boundary TCs (`negative_share` = 0.335).<br><br>**Effect:** a happy path proves that a correct message is accepted; it does not prove that a wrong one is rejected.<br><br>**Fix:** treat the rule coverage as indirect only, and add focused negative TCs for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry), each breaking **one** rule.

</td>
<td align="left" valign="top">

**Example test case:** **TC-010759** (BR5_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**File:** `TD-TC-010759.json`<br><br>**Step 1: What the TC carries.** **8 `rule_checks`**, for example:<br>• **`LEG-TXN-TYPE`**: Prompt Code positions 1-1 must be in `0` (*Appendix G Transaction Type of the leg (element 78 p.400-401)*); sent `0` ✅<br>• **`LEG-CARD-TYPE`**: Prompt Code positions 2-4 must be in `020` (*Appendix E card type (element 78 p.400-401)*); sent `020` ✅<br>• **`LEG-ENTRY-MODE`**: Table 005 positions 1-2 must be in `05` (*Appendix J PAN Entry Mode (Table 005 positions 1-2, p.638; follow-on 90 → 02)*); sent `05` ✅<br><br>**Step 2: What this proves.** Only that a **correct** value is accepted.<br><br>**Step 3: What is missing.** The coverage report counts `tested_by_own_test_case` = 0: no TC was built to break one of these rules on its own and expect the decline.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r9"></a>9

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-010780 → TD-TC-010780.step1.purchase.json, TD-TC-010780.step2.reversal.json (NEEDS_SME `495d69cd`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (293):**<br>TC-010781, TC-010782, TC-010784<br>TC-010786 to TC-010790 (5 TCs)<br>TC-010824 to TC-010826 (3 TCs)<br>TC-010828<br>TC-010830 to TC-010834 (5 TCs)<br>TC-010844<br>TC-010866 to TC-010868 (3 TCs)<br>TC-010870<br>TC-010872 to TC-010876 (5 TCs)<br>TC-010884<br>TC-010905 to TC-010907 (3 TCs)<br>TC-010909<br>TC-010911 to TC-010915 (5 TCs)<br>TC-010944 to TC-010946 (3 TCs)<br>TC-010948<br>TC-010950 to TC-010954 (5 TCs)<br>TC-010983 to TC-010985 (3 TCs)<br>TC-010987<br>TC-010989 to TC-010993 (5 TCs)<br>TC-011024 to TC-011026 (3 TCs)<br>TC-011028<br>TC-011030 to TC-011034 (5 TCs)<br>TC-011062 to TC-011064 (3 TCs)<br>TC-011066<br>TC-011068 to TC-011072 (5 TCs)<br>TC-011080<br>TC-011087 to TC-011092 (6 TCs)<br>TC-011101 to TC-011106 (6 TCs)<br>TC-011114, TC-011116, TC-011117, TC-011120<br>TC-011124 to TC-011126 (3 TCs)<br>TC-011137, TC-011139, TC-011140, TC-011143<br>TC-011147 to TC-011149 (3 TCs)<br>TC-011155, TC-011162, TC-011164, TC-011165, TC-011168<br>TC-011170 to TC-011172 (3 TCs)<br>TC-011182, TC-011184, TC-011185, TC-011188<br>TC-011190 to TC-011192 (3 TCs)<br>TC-011202, TC-011204, TC-011205, TC-011208<br>TC-011210 to TC-011212 (3 TCs)<br>TC-011222, TC-011224, TC-011225, TC-011228<br>TC-011230 to TC-011232 (3 TCs)<br>TC-011242, TC-011244, TC-011245, TC-011248<br>TC-011250 to TC-011252 (3 TCs)<br>TC-011262, TC-011264, TC-011265, TC-011268<br>TC-011270 to TC-011272 (3 TCs)<br>TC-011282<br>TC-011284 to TC-011286 (3 TCs)<br>TC-011291 to TC-011300 (10 TCs)<br>TC-011312<br>TC-011314 to TC-011316 (3 TCs)<br>TC-011321 to TC-011328 (8 TCs)<br>TC-011330 to TC-011337 (8 TCs)<br>TC-011339 to TC-011345 (7 TCs)<br>TC-011347 to TC-011354 (8 TCs)<br>TC-011356 to TC-011362 (7 TCs)<br>TC-011364 to TC-011370 (7 TCs)<br>TC-011372 to TC-011378 (7 TCs)<br>TC-011380 to TC-011386 (7 TCs)<br>TC-011388 to TC-011390 (3 TCs)<br>TC-011392 to TC-011394 (3 TCs)<br>TC-011396, TC-011397, TC-011399, TC-011400, TC-011402, TC-011403<br>TC-011405, TC-011406, TC-011408, TC-011409, TC-011411, TC-011412<br>TC-011443, TC-011447, TC-011451, TC-011454, TC-011457, TC-011460<br>TC-011463<br>TC-011479 to TC-011485 (7 TCs)<br>TC-011487, TC-011488, TC-011493, TC-011494, TC-011499, TC-011500<br>TC-011504, TC-011505, TC-011509, TC-011510, TC-011514, TC-011516<br>TC-011519, TC-011523, TC-011526, TC-011528, TC-011531, TC-011535<br>TC-011537, TC-011540, TC-011542, TC-011545, TC-011547, TC-011550<br>TC-011552, TC-011555, TC-011557, TC-011560, TC-011562, TC-011565<br>TC-011567, TC-011571, TC-011572, TC-011577, TC-011578, TC-011582<br>TC-011583, TC-011586, TC-011587, TC-011590, TC-011591<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`C-04`

</td>
<td align="left" valign="top">

**The test case accepts several response codes or leaves the expected code open.**<br><br>The definition accepts more than one Response Code (or none) for a step. Without a verified single code the test cannot fail for the right reason; the code must come from BUYPASS or a reference run.<br><br>**Action:** An operation-specific Response Code oracle<br><br>
**Recorded reviews:** `495d69cd`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Discover_Network_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 13](<Discover_Network_Credit_Defect_Demo_Sheet.md#d13>) · [easy-read card 9](<Discover_Network_Credit_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010780** (BR5_TS1_TC24)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-010780.step1.purchase.json`, `TD-TC-010780.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Expected Response Code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-010780.step1.purchase.json, TD-TC-010780.step2.reversal.json. ⚠️<br><br>**Step 4: Action.** An operation-specific Response Code oracle

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r10"></a>10

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-011596 → TD-TC-011596.json (NEEDS_SME `e13834cb`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (6):**<br>TC-011597 → TD-TC-011597.json<br>TC-011606 → TD-TC-011606.json<br>TC-011607 → TD-TC-011607.json<br>TC-011608 → TD-TC-011608.json<br>TC-011611 → TD-TC-011611.json<br>TC-011612 → TD-TC-011612.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`D-13`

</td>
<td align="left" valign="top">

**Chip-read requests carry only a 4-digit expiry, and the compendium does not define chip card data.**<br><br>The requests are chip, contactless or partial-track reads whose card data is only 4 digits. The basis rules describe Track 2 parsing of a swipe and the keyed expiry, so no chip card-data layout is invented.<br><br>**Action:** Resolve the card-data layout against the actual source card data<br><br>**Specification check:**<br>
**ELEM-A-RULE-010** (compendium p.79) [AI review]: "Track 2 swipe → data between sentinels split at =" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=79>)<br><br>
**Recorded reviews:** `e13834cb`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Discover_Network_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 2](<Discover_Network_Credit_Defect_Demo_Sheet.md#d2>) · [easy-read card 5](<Discover_Network_Credit_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011596** (BR5_TS12_TC2)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only Variable Information Indicator value not in its documented valid values → declined"*<br>**Goal:** Variable Information Indicator value not in its documented valid values<br>**File:** `TD-TC-011596.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Step 1 Segment 100 -> CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0927; first Segment 111 table indicator 'AAA' (deliberately broken)` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-011596.json (line 15) and the sidecar. The negative objective is 'Variable Information Indicator value not in its documented valid values', so the entry-mode table's indicator is the deliberate violation and the entry mode cannot be read from it. The basis rules describe Track 2 parsing of a swipe and the keyed expiry; they do not directly define the chip card-data content, so no second violation is asserted. ⚠️<br><br>**Step 4: Action.** Resolve the card-data layout against the actual source card data

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r11"></a>11

</td>
<td align="left" valign="top">

**1 reviewed TC** (2 results)<br>TC-011002 → TD-TC-011002.json (NEEDS_SME `9f6b9295`, NEEDS_SME `ef314044`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Response tables that depend on a request flag cannot be checked from the request alone.**<br><br>These v2026-5 rules describe tables the host returns (K-034, K-038, K-039, K-044, K-045, K-046, K-047) only when the request sets the matching Table 049 sub-table. The opened requests were checked for the flag, but no captured host response is delivered, so the returned table's presence, value and length cannot be certified from the test data.<br><br>**Action:** Check each returned table against its request flag once a captured host response is available<br><br>**Specification check:**<br>
**ADDINFO-RULE-058** (compendium p.265) [AI review]: "Table 039 returned only when request had I-049/26" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=265>)<br>
**ADDINFO-RULE-061** (compendium p.265) [AI review]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=265>)<br><br>
**Recorded reviews:** `9f6b9295` · `ef314044`; **NEEDS_SME** 2; confidence `medium` 2<br>**Detailed report:** [technical sheet, AI review](<Discover_Network_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011002** (BR5_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-011002.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Request I-049/26; response K-039`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; gating sub-table 26 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-011002.json and its sidecar. The request lacks Table 049 sub-table 26, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Check a returned Table 039 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r12"></a>12

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-010779 → TD-TC-010779.json (NEEDS_SME `fe0ef1d7`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The Incremental Authorization transaction number is still a client / simulator value.**<br><br>Table 082 carries an awaited client value. A single original request with a provisional value cannot show that the number is unique per terminal or that it is repeated on every follow-on of the series.<br><br>**Action:** Unique TTN per open original IA; retained across its series<br><br>**Specification check:**<br>
**VARINFO-RULE-196** (compendium p.263) [AI review]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=263>)<br><br>
**Recorded reviews:** `fe0ef1d7`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Discover_Network_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010779** (BR5_TS1_TC23)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-010779.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 111 -> Table 082`<br><br>**Step 2: What the test data sends / setup.** `6773; awaiting_client_value` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-010779.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. ⚠️<br><br>**Step 4: Action.** Unique TTN per open original IA; retained across its series

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r13"></a>13

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-011002 → TD-TC-011002.json (NEEDS_SME `2240c8a7`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (93):**<br>TC-011004 to TC-011007 (4 TCs)<br>TC-011009 to TC-011012 (4 TCs)<br>TC-011015 to TC-011037 (23 TCs)<br>TC-011039 to TC-011041 (3 TCs)<br>TC-011095 to TC-011108 (14 TCs)<br>TC-011237 to TC-011256 (20 TCs)<br>TC-011307 to TC-011320 (14 TCs)<br>TC-011372 to TC-011379 (8 TCs)<br>TC-011408 to TC-011410 (3 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-01`

</td>
<td align="left" valign="top">

**The expiry format for stored credentials (entry mode 10) is not stated in ATL105.**<br><br>The requests use stored-credential entry mode 10. The only expiry-format rule read (MMYY) is for manually keyed cards and cannot decide the stored-credential layout.<br><br>**Action:** Clarify the expiry format for stored credentials<br><br>**Specification check:**<br>
**ELEM-A-RULE-036** (compendium p.80) [AI review]: "Manually keyed card → expiration date MMYY in No. 12" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=80>)<br><br>
**Recorded reviews:** `2240c8a7`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Discover_Network_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 9](<Discover_Network_Credit_Defect_Demo_Sheet.md#d9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011002** (BR5_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-011002.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 100 -> CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0527` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-011002.json. The opened request uses stored-credential entry mode 10, not manual entry. The cited MMYY rule is conditional on manually keyed cards and cannot decide the stored-credential layout. ⚠️<br><br>**Step 4: Action.** Clarify the expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r14"></a>14

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-011127 → TD-TC-011127.step1.auth-only.json, TD-TC-011127.step2.completion.json, TD-TC-011127.step3.totals.json (NEEDS_SME `debcc19f`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (9):**<br>TC-011150 → TD-TC-011150.step1.auth-only.json, TD-TC-011150.step2.completion.json, TD-TC-011150.step3.totals.json<br>TC-011173 → TD-TC-011173.step1.auth-only.json, TD-TC-011173.step2.completion.json, TD-TC-011173.step3.totals.json<br>TC-011193 → TD-TC-011193.step1.auth-only.json, TD-TC-011193.step2.completion.json, TD-TC-011193.step3.totals.json<br>TC-011213 → TD-TC-011213.step1.auth-only.json, TD-TC-011213.step2.completion.json, TD-TC-011213.step3.totals.json<br>TC-011233 → TD-TC-011233.step1.auth-only.json, TD-TC-011233.step2.completion.json, TD-TC-011233.step3.totals.json<br>TC-011253 → TD-TC-011253.step1.auth-only.json, TD-TC-011253.step2.completion.json, TD-TC-011253.step3.totals.json<br>TC-011273 → TD-TC-011273.step1.auth-only.json, TD-TC-011273.step2.completion.json, TD-TC-011273.step3.totals.json<br>TC-011287 → TD-TC-011287.step1.moto-auth-only.json, TD-TC-011287.step2.completion.json, TD-TC-011287.step3.totals.json<br>TC-011317 → TD-TC-011317.step1.moto-auth-only.json, TD-TC-011317.step2.completion.json, TD-TC-011317.step3.totals.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-02`

</td>
<td align="left" valign="top">

**The AO bucket after an Authorization Only flow is not settled.**<br><br>The grand total excludes the AO category, but the rules read do not settle a separate AO bucket after the flow; the arithmetic finding of the same flow is reviewed separately.<br><br>**Action:** Clarify the AO bucket treatment after the flow<br><br>**Specification check:**<br>
**CODE-RULE-053** (compendium p.292) [AI review]: "Grand total excludes AO, SV1, SV3, SV4, HD" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=292>)<br><br>
**Recorded reviews:** `debcc19f`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Discover_Network_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 12](<Discover_Network_Credit_Defect_Demo_Sheet.md#d12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011127** (BR5_TS11_TC20)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-011127.step1.auth-only.json`, `TD-TC-011127.step2.completion.json`, `TD-TC-011127.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Segment 105 -> AO bucket`<br><br>**Step 2: What the test data sends / setup.** `DS  ` ⚠️<br><br>**Step 3: Conclusion.** Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-011127.step1.auth-only.json, TD-TC-011127.step2.completion.json, TD-TC-011127.step3.totals.json. ⚠️<br><br>**Step 4: Action.** Clarify the AO bucket treatment after the flow

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r15"></a>15

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-011280 → TD-TC-011280.step1.moto-auth-only.json, TD-TC-011280.step2.completion.json (NEEDS_SME `55075fdb`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (9):**<br>TC-011281 → TD-TC-011281.step1.moto-auth-only.json, TD-TC-011281.step2.completion.json<br>TC-011283 → TD-TC-011283.step1.moto-auth-only.json, TD-TC-011283.step2.completion.json<br>TC-011287 → TD-TC-011287.step1.moto-auth-only.json, TD-TC-011287.step2.completion.json, TD-TC-011287.step3.totals.json<br>TC-011289 → TD-TC-011289.step1.moto-auth-only.json, TD-TC-011289.step2.completion.json<br>TC-011310 → TD-TC-011310.step1.moto-auth-only.json, TD-TC-011310.step2.completion.json<br>TC-011311 → TD-TC-011311.step1.moto-auth-only.json, TD-TC-011311.step2.completion.json<br>TC-011313 → TD-TC-011313.step1.moto-auth-only.json, TD-TC-011313.step2.completion.json<br>TC-011317 → TD-TC-011317.step1.moto-auth-only.json, TD-TC-011317.step2.completion.json, TD-TC-011317.step3.totals.json<br>TC-011319 → TD-TC-011319.step1.moto-auth-only.json, TD-TC-011319.step2.completion.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-05`

</td>
<td align="left" valign="top">

**The Mail/Phone completion transaction type needs BUYPASS confirmation.**<br><br>The completion of a Mail/Phone Authorization Only is sent with Transaction Type 6; no rule read decides the completion code, so no other code is substituted.<br><br>**Action:** BUYPASS-confirmed Mail/Phone completion Transaction Type<br><br>
**Recorded reviews:** `55075fdb`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Discover_Network_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 7](<Discover_Network_Credit_Defect_Demo_Sheet.md#d7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011280** (BR5_TS19_TC4)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Authorization Only → Mail/Phone Purchase with Sequence Number not matching the original → declined<br>**File:** `TD-TC-011280.step1.moto-auth-only.json`, `TD-TC-011280.step2.completion.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 -> PromptCode`<br><br>**Step 2: What the test data sends / setup.** `6020` ⚠️<br><br>**Step 3: Conclusion.** Opened both Mail/Phone requests and sidecars. The completion step sends Transaction Type 6; the worklist names the completion-code choice as unresolved and no compendium rule read here decides it, so no other code is substituted. Files opened: TD-TC-011280.step1.moto-auth-only.json, TD-TC-011280.step2.completion.json. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed Mail/Phone completion Transaction Type

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r16"></a>16

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-011127 → TD-TC-011127.step1.auth-only.json, TD-TC-011127.step2.completion.json, TD-TC-011127.step3.totals.json (NEEDS_SME `98b4a814`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (33):**<br>TC-011112, TC-011113<br>TC-011115 to TC-011119 (5 TCs)<br>TC-011122, TC-011123, TC-011130, TC-011135, TC-011136<br>TC-011138 to TC-011142 (5 TCs)<br>TC-011145, TC-011146, TC-011150, TC-011153<br>TC-011515 to TC-011518 (4 TCs)<br>TC-011521, TC-011522<br>TC-011527 to TC-011530 (4 TCs)<br>TC-011533, TC-011534<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-05`

</td>
<td align="left" valign="top">

**Chip data on an EMV completion: the requirement is to be confirmed.**<br><br>The completion of an EMV authorization carries no chip-data segment; no compendium rule read decides this completion-specific requirement.<br><br>**Action:** BUYPASS-confirmed chip-data requirements for this EMV completion<br><br>
**Recorded reviews:** `98b4a814`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Discover_Network_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 10](<Discover_Network_Credit_Defect_Demo_Sheet.md#d10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011127** (BR5_TS11_TC20)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-011127.step1.auth-only.json`, `TD-TC-011127.step2.completion.json`, `TD-TC-011127.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Step 2 -> Segment 130`<br><br>**Step 2: What the test data sends / setup.** `(absent)` ⚠️<br><br>**Step 3: Conclusion.** Opened the original EMV request, the completion and their sidecars. The completion carries no chip-data segment; the worklist supplies no compendium basis that decides this completion-specific requirement. Files opened: TD-TC-011127.step1.auth-only.json, TD-TC-011127.step2.completion.json, TD-TC-011127.step3.totals.json. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed chip-data requirements for this EMV completion

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r17"></a>17

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-011327 → TD-TC-011327.step1.return.json, TD-TC-011327.step2.totals.json (NEEDS_SME `59fadbad`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (7):**<br>TC-011336 → TD-TC-011336.step1.return.json, TD-TC-011336.step2.totals.json<br>TC-011345 → TD-TC-011345.step1.return.json, TD-TC-011345.step2.totals.json<br>TC-011354 → TD-TC-011354.step1.return.json, TD-TC-011354.step2.totals.json<br>TC-011362 → TD-TC-011362.step1.return.json, TD-TC-011362.step2.totals.json<br>TC-011370 → TD-TC-011370.step1.return.json, TD-TC-011370.step2.totals.json<br>TC-011378 → TD-TC-011378.step1.return.json, TD-TC-011378.step2.totals.json<br>TC-011386 → TD-TC-011386.step1.return.json, TD-TC-011386.step2.totals.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-06`

</td>
<td align="left" valign="top">

**ATL105 does not define the sign of a negative totals amount after a return.**<br><br>A Merchandise Return reduces the dollar total; no signed representation of a negative amount is defined and the sidecars await the device totals.<br><br>**Action:** BUYPASS-confirmed encoding of a negative amount after the return<br><br>**Specification check:**<br>
**CODE-RULE-052** (compendium p.292) [AI review]: "Merchandise Return +count/−amount" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=292>)<br><br>
**Recorded reviews:** `59fadbad`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Discover_Network_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 17](<Discover_Network_Credit_Defect_Demo_Sheet.md#d17>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011327** (BR5_TS21_TC8)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-011327.step1.return.json`, `TD-TC-011327.step2.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Segment 105 -> totals`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-011327.step1.return.json, TD-TC-011327.step2.totals.json. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed encoding of a negative amount after the return

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r18"></a>18

</td>
<td align="left" valign="top">

**42 TCs** (validator rule `PARTIAL_APPROVAL_PRECONDITION`)<br>TC-010782, TC-010783, TC-010826, TC-010827, TC-010868, TC-010869<br>TC-010907, TC-010908, TC-010946, TC-010947, TC-010985, TC-010986<br>TC-011026, TC-011027, TC-011064, TC-011065, TC-011120, TC-011121<br>TC-011143, TC-011144, TC-011168, TC-011169, TC-011188, TC-011189<br>TC-011208, TC-011209, TC-011228, TC-011229, TC-011248, TC-011249<br>TC-011268, TC-011269, TC-011519, TC-011520, TC-011531, TC-011532<br>TC-011545, TC-011546, TC-011555, TC-011556, TC-011565, TC-011566<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME confirmation**<br>(Other points to confirm)<br>`S-05`

</td>
<td align="left" valign="top">

**A partial approval needs a client test card with a balance below the amount.**<br><br>**What the validator reports:**<br>• Step 1 needs a partial-approval test card: Step 1 expects Response Code F (partial approval). BUYPASS returns F only when Partial Approval Indicator 1 is sent and the network approves less than the $15.00 requested, so the test needs a card whose available balance is below $15.00.<br><br>**How to check:** See finding text.<br><br>**Action:**<br>• Client to supply a partial-approval test card or simulator trigger (the test case is already 'needs_client_input').<br><br>
**Detailed report:** [technical sheet, Defect 10](<Discover_Network_Credit_Defect_Demo_Sheet.md#d10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010782** (BR5_TS1_TC26)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved"*<br>**Goal:** Valid flow: Purchase/Capture partially approved → Purchase Reversal for the approved amount<br>**File:** `TD-TC-010782.step1.purchase.json`, `TD-TC-010782.step2.void.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-010782.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`083`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`6011554611364530`**<br>• **Card Discretionary Block Data** = **`290120126945928`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-010782.step2.void.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`077`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `020`<br>• **Account Number** = **`6011554611364530`**<br>• **Card Discretionary Block Data** = **`2901`**<br>• **Nonfuel Amount** = **`750`**<br>• **Approval Number** = **`TH4XC7`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** Step 1 needs a partial-approval test card ⚠️<br>• **Where** = `test case step 1 expected Response Code`<br>• **Actual** = `F` ⚠️<br>• **Expected** = Client to supply a partial-approval test card or simulator trigger (the test case is already 'needs_client_input').<br><br>**Why:** Step 1 expects Response Code F (partial approval). BUYPASS returns F only when Partial Approval Indicator 1 is sent and the network approves less than the $15.00 requested, so the test needs a card whose available balance is below $15.00.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r19"></a>19

</td>
<td align="left" valign="top">

**818 TCs** (validator rule `TERMINAL_PLACEHOLDER`)<br>TC-010759 to TC-010845 (87 TCs)<br>TC-010847 to TC-010850 (4 TCs)<br>TC-010852 to TC-010855 (4 TCs)<br>TC-010858 to TC-010862 (5 TCs)<br>TC-010864 to TC-010885 (22 TCs)<br>TC-010887 to TC-010890 (4 TCs)<br>TC-010892 to TC-010895 (4 TCs)<br>TC-010898 to TC-010902 (5 TCs)<br>TC-010904 to TC-010923 (20 TCs)<br>TC-010925 to TC-010928 (4 TCs)<br>TC-010930 to TC-010933 (4 TCs)<br>TC-010936 to TC-010940 (5 TCs)<br>TC-010942<br>TC-010944 to TC-010961 (18 TCs)<br>TC-010963<br>TC-010965 to TC-010968 (4 TCs)<br>TC-010970 to TC-010973 (4 TCs)<br>TC-010976 to TC-010980 (5 TCs)<br>TC-010982 to TC-011000 (19 TCs)<br>TC-011002<br>TC-011004 to TC-011007 (4 TCs)<br>TC-011009 to TC-011012 (4 TCs)<br>TC-011015 to TC-011037 (23 TCs)<br>TC-011039 to TC-011042 (4 TCs)<br>TC-011044 to TC-011047 (4 TCs)<br>TC-011049 to TC-011052 (4 TCs)<br>TC-011055 to TC-011059 (5 TCs)<br>TC-011061 to TC-011597 (537 TCs)<br>TC-011599<br>TC-011601 to TC-011603 (3 TCs)<br>TC-011605 to TC-011612 (8 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Terminal Identifier is a generated placeholder)<br>`I-01`

</td>
<td align="left" valign="top">

**The Terminal Identifier is a generated placeholder, yet the test cases are marked ready.**<br><br>**What the validator reports:**<br>• The Terminal Identifier is a placeholder: The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.<br><br>**BA explanation:** *"Every request uses a made-up terminal. BUYPASS only accepts terminals it has set up, so these tests cannot run until the real Terminal ID is supplied - and they should not be 'ready' until then."*<br><br>**Expected:** Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.<br><br>**How to check:** merchant_provenance = placeholder; flags MERCHANT_PLACEHOLDER.<br><br>**Action:**<br>• Client / BUYPASS supply the real Terminal Identifier of the merchant's terminal; every step uses it and the Segment 100 length is recalculated.<br>• A test case with a placeholder terminal has a status other than 'ready'.<br>• A regression check flags 'ready' test cases whose merchant is a placeholder.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "The Terminal Identifier must be assigned by and set up at BUYPASS." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code)." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br><br>
**Detailed report:** [technical sheet, Defect 4](<Discover_Network_Credit_Defect_Demo_Sheet.md#d4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010759** (BR5_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-010759.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`6011732442251890`**<br>• **Card Discretionary Block Data** = **`320820158451887`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`** ⚠️<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is awaited.** The Terminal Identifier is a placeholder ⚠️<br>• **Where** = `Standard Message Data Segment -> TerminalIdentifier (every step)`<br>• **Actual** = `JX41894821001` ⚠️<br>• **Expected** = Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location.<br><br>**Why:** The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r20"></a>20

</td>
<td align="left" valign="top">

**243 TCs** (validator rules: `EMV_CA_CHECKSUM_SAMPLE` 243, `EMV_PLACEHOLDER_CRYPTO` 243, `EMV_CONTACTLESS_TEMPLATE` 123)<br>TC-010759 to TC-010843 (85 TCs)<br>TC-011109 to TC-011154 (46 TCs)<br>TC-011321 to TC-011338 (18 TCs)<br>TC-011388 to TC-011395 (8 TCs)<br>TC-011414 to TC-011417 (4 TCs)<br>TC-011428 to TC-011431 (4 TCs)<br>TC-011442 to TC-011449 (8 TCs)<br>TC-011465 to TC-011468 (4 TCs)<br>TC-011479, TC-011480<br>TC-011486 to TC-011497 (12 TCs)<br>TC-011513 to TC-011536 (24 TCs)<br>TC-011569 to TC-011580 (12 TCs)<br>TC-011593 to TC-011597 (5 TCs)<br>TC-011599<br>TC-011601 to TC-011603 (3 TCs)<br>TC-011605 to TC-011609 (5 TCs)<br>TC-011611, TC-011612<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(EMV chip data is generated, not from a card / simulator)<br>`I-04`

</td>
<td align="left" valign="top">

**EMV chip data is generated, not captured from a card or simulator.**<br><br>**What the validator reports:**<br>• The CA Public Key File Checksum is a sample value: The format is right (25 digits), but the value must be the checksum received in the device's last CA Public Key File Load; the test case marks it as a configured test-data value.<br>• Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders: ATL105 requires the exact values from the card-to-terminal interface; generated values cannot be authenticated by the issuer.<br>• Contactless chip data reuses the contact tag set: The contactless request carries the same tags as the contact requests and no contactless-specific tag (9F6E, 9F6D, 9F7C, 9F66). ATL105 Appendix R lists an example only, so this cannot be decided from the spec.<br><br>**BA explanation:** *"Cryptogram, counters and terminal results in the chip data are generated values. The issuer cannot validate them, so the test needs chip data from the client's test card or simulator."*<br><br>**Expected:** Confirm the checksum of the host's current CA Public Key file before execution. Produce the chip data with a card simulator / HSM before execution.<br><br>**How to check:** See the EMV finding text in the guide / sheet.<br><br>**Action:**<br>• Element 190 comes from the client's test card or simulator; the CA Public Key checksum comes from the current key load.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.470** (printed 13-137), Element 187 CA Public Key File Checksum (Chapter 13): "Once received, the checksum must be used for all subsequent EMV transaction requests from this device." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=470>)<br>
**ATL105 2026-3, PDF p.471** (printed 13-138), Element 190 EMV Chip Data (Chapter 13): "All data elements must contain the exact values that were present on the card to terminal interface." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=471>)<br>
**ATL105 2026-3, PDF p.690** (printed Appendix R-1), Appendix R. EMV Chip Data Example: "The below table does not contain complete list of tags." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=690>)<br><br>
**Detailed report:** [technical sheet, Defect 8](<Discover_Network_Credit_Defect_Demo_Sheet.md#d8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010759** (BR5_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-010759.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`6011732442251890`**<br>• **Card Discretionary Block Data** = **`320820158451887`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.** ⚠️<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is awaited.** The CA Public Key File Checksum is a sample value ⚠️<br>• **Where** = `EMV Request Data Segment -> CAPublicKeyFileChecksum (every EMV request)`<br>• **Actual** = `2012091700000100000102171` ⚠️<br>• **Expected** = Confirm the checksum of the host's current CA Public Key file before execution.<br><br>**Why:** The format is right (25 digits), but the value must be the checksum received in the device's last CA Public Key File Load; the test case marks it as a configured test-data value.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r21"></a>21

</td>
<td align="left" valign="top">

**74 TCs** (validator rule `TOTALS_VERSION_PLACEHOLDER`)<br>TC-010790, TC-010791, TC-010834, TC-010835, TC-010876, TC-010877<br>TC-010915, TC-010916, TC-010954, TC-010955, TC-010993, TC-010994<br>TC-011034, TC-011035, TC-011072, TC-011073, TC-011092, TC-011093<br>TC-011106, TC-011107<br>TC-011126 to TC-011128 (3 TCs)<br>TC-011149 to TC-011151 (3 TCs)<br>TC-011172 to TC-011174 (3 TCs)<br>TC-011192 to TC-011194 (3 TCs)<br>TC-011212 to TC-011214 (3 TCs)<br>TC-011232 to TC-011234 (3 TCs)<br>TC-011252 to TC-011254 (3 TCs)<br>TC-011272 to TC-011274 (3 TCs)<br>TC-011286 to TC-011288 (3 TCs)<br>TC-011316 to TC-011318 (3 TCs)<br>TC-011326, TC-011327, TC-011335, TC-011336, TC-011344, TC-011345<br>TC-011353, TC-011354, TC-011361, TC-011362, TC-011369, TC-011370<br>TC-011377, TC-011378, TC-011385, TC-011386, TC-011389, TC-011393<br>TC-011397, TC-011400, TC-011403, TC-011406, TC-011409, TC-011412<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Totals Request device versions are generated placeholders)<br>`I-05`

</td>
<td align="left" valign="top">

**Totals Request device versions are generated placeholders.**<br><br>**What the validator reports:**<br>• The device version fields of the Totals Request are generated values: ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.<br><br>**Expected:** Use the versions of the certified device that runs the test.<br><br>**How to check:** Hardware/Software/Firmware Version hold random strings.<br><br>**Action:**<br>• Client to supply the versions of the certified device.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.379** (printed 13-46), Element 43 Hardware Version (Chapter 13): "Fixed length of four or eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=379>)<br>
**ATL105 2026-3, PDF p.407** (printed 13-74), Element 96 Software Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=407>)<br>
**ATL105 2026-3, PDF p.377** (printed 13-44), Element 39 Firmware Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=377>)<br><br>
**Detailed report:** [technical sheet, Defect 11](<Discover_Network_Credit_Defect_Demo_Sheet.md#d11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010790** (BR5_TS1_TC34)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-010790.step1.purchase.json`, `TD-TC-010790.step2.reversal.json`, `TD-TC-010790.step3.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-010790.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`083`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`6011963443588416`**<br>• **Card Discretionary Block Data** = **`270920129082016`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-010790.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `020`<br>• **Account Number** = **`6011963443588416`**<br>• **Card Discretionary Block Data** = **`2709`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`6YK66V`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-010790.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`084`** ⚠️<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br><br>**What is awaited.** The device version fields of the Totals Request are generated values ⚠️<br>• **Where** = `TD-TC-010790.step3.totals.json -> Totals Data Segment`<br>• **Actual** = `QV988VON, CBP16XLP, 91XSAYFE` ⚠️<br>• **Expected** = Use the versions of the certified device that runs the test.<br><br>**Why:** ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r22"></a>22

</td>
<td align="left" valign="top">

**8 TCs** (validator rule `X_CONDITION_AWAITED`)<br>TC-010799 → TD-TC-010799.json<br>TC-010841 → TD-TC-010841.json<br>TC-010882 → TD-TC-010882.json<br>TC-010921 → TD-TC-010921.json<br>TC-010960 → TD-TC-010960.json<br>TC-010999 → TD-TC-010999.json<br>TC-011040 → TD-TC-011040.json<br>TC-011078 → TD-TC-011078.json

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Claimed table not in the test data yet - the test case lists it as client data to supply)<br>`I-10`

</td>
<td align="left" valign="top">

**Claimed table not in the test data yet - the test case lists it as client data to supply.**<br><br>**What the validator reports:**<br>• AVS data (Table 003) is not in the test data yet - the test case waits for client data: tx_legs[0].response_tables expects Segment 112 Table 003 AVS or NVS or Both Information; the request does not send AVS data (Table 003) yet and the test case lists it as client data ("Table 034 Name Verification Service (NVS) Information data from the merchant's configuration (the layout gives no single spec value) - p.579 AVS-mismatch test card/address. Terminal Identifier of merc").<br><br>**Expected:** Send Table 003 in Segment 111 with the cardholder's ZIP Code (5 characters + 4 spaces, or ZIP+4) and street address (up to 20 characters) from the client's test card data, recalculate the Segment 111 length and assert the AVS result in Segment 112 Table 003 - or drop the AVS expectation. AVS is used primarily for non-face-to-face transactions (mail/phone order, CAT), so confirm the card-present variants with BUYPASS.<br><br>**How to check:** test_objective names the table; open_items names it as client data; the status is not 'ready'.<br><br>**Action:**<br>• Client to supply the table data; then add the table to Segment 111 and recalculate its length.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.426** (printed 13-93), Element 116 Additional Information Indicator (Chapter 13): "A Financial Transaction Request initiates transmittal of AVS information (003) and CVV information (004) in a Financial Transaction Response." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=426>)<br>
**ATL105 2026-3, PDF p.84** (printed 10-7), Section 10.1.3 Address Verification Service: "The device sends a transaction request to BUYPASS containing the AVS information in the Variable Information Data Segment" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=84>)<br>
**ATL105 2026-3, PDF p.84** (printed 10-7), Section 10.1.3 Address Verification Service: "The authorizer returns a response containing both the transaction authorization Response Code and the AVS information in the Additional Information Data Segment" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=84>)<br>
**ATL105 2026-3, PDF p.84** (printed 10-7), Section 10.1.3 Address Verification Service: "Address Verification Service (AVS) is a credit card authorization tool used for transactions performed primarily in a non-face-to-face environment, such as mail order, phone order, or customer-activated terminal (CAT)." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=84>)<br>
**ATL105 2026-3, PDF p.419** (printed 13-86), Element 113 Variable Information (Chapter 13): "When Element No. 111 (Variable Information Indicator) has a value of 003 (AVS indicator), address information (street name, ZIP Code™/ZIP+4®) is included here." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=419>)<br><br>
**Detailed report:** [technical sheet, Defect 15](<Discover_Network_Credit_Defect_Demo_Sheet.md#d15>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010799** (BR5_TS1_TC43)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Name Verification Service (NVS) Information, response table checked → approved"*<br>**Goal:** Response / oracle check: Purchase/Capture sending Table 034 Name Verification Service (NVS) Information → response table checked<br>**File:** `TD-TC-010799.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`6011732442251890`**<br>• **Card Discretionary Block Data** = **`320820158451887`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `118`.** ⚠️<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• Table `034` **Name Verification Service (NVS)**: Length = **`070`**, Data = `2042…0` (70 characters)<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is awaited.** AVS data (Table 003) is not in the test data yet - the test case waits for client data ⚠️<br>• **Where** = `TD-TC-010799.json -> Variable Information Data Segment`<br>• **Actual** = `Segment 111 tables sent: 005, 030, 031, 034; expected back: Segment 112 Table 003 AVS or NVS or Both Information` ⚠️<br>• **Expected** = Send Table 003 in Segment 111 with the cardholder's ZIP Code (5 characters + 4 spaces, or ZIP+4) and street address (up to 20 characters) from the client's test card data, recalculate the Segment 111 length and assert the AVS result in Segment 112 Table 003 - or drop the AVS expectation. AVS is used primarily for non-face-to-face transactions (mail/phone order, CAT), so confirm the card-present variants with BUYPASS.<br><br>**Why:** tx_legs[0].response_tables expects Segment 112 Table 003 AVS or NVS or Both Information; the request does not send AVS data (Table 003) yet and the test case lists it as client data ("Table 034 Name Verification Service (NVS) Information data from the merchant's configuration (the layout gives no single spec value) - p.579 AVS-mismatch test card/address. Terminal Identifier of merc").

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r23"></a>23

</td>
<td align="left" valign="top">

**104 TCs** (validator rule `KB_DECLARED_STAND_IN`)<br>Reviewed by the AI: TC-010798 (CONFIRMED `f9e51731`), TC-010792 (CONFIRMED `8b4cba14`)<br>TC-010792, TC-010798, TC-010822, TC-010840, TC-010878, TC-010881<br>TC-010917, TC-010920, TC-010956, TC-010959, TC-010995, TC-010998<br>TC-011039, TC-011074, TC-011077, TC-011094, TC-011108, TC-011130<br>TC-011131, TC-011153, TC-011154, TC-011175, TC-011176, TC-011195<br>TC-011196, TC-011215, TC-011216, TC-011235, TC-011236, TC-011255<br>TC-011256, TC-011275, TC-011276<br>TC-011289 to TC-011300 (12 TCs)<br>TC-011319, TC-011320, TC-011329, TC-011338, TC-011346, TC-011355<br>TC-011363, TC-011371, TC-011379, TC-011387, TC-011391, TC-011395<br>TC-011398, TC-011401, TC-011404, TC-011407, TC-011410, TC-011413<br>TC-011415, TC-011417, TC-011419, TC-011421, TC-011423, TC-011425<br>TC-011427, TC-011429, TC-011431, TC-011433, TC-011435, TC-011437<br>TC-011439, TC-011441, TC-011445, TC-011449, TC-011452, TC-011455<br>TC-011458, TC-011461, TC-011464, TC-011466, TC-011468, TC-011470<br>TC-011472, TC-011474, TC-011476, TC-011478, TC-011491, TC-011497<br>TC-011502, TC-011507, TC-011512, TC-011524, TC-011536, TC-011548<br>TC-011558, TC-011568<br>TC-011606 to TC-011608 (3 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value))<br>`I-12`

</td>
<td align="left" valign="top">

**Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value).**<br><br>**What the validator reports:**<br>• Declared stand-in (awaiting_client_value): Account Number: Declared stand-in: test_data_meta/TD-TC-010798.meta.json lists AccountNumber = '6011662411517890' as awaiting_client_value (replaced by client outcome test card (config/test_data/issuer_outcome_profiles.json)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '6011662411517890'.<br><br>**Why it matters:** Declared stand-in: test_data_meta/TD-TC-010792.meta.json lists EncryptedPINBlockData = '7B8798D87DCBE546BD6AE8B759EB6D83A095' as awaiting_client_value (replaced by DUKPT KSN + PIN block from the client's online-PIN test card and key (p.382)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '7B8798D87DCBE546BD6AE8B759EB6D83A095'.<br><br>**Expected:** Client to supply the value; recalculate the segment length when it is filled in.<br><br>**How to check:** Open the step's test_data_meta/&lt;file&gt;.meta.json: valueSubstitutions lists the field with kind awaiting_client_value; the test case lists it in awaiting_inputs.<br><br>**Action:**<br>• Client to supply the value; recalculate the segment length when it is filled in.<br><br>**AI review:** **CONFIRMED** for TC-010798 (`f9e51731`): Opened TD-TC-010798.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.; **CONFIRMED** for TC-010792 (`8b4cba14`): Opened TD-TC-010792.json (line 16) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.<br><br>
**Detailed report:** [technical sheet, Defect 14](<Discover_Network_Credit_Defect_Demo_Sheet.md#d14>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010798** (BR5_TS1_TC42)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** Response / oracle check: Purchase/Capture → declined (issuer decline)<br>**File:** `TD-TC-010798.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`6011662411517890`** ⚠️<br>• **Card Discretionary Block Data** = **`271120113695629`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is awaited.** Declared stand-in (awaiting_client_value): Account Number ⚠️<br>• **Where** = `TD-TC-010798.json -> Standard Message Data Segment -> AccountNumber`<br>• **Actual** = `6011662411517890` ⚠️<br>• **Expected** = Client to supply the value; recalculate the segment length when it is filled in.<br><br>**Why:** Declared stand-in: test_data_meta/TD-TC-010798.meta.json lists AccountNumber = '6011662411517890' as awaiting_client_value (replaced by client outcome test card (config/test_data/issuer_outcome_profiles.json)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '6011662411517890'.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r24"></a>24

</td>
<td align="left" valign="top">

**All 820 TCs** by status (`status` field in `test_cases.jsonl`):<br>• **`pending_sme`**: **132**<br>• **`needs_client_input`**: **602**<br>• **`requires_review`**: **82**<br>• **`blocked_verification`**: **1** (TC-010865)<br>• **`ready`**: **3** (TC-013941, TC-011600, TC-011601)<br><br>Scenario mapping (`requirements_scenarios\business_scenarios.json`): `valid` 141, `unconfirmed` 32, `spec_implied` 7, `valid_conditional` 2; open SME questions: 9<br><br>Validator result: FAIL 819 · REVIEW 1

</td>
<td align="left" valign="top">

**Execution readiness blocker**

</td>
<td align="left" valign="top">

**Only 3 of 820 test cases are marked ready to run.**<br><br>The generator gives every TC a **status**:<br>• **`pending_sme`** (132): the TC's scenario is not confirmed (`scenario_status` = `unconfirmed` on 132 TCs, `requires_sme` = true on 132). The generator's mapping of this BR's dimension pairs waits for an SME answer: `open_pair_questions.json` lists **9** questions (`txn_category-entry_mode` 8, `program-entry_mode` 1).<br>• **`needs_client_input`** (602): waiting for client values (rows 19-23).<br>• **`requires_review`** (82): a reviewer must check the TC before it runs.<br>• **`blocked_verification`** (1): the generator's own verification failed, e.g. TC-010865: *"FORMAT_INVALID: 1 sent value(s) outside their element's character type / length (TC-010865 Card Discretionary Block Data='TEST/CARDHOLDER^31111019' (AN, max 51))"*.<br>• **`ready`** (3): TC-013941, TC-011600, TC-011601.<br><br>**Client inputs named in the TCs** (`awaiting_inputs`, TCs that name them):<br>• Terminal Identifier registered with BUYPASS (the merchant is a placeholder): 633<br>• Segment 114 client capability: Does the merchant send SKU data?: 184<br>• Segment 153 client capability: Is the merchant entitled to First Data provisioned Network Tokens?: 184<br>• Segment 104 client capability: Purchase-card (commercial) test card and the merchant's purchase-card data (Purchase Code, tax/freight/duty, ship-to).: 132<br>• Segment 108 client capability: Loyalty program data (loyalty card / unit of work) for loyalty-with-payment tests.: 132<br>• Segment 123 SME decision: SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized' (MasterCard Token / DSRP / Visa TAVV), making Segment 123 re…: 93<br><br>**SME notes in the TCs** (`conformance_notes`): *"EMV AID for DISCOVER_NETWORK CREDIT pending SME (SME-EMV-01)"* (244 TCs)<br><br>**Effect:** the run set is generated and validated, but almost none of it can be executed yet.<br><br>**Action:** the SME answers the open mapping questions (unblocks the `pending_sme` TCs), the client supplies the awaited values (rows 19-23), and the generator rechecks the blocked TCs.

</td>
<td align="left" valign="top">

**Test case:** **TC-013941** (BR5_TS21_TC1), a `ready` TC<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return required Standard Message Data Segment omitted → declined"*<br>**Goal:** required segment 100 Standard Message Data Segment omitted<br>**File:** `TD-TC-013941.json`, status `ready`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 3: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Why it is ready.**<br>• `status` = `ready` ✅ - the only status that can run as delivered<br>• Test type: `Single rule broken`, polarity `Negative`; `scenario_status` = `valid`<br>• `awaiting_inputs`: none - no client value to wait for ✅<br>• Contrast: the BR's first happy path TC-010759 is `needs_client_input`, awaiting *"Terminal Identifier of merchant M01 registered with the host (merchants.json terminal_id); JX41894821001 is a same-layout generated value"* ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r25"></a>25

</td>
<td align="left" valign="top">

**817 TCs** affected; **1,552 findings** (no test-data change for the rejected examples)<br>Validator rule → findings / TCs:<br>• `FIELD_2` (D-09/D-11) → 1,336 / 817<br>• `FIELD_105_13` (D-11) → 54 / 54<br>• `COF_INDICATORS_MISSING` (D-09/D-11) → 162 / 94

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(rules written for MasterCard Credit)

</td>
<td align="left" valign="top">

**The validator applies MasterCard Credit rules to this credit BR, so these findings do not fit the card family under test.**<br><br>Validator result of this BR: FAIL 819 of 820 TCs (MasterCard Credit itself: FAIL 34 of 839). The rules concerned:<br>• **`FIELD_2`** expects the MasterCard account range 51-55 / 2221-2720 on every card (row 26)<br>• **`FIELD_105_13`** expects the CC (MasterCard / Visa) bucket on every Totals Request (row 28)<br>• **`COF_INDICATORS_MISSING`** expects the MasterCard MIT/CIT table (Table 056 sub-table 09) on credential-on-file requests (row 27)<br><br>**Review:** the AI review rejected the reviewed example of each rule (rows named above). The other findings of the same rules were not reviewed one by one; they stay listed in the easy-read sheet. This is a validator limitation, not proof that every listed request is correct.<br><br>**Action (framework owners):** make these rules network-aware before the next run. **Don't raise them as test-data defects** without checking the card family's own rules.

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** network-specific validation<br><br>**Step 1: Which rules?** The 3 validator rules in column 2. ⚠️<br><br>**Step 2: What was checked.** One reviewed example per rule, rejected with the evidence in its own row.<br><br>**Step 3: What is missing.** The other findings of those rules were not reviewed one by one.<br><br>**Step 4: Action.** Read the rows named in the description, then check the remaining TCs of a rule only if the rule is made network-aware.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r26"></a>26

</td>
<td align="left" valign="top">

**4 reviewed TCs**<br>TC-010773 → TD-TC-010773.step1.purchase.json, TD-TC-010773.step2.reversal.json (REJECTED `65f9fb9b`)<br>TC-010759 → TD-TC-010759.json (REJECTED `46528b6a`)<br>TC-010798 → TD-TC-010798.json (REJECTED `834faae7`)<br>TC-011291 → TD-TC-011291.json (REJECTED `ba9bb55f`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (813):**<br>TC-010760 to TC-010772 (13 TCs)<br>TC-010774 to TC-010797 (24 TCs)<br>TC-010799 to TC-010845 (47 TCs)<br>TC-010847 to TC-010850 (4 TCs)<br>TC-010852 to TC-010855 (4 TCs)<br>TC-010858 to TC-010862 (5 TCs)<br>TC-010864 to TC-010885 (22 TCs)<br>TC-010887 to TC-010890 (4 TCs)<br>TC-010892 to TC-010895 (4 TCs)<br>TC-010898 to TC-010902 (5 TCs)<br>TC-010904 to TC-010923 (20 TCs)<br>TC-010925 to TC-010928 (4 TCs)<br>TC-010930 to TC-010933 (4 TCs)<br>TC-010936 to TC-010940 (5 TCs)<br>TC-010942<br>TC-010944 to TC-010961 (18 TCs)<br>TC-010963<br>TC-010965 to TC-010968 (4 TCs)<br>TC-010970 to TC-010973 (4 TCs)<br>TC-010976 to TC-010980 (5 TCs)<br>TC-010982 to TC-011000 (19 TCs)<br>TC-011002<br>TC-011004 to TC-011007 (4 TCs)<br>TC-011009 to TC-011012 (4 TCs)<br>TC-011015 to TC-011037 (23 TCs)<br>TC-011039 to TC-011042 (4 TCs)<br>TC-011044 to TC-011047 (4 TCs)<br>TC-011049 to TC-011052 (4 TCs)<br>TC-011055 to TC-011059 (5 TCs)<br>TC-011061 to TC-011290 (230 TCs)<br>TC-011292 to TC-011597 (306 TCs)<br>TC-011599 to TC-011603 (5 TCs)<br>TC-011605 to TC-011610 (6 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-09`, `D-11`

</td>
<td align="left" valign="top">

**The account number fits its own card brand; the MasterCard range does not apply.**<br><br>The validator applies the MasterCard range 51-55 / 2221-2720 to every card. The reviewed numbers belong to the network's own brand, are up to 24 digits and pass the check-digit test.<br><br>**Conclusion:** A 16-digit Discover Network Credit account number with a valid check digit; the MasterCard range does not apply<br><br>**Specification check:**<br>
**ELEM-A-RULE-003** (compendium p.79) [AI review]: "variable, ≤24 bytes" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=79>)<br><br>
**Recorded reviews:** `65f9fb9b` · `46528b6a` · `834faae7` · `ba9bb55f`; **REJECTED** 4; confidence `high` 4<br>**Detailed report:** [technical sheet, AI review](<Discover_Network_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 1](<Discover_Network_Credit_Defect_Demo_Sheet.md#d1>) · [technical sheet, Defect 5](<Discover_Network_Credit_Defect_Demo_Sheet.md#d5>) · [easy-read card 2](<Discover_Network_Credit_Defect_Sheet_Easy_Read.md#p2>) · [easy-read card 6](<Discover_Network_Credit_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010773** (BR5_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-010773.step1.purchase.json`, `TD-TC-010773.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 100 -> AccountNumber`<br><br>**Step 2: What the test data sends / setup.** `6011821968912124 (BIN 601182, 16 digits, check digit valid)` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-010773.step1.purchase.json line 14. The validator applies the MasterCard range 51-55 / 2221-2720 to every card, but this is a test of Discover Network Credit; the ATL105 Account Number format is variable up to 24 bytes and the value passes the check-digit test, so the MasterCard-range finding is a framework false positive for this network.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** A 16-digit Discover Network Credit account number with a valid check digit; the MasterCard range does not apply

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r27"></a>27

</td>
<td align="left" valign="top">

**2 reviewed TCs**<br>TC-011015 → TD-TC-011015.step1.purchase.json, TD-TC-011015.step2.reversal.json (REJECTED `2d69f27c`)<br>TC-011002 → TD-TC-011002.json (REJECTED `5d7a8c04`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (92):**<br>TC-011004 to TC-011007 (4 TCs)<br>TC-011009 to TC-011012 (4 TCs)<br>TC-011016 to TC-011037 (22 TCs)<br>TC-011039 to TC-011041 (3 TCs)<br>TC-011095 to TC-011108 (14 TCs)<br>TC-011237 to TC-011256 (20 TCs)<br>TC-011307 to TC-011320 (14 TCs)<br>TC-011372 to TC-011379 (8 TCs)<br>TC-011408 to TC-011410 (3 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-09`, `D-11`

</td>
<td align="left" valign="top">

**The MasterCard MIT/CIT table is not required for this card brand.**<br><br>The credential-on-file requests already send Table 032/08 and Table 049/02; the only missing item the validator names is Table 056 sub-table 09, which ATL105 describes for the MasterCard card type.<br><br>**Conclusion:** No Table 056 sub-table 09 for a Discover Network Credit card; the COF indicators 032/08 and 049/02 are sent<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.142** (printed 10-65) [AI review]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=142>)<br><br>
**Recorded reviews:** `2d69f27c` · `5d7a8c04`; **REJECTED** 2; confidence `high` 2<br>**Detailed report:** [technical sheet, AI review](<Discover_Network_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 5](<Discover_Network_Credit_Defect_Demo_Sheet.md#d5>) · [technical sheet, Defect 1](<Discover_Network_Credit_Defect_Demo_Sheet.md#d1>) · [easy-read card 3](<Discover_Network_Credit_Defect_Sheet_Easy_Read.md#p3>) · [easy-read card 7](<Discover_Network_Credit_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011015** (BR5_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-011015.step1.purchase.json`, `TD-TC-011015.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Step 1 Segment 111 -> Table 056 sub-table 09`<br><br>**Step 2: What the test data sends / setup.** `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-011015.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a Discover Network Credit test.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** No Table 056 sub-table 09 for a Discover Network Credit card; the COF indicators 032/08 and 049/02 are sent

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r28"></a>28

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-010791 → TD-TC-010791.step1.purchase.json, TD-TC-010791.step2.totals.json (REJECTED `9f07d88d`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (53):**<br>TC-010835, TC-010877, TC-010916, TC-010955, TC-010994, TC-011035<br>TC-011073, TC-011093, TC-011107, TC-011127, TC-011128, TC-011150<br>TC-011151, TC-011173, TC-011174, TC-011193, TC-011194, TC-011213<br>TC-011214, TC-011233, TC-011234, TC-011253, TC-011254, TC-011273<br>TC-011274, TC-011287, TC-011288, TC-011317, TC-011318, TC-011326<br>TC-011327, TC-011335, TC-011336, TC-011344, TC-011345, TC-011353<br>TC-011354, TC-011361, TC-011362, TC-011369, TC-011370, TC-011377<br>TC-011378, TC-011385, TC-011386, TC-011389, TC-011393, TC-011397<br>TC-011400, TC-011403, TC-011406, TC-011409, TC-011412<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-11`

</td>
<td align="left" valign="top">

**The totals card label matches this card family; the CC bucket does not apply.**<br><br>The validator expects the CC bucket of a MasterCard Credit card on every Totals Request; Section 9.2 lists the category that the reviewed label names (AO, TE, DS, DB, FL, PR, CK, EF).<br><br>**Conclusion:** 'DS' (Section 9.2 category of this flow), as sent<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.69** (printed 9-7) [AI review]: "DS Discover® Network, Diners Club®, JCB®" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=69>)<br><br>
**Recorded reviews:** `9f07d88d`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<Discover_Network_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 5](<Discover_Network_Credit_Defect_Demo_Sheet.md#d5>) · [easy-read card 8](<Discover_Network_Credit_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010791** (BR5_TS1_TC35)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-010791.step1.purchase.json`, `TD-TC-010791.step2.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 105 -> CardLabel`<br><br>**Step 2: What the test data sends / setup.** `'DS'` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-010791.step1.purchase.json, TD-TC-010791.step2.totals.json. The totals request (line 20) uses the 'DS' category and Discover Network transactions, which Section 9.2 groups under 'DS'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** 'DS' (Section 9.2 category of this flow), as sent

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r29"></a>29

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-013941 → TD-TC-013941.json (REJECTED `4c6bc018`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (50):**<br>TC-010774, TC-010776, TC-010817, TC-010819, TC-010859, TC-010861<br>TC-010899, TC-010901, TC-010937, TC-010939, TC-010977, TC-010979<br>TC-011016, TC-011018, TC-011056, TC-011058, TC-011083, TC-011085<br>TC-011097, TC-011099, TC-011111, TC-011113, TC-011134, TC-011136<br>TC-011159, TC-011161, TC-011179, TC-011181, TC-011199, TC-011201<br>TC-011219, TC-011221, TC-011239, TC-011241, TC-011259, TC-011261<br>TC-011279, TC-011281, TC-011309, TC-011311, TC-011323, TC-011332<br>TC-011341, TC-011350, TC-011358, TC-011366, TC-011374, TC-011382<br>TC-011600, TC-011601<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`C-07`

</td>
<td align="left" valign="top">

**The 'different terminal' is an environment value, not a test-data defect.**<br><br>The second terminal of a different-terminal test is generated; the recorded BA/dev decision classes it as an environment value assigned by BUYPASS. Where Segment 100 is deliberately omitted there is no terminal at all.<br><br>**Conclusion:** Do not infer a different generated terminal from an omitted segment<br><br>
**Recorded reviews:** `4c6bc018`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<Discover_Network_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 6](<Discover_Network_Credit_Defect_Demo_Sheet.md#d6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013941** (BR5_TS21_TC1)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return required Standard Message Data Segment omitted → declined"*<br>**Goal:** required segment 100 Standard Message Data Segment omitted<br>**File:** `TD-TC-013941.json`, status `ready`<br><br>**Step 1: What the TC carries.** `Segment 100 -> TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `Segment 100 omitted; no TerminalIdentifier` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened TD-TC-013941.json. The negative objective (required segment 100 Standard Message Data Segment omitted) omits Segment 100; the finding's empty value comes from that design, not from an unregistered terminal. The recorded C-07 filter also treats the generated terminal as an environment value, not a test-data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** Do not infer a different generated terminal from an omitted segment

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r30"></a>30

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-011601 → TD-TC-011601.json (REJECTED `6d6f4843`)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`C-03`

</td>
<td align="left" valign="top">

**The 'ready' status is not affected by the generated or deliberately malformed terminal.**<br><br>The status is questioned only because of the Terminal Identifier, which is either the generated environment value or the deliberate violation of the test.<br><br>**Conclusion:** No change: the terminal is an environment value or the deliberate violation of the test<br><br>
**Recorded reviews:** `6d6f4843`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<Discover_Network_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011601** (BR5_TS22_TC2)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Terminal Identifier one byte over its documented maximum length (22) → declined"*<br>**Goal:** Terminal Identifier one byte over its documented maximum length (22)<br>**File:** `TD-TC-011601.json`, status `ready`<br><br>**Step 1: What the TC carries.** `Test case status vs Segment 100 -> TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `status ready; TerminalIdentifier AAAAAAAAAAAAAAAAAAAAAAA` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened the definition, TD-TC-011601.json and the sidecar. The negative objective is 'Terminal Identifier one byte over its documented maximum length (22)': the Terminal Identifier 'AAAAAAAAAAAAAAAAAAAAAAA' is the intentionally malformed value under test, not a generated valid terminal that needs registration, and the recorded C-03 filter applies.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** No change: the terminal is an environment value or the deliberate violation of the test

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r31"></a>31

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-011020 → TD-TC-011020.json (REJECTED `e03fc5a8`)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`C-08`

</td>
<td align="left" valign="top">

**The CVV2 tests differ through their declared client values.**<br><br>Both requests share one awaited stand-in for Table 004; the sidecars declare that the client supplies the real code and, for the mismatch test, a code that differs from it.<br><br>**Conclusion:** No test-data change: the client supplies the matching / differing codes<br><br>
**Recorded reviews:** `e03fc5a8`; **REJECTED** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Discover_Network_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 16](<Discover_Network_Credit_Defect_Demo_Sheet.md#d16>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011020** (BR5_TS7_TC15)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture with cvv2 = true → approved"*<br>**Goal:** Decision table: Purchase/Capture with cvv2 = true<br>**File:** `TD-TC-011020.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 111 -> Table 004 (TC-011020 vs TC-011019)`<br><br>**Step 2: What the test data sends / setup.** `identical stand-in 782; expected 0 vs 0` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened both definitions ('with cvv2 = true → approved' and 'with cvv2 = mismatch → approved (to confirm)'), both requests and sidecars. The requests share the same awaited stand-in for Table 004, and the sidecars declare that the client supplies the card's real code and, for the mismatch test, a code that differs from it - the difference is documented on the input side, as in the earlier documented-setup decision for this finding.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** No test-data change: the client supplies the matching / differing codes

</td>
</tr>
</tbody>
</table>
