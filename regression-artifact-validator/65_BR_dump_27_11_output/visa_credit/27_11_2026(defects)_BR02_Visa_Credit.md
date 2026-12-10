# Run Set 27-11-2026: Defect Sheet (BR2 Visa Credit, ATL105 2026-4)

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

[`65_BR_dump_27_11\visa_credit\test_cases\test_cases.jsonl`](<../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl>) (844 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

[`65_BR_dump_27_11\visa_credit\test_data`](<../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data>) (1,437 files)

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

`atl105-full-generated-ab40abe673` (business requirement **BR2**, Credit card family; generator run `20261127T140204857886Z`, state `CANDIDATE`, dimension mapping `candidate`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

[Visa_Credit_Defect_Demo_Sheet.md](<Visa_Credit_Defect_Demo_Sheet.md>) (technical sheet) · [Visa_Credit_Defect_Sheet_Easy_Read.md](<Visa_Credit_Defect_Sheet_Easy_Read.md>) (easy-read sheet)

</td>
</tr>
<tr>
<td align="left" valign="top">

Validation

</td>
<td align="left" valign="top">

`atl105_kb.py validate-run`, run key `visa_credit:main:20261130-165656-52a756`: FAIL 843 · REVIEW 1; AI review: 28 recorded results (NEEDS_SME 12 · REJECTED 8 · COMPLIANT 5 · CONFIRMED 3); `finalize` citation problems: 0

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

9-23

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

24-28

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

**Coverage of the main report:** every section of [Visa_Credit_Defect_Demo_Sheet.md](<Visa_Credit_Defect_Demo_Sheet.md>) and every card of [Visa_Credit_Defect_Sheet_Easy_Read.md](<Visa_Credit_Defect_Sheet_Easy_Read.md>) has a row here.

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

§ Purpose and scope: readiness of the 844 TCs (622 `needs_client_input`, 136 `pending_sme`, 84 `requires_review`, 1 `blocked_verification`, 1 `ready`)

</td>
<td align="left" valign="top">

23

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

22

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 1: Other negative tests that break a second rule besides the one under test (`D-09`; 267 TCs)

</td>
<td align="left" valign="top">

25-26

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 2: Card read from the chip or stripe, but the card data is only an MMYY expiry (`D-13`; 2 TCs)

</td>
<td align="left" valign="top">

11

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

§ Defect 4: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready (`I-01`; 843 TCs)

</td>
<td align="left" valign="top">

19

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 5: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) (`D-11`; 576 TCs)

</td>
<td align="left" valign="top">

25-26

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 6: 'Different terminal' negative tests use a terminal BUYPASS does not know (`C-07`; 49 TCs)

</td>
<td align="left" valign="top">

28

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

§ Defect 8: EMV chip data is generated, not captured from a card or simulator (`I-04`; 241 TCs)

</td>
<td align="left" valign="top">

20

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 9: Expiry format for stored credentials (entry mode 10) not stated (`S-01`; 100 TCs)

</td>
<td align="left" valign="top">

13

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 10: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (`I-12`; 106 TCs)

</td>
<td align="left" valign="top">

22

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 11: Other points to confirm (`S-05`; 76 TCs)

</td>
<td align="left" valign="top">

16, 18

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 12: Totals Request device versions are generated placeholders (`I-05`; 74 TCs)

</td>
<td align="left" valign="top">

21

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 13: Totals: Authorization Only (AO) bucket after the flow (`S-02`; 10 TCs)

</td>
<td align="left" valign="top">

14

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 14: Expected Response Code not stated for a step, or several codes accepted (`C-04`; 297 TCs)

</td>
<td align="left" valign="top">

9

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 15: Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts (`S-06`; 8 TCs)

</td>
<td align="left" valign="top">

17

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 16: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (`Q-03`; 94 TCs)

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

No defect row: 1 × Information, 3 × Intended violation of a negative test (correct) in the sheet's examples; validator groups `INFO` 432 TC findings, `N-01` 113 TC findings, `V-01` 26 TC findings (N-01 = intended violation of a negative test, INFO = information, V-01 = rule not applicable)

</td>
</tr>
<tr>
<td align="left" valign="top">

§ AI review (Copilot): 28 recorded results

</td>
<td align="left" valign="top">

NEEDS_SME 12 (rows 9-17); REJECTED 8 (rows 25-28); COMPLIANT 5 (no defect; listed in the technical sheet); CONFIRMED 3 (rows 1, 22)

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

25

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 3: The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test) (`D-09`)

</td>
<td align="left" valign="top">

26

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 4: Table 005 value is not valid (Other negative tests that break a second rule besides the one under test) (`D-09`)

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

11

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 6: Account Number is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

25

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 7: The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

26

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 8: Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

27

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

23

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

**28 TCs**<br>TC-012860 → TD-TC-012860.step1.auth-only.json, TD-TC-012860.step2.completion.json, TD-TC-012860.step3.totals.json<br>TC-012861 → TD-TC-012861.step1.auth-only.json, TD-TC-012861.step2.totals.json<br>TC-012883 → TD-TC-012883.step1.auth-only.json, TD-TC-012883.step2.completion.json, TD-TC-012883.step3.totals.json<br>TC-012884 → TD-TC-012884.step1.auth-only.json, TD-TC-012884.step2.totals.json<br>TC-012906 → TD-TC-012906.step1.auth-only.json, TD-TC-012906.step2.completion.json, TD-TC-012906.step3.totals.json<br>TC-012907 → TD-TC-012907.step1.auth-only.json, TD-TC-012907.step2.totals.json<br>TC-012926 → TD-TC-012926.step1.auth-only.json, TD-TC-012926.step2.completion.json, TD-TC-012926.step3.totals.json<br>TC-012927 → TD-TC-012927.step1.auth-only.json, TD-TC-012927.step2.totals.json<br>TC-012946 → TD-TC-012946.step1.auth-only.json, TD-TC-012946.step2.completion.json, TD-TC-012946.step3.totals.json<br>TC-012947 → TD-TC-012947.step1.auth-only.json, TD-TC-012947.step2.totals.json<br>TC-012966 → TD-TC-012966.step1.auth-only.json, TD-TC-012966.step2.completion.json, TD-TC-012966.step3.totals.json<br>TC-012967 → TD-TC-012967.step1.auth-only.json, TD-TC-012967.step2.totals.json<br>TC-012986 → TD-TC-012986.step1.auth-only.json, TD-TC-012986.step2.completion.json, TD-TC-012986.step3.totals.json<br>TC-012987 → TD-TC-012987.step1.auth-only.json, TD-TC-012987.step2.totals.json<br>TC-013006 → TD-TC-013006.step1.auth-only.json, TD-TC-013006.step2.completion.json, TD-TC-013006.step3.totals.json<br>TC-013007 → TD-TC-013007.step1.auth-only.json, TD-TC-013007.step2.totals.json<br>TC-013020 → TD-TC-013020.step1.moto-auth-only.json, TD-TC-013020.step2.completion.json, TD-TC-013020.step3.totals.json<br>TC-013021 → TD-TC-013021.step1.moto-auth-only.json, TD-TC-013021.step2.totals.json<br>TC-013046 → TD-TC-013046.step1.moto-auth-only.json, TD-TC-013046.step2.completion.json, TD-TC-013046.step3.totals.json<br>TC-013047 → TD-TC-013047.step1.moto-auth-only.json, TD-TC-013047.step2.totals.json<br>TC-013056 → TD-TC-013056.step1.return.json, TD-TC-013056.step2.void-return.json, TD-TC-013056.step3.totals.json<br>TC-013065 → TD-TC-013065.step1.return.json, TD-TC-013065.step2.void-return.json, TD-TC-013065.step3.totals.json<br>TC-013074 → TD-TC-013074.step1.return.json, TD-TC-013074.step2.void-return.json, TD-TC-013074.step3.totals.json<br>TC-013083 → TD-TC-013083.step1.return.json, TD-TC-013083.step2.void-return.json, TD-TC-013083.step3.totals.json<br>TC-013091 → TD-TC-013091.step1.return.json, TD-TC-013091.step2.void-return.json, TD-TC-013091.step3.totals.json<br>TC-013099 → TD-TC-013099.step1.return.json, TD-TC-013099.step2.void-return.json, TD-TC-013099.step3.totals.json<br>TC-013107 → TD-TC-013107.step1.return.json, TD-TC-013107.step2.void-return.json, TD-TC-013107.step3.totals.json<br>TC-013115 → TD-TC-013115.step1.return.json, TD-TC-013115.step2.void-return.json, TD-TC-013115.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(The final totals do not add up the approved transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**The final totals do not add up the approved transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Why (AI review):** Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation.<br><br>**Review:** ❌ confirmed by the AI review on TC-012860 (result `96d1f166`, high confidence); the other 27 listed TCs carry the same validator finding and were not reviewed one by one.<br><br>**Fix:** count 00001, amount 00001500, grand total 00001500 for this flow<br><br>**Specification check:**<br>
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
**Detailed report:** [easy-read card 1](<Visa_Credit_Defect_Sheet_Easy_Read.md#p1>) · [technical sheet, Defect 3](<Visa_Credit_Defect_Demo_Sheet.md#d3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012860** (BR2_TS11_TC21)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-012860.step1.auth-only.json`, `TD-TC-012860.step2.completion.json`, `TD-TC-012860.step3.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-012860.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`083`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `3` + `020`<br>• **Account Number** = **`4832485946016689`**<br>• **Card Discretionary Block Data** = **`270720186596243`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-012860.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`4832485946016689`**<br>• **Card Discretionary Block Data** = **`2707`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`NYENTG`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-012860.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Card Label** = **`CC  `**<br>• **Card Type Total Count** = **`00001`** ✅ (matches the expected value)<br>• **Card Type Total Amount** = **`00000000`** ❌<br>• **Grand Total** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-012860.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step3.totals.json#L5) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r2"></a>2

</td>
<td align="left" valign="top">

**1 TC**<br>TC-013343 → TD-TC-013343.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The entry mode of a negative test is not one the checker accepts)<br>`D-09`

</td>
<td align="left" valign="top">

**The entry mode of a negative test is not one the checker accepts.**<br><br>**What the checker reports:** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90).<br><br>**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** 021<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.548** (printed Appendix I-6), Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005): "Point-of-Service Entry Mode Information" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548)<br>
**ATL105 2026-3, PDF p.631** (printed Appendix J-1), Appendix J. Valid Point-of-Service Entry Mode Codes: "02 Magnetic stripe read with partial track data" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=631)<br>
**ATL105 2026-3, PDF p.632** (printed Appendix J-2), Appendix J. Valid Point-of-Service Entry Mode Codes: "1 PIN entry capability (including both EMV Contact and Contactless)" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=632)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)<br>
**ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548)<br>
**Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=228)<br><br>
**Detailed report:** [easy-read card 4](<Visa_Credit_Defect_Sheet_Easy_Read.md#p4>) · [technical sheet, Defect 1](<Visa_Credit_Defect_Demo_Sheet.md#d1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013343** (BR2_TS175_TC1)<br>**Name:** *"BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only Required field Prompt Code omitted → declined"*<br>**Goal:** Required field Prompt Code omitted<br>**File:** `TD-TC-013343.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `070`.**<br>• **Information Byte** = **`0`**<br>• **Account Number** = **`4503747657183513`**<br>• **Card Discretionary Block Data** = **`0228`**<br>• **Pump/Lane Number** = **`01`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`VZ15598162001`**<br><br>**Step 3: Segment 102 (Product Code), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 4: Segment 111 (Variable Information), Length `026`.** ⚠️<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`00`**<br><br>**What the checker reports.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Check by hand:** step 1, [TD-TC-013343.json line 35](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013343.json#L35) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r3"></a>3

</td>
<td align="left" valign="top">

**50 TCs**<br>TC-012489, TC-012490, TC-012494, TC-012535, TC-012536, TC-012540<br>TC-012579, TC-012580, TC-012584, TC-012629, TC-012630, TC-012634<br>TC-012669, TC-012670, TC-012674, TC-012710, TC-012711, TC-012715<br>TC-012751, TC-012752, TC-012756, TC-012796, TC-012797, TC-012801<br>TC-012853, TC-012854, TC-012876, TC-012877, TC-012901, TC-012902<br>TC-012921, TC-012922, TC-012941, TC-012942, TC-012961, TC-012962<br>TC-012981, TC-012982, TC-013001, TC-013002, TC-013249, TC-013250<br>TC-013261, TC-013262, TC-013275, TC-013276, TC-013285, TC-013286<br>TC-013295, TC-013296<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 quote cited in the test case comes from an unrelated section)<br>`Q-04`

</td>
<td align="left" valign="top">

**The ATL105 quote cited in the test case comes from an unrelated section.**<br><br>**What the checker reports:** The quote is word-for-word, but it comes from Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service), 2026-4 PDF p.87 (printed 10-8); that section is about FSA/HRA healthcare benefit cards.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Cite Section 10.1.2.1 Partial Approval Transaction, 2026-4 PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.85** (printed 10-8), Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service): "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=85)<br>
**ATL105 2026-3, PDF p.82** (printed 10-5), Section 10.1.2.1 Partial Approval Transaction: "Approved Amount (Element No. 6) contains the approved partial amount, and the POS device must prompt for payment of the remaining balance due on the sale." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=82)<br><br>
**Detailed report:** [easy-read card 10](<Visa_Credit_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012489** (BR2_TS1_TC26)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved"*<br>**Goal:** Valid flow: Purchase/Capture partially approved → Purchase Reversal for the approved amount<br>**File:** `TD-TC-012489.step1.purchase.json`, `TD-TC-012489.step2.void.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-012489.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`083`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`4729054883658659`**<br>• **Card Discretionary Block Data** = **`311120119874489`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-012489.step2.void.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`077`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `020`<br>• **Account Number** = **`4729054883658659`**<br>• **Card Discretionary Block Data** = **`3111`**<br>• **Nonfuel Amount** = **`750`**<br>• **Approval Number** = **`EH0MNK`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What the checker reports.** The quote is word-for-word, but it comes from Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service), 2026-4 PDF p.87 (printed 10-8); that section is about FSA/HRA healthcare benefit cards. ⚠️<br>• **Actual** = `spec_basis[1]` = p.87: "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." ⚠️<br>• **Expected** = Cite Section 10.1.2.1 Partial Approval Transaction, 2026-4 PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 25](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L25)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r4"></a>4

</td>
<td align="left" valign="top">

**43 TCs**<br>TC-012466, TC-012472, TC-012473, TC-012477, TC-012511, TC-012517<br>TC-012518, TC-012522, TC-012555, TC-012562, TC-012566, TC-012597<br>TC-012606, TC-012613, TC-012617, TC-012645, TC-012652, TC-012656<br>TC-012687, TC-012694, TC-012698, TC-012727, TC-012734, TC-012738<br>TC-012773, TC-012780, TC-012784<br>TC-013024 to TC-013029 (6 TCs)<br>TC-013300, TC-013306, TC-013337, TC-013338, TC-013340<br>TC-013342 to TC-013344 (3 TCs)<br>TC-013346, TC-013348<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 quote cited in the test case is not word for word on its page)<br>`Q-03`

</td>
<td align="left" valign="top">

**The ATL105 quote cited in the test case is not word for word on its page.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [easy-read card 11](<Visa_Credit_Defect_Sheet_Easy_Read.md#p11>) · [technical sheet, Defect 16](<Visa_Credit_Defect_Demo_Sheet.md#d16>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012466** (BR2_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-012466.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`4870813597449052`**<br>• **Card Discretionary Block Data** = **`311220132172596`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What the checker reports.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L2)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r5"></a>5

</td>
<td align="left" valign="top">

**1 TC**<br>TC-013347 → TD-TC-013347.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 rule exists, but the cited page does not state it)<br>`Q-04`

</td>
<td align="left" valign="top">

**The ATL105 rule exists, but the cited page does not state it.**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.77 (printed 9-13) does not say so.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203)<br><br>
**Detailed report:** [easy-read card 12](<Visa_Credit_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013347** (BR2_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-013347.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`4200959848357098`**<br>• **Card Discretionary Block Data** = **`280120198262813`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**What the checker reports.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 843](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L843)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r6"></a>6

</td>
<td align="left" valign="top">

**No TC exists** for these codes<br>Source: `visa_credit\test_cases\coverage_report.json` →<br>• `dimension_codes.entry_mode.missing` = `80`, `86`, `95`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(spec values never tested)

</td>
<td align="left" valign="top">

**POS entry modes `80`, `86`, `95` are expected but never used by a positive test case.**<br><br>The generator's own coverage report lists, per dimension, the codes it **expects** for this BR and the codes that appear **in a positive** test:<br>• **POS entry modes** (Appendix J, compendium p.280): expects 12, positive tests use 9; missing: **`80`** = *Chip card capable – unaltered track data read (contact EMV fallback to swiped)*; **`86`** = *Dual interface contactless chip to contact chip*; **`95`** = *ICC read – CVV data unreliable*<br><br>**Effect:** if the host mishandles these values, no positive test of this BR would catch it.<br><br>**Fix:** add at least one happy-path TC per missing code, or record an SME decision that the code is out of scope for this BR.

</td>
<td align="left" valign="top">

**Reference test case:** **TC-012465** (BR2_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Why this one:** it is the BR's first happy path; a test for a missing code would be this message with only that code changed.<br>**File:** `TD-TC-012465.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`4870813597449052`**<br>• **Card Discretionary Block Data** = **`311220132172596`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is missing.** no positive TC uses POS entry modes `80`, `86`, `95` (coverage report `in_a_positive` = `01`, `02`, `05`, `07`, `10`, `79`, `82`, `90`, `91`) ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r7"></a>7

</td>
<td align="left" valign="top">

**96 scenarios with no test cases** (no TD files exist)<br>• 28 × `@SUPERMARKET-ATTENDED`<br>• 28 × `@UTILITIES-ATTENDED`<br>• 10 × `@GENERAL_RETAIL-UNATTENDED`<br>• 10 × `@HOSPITALITY-UNATTENDED`<br>• 10 × `@SUPERMARKET-UNATTENDED`<br>• 10 × `@UTILITIES-UNATTENDED`<br>Plus **22 skipped templates** whose leg is not allowed for the context<br>Source: `visa_credit\test_cases\coverage_report.json` → `scenarios.without_test_cases`; `skips_by_reason`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(scenarios deferred / skipped)

</td>
<td align="left" valign="top">

**96 of the 196 planned scenarios (49%) produced no test cases.**<br><br>A **scenario** is a combination of card program, transaction, entry mode and merchant context. The generator planned **196** for this BR and built test cases for **100**.<br><br>**Why the others are missing:**<br>• **28 scenarios**: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **28 scenarios**: *"deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **10 scenarios**: *"deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **10 scenarios**: *"deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **10 scenarios**: *"deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **10 scenarios**: *"deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br><br>**Skipped templates** (spec-based exclusions, not gaps):<br>• 16 × *"S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)"*<br>• 6 × *"S-MCC_5542-01: a leg category is not CAT-allowed (p.83)"*<br><br>**Effect:** whole merchant contexts are untested until the SME decides.<br><br>**Fix:** get the SME decision on the deferred contexts, then regenerate.

</td>
<td align="left" valign="top">

**Example scenario (no test data):** **`TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED`**<br><br>**Step 1: Is there a TC?** No. The coverage report lists it under `scenarios.without_test_cases`, so no `TD-TC-…json` file exists.<br><br>**Step 2: Why not?** The coverage report gives the reason: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*.<br><br>**Step 3: Action.** The SME decides on the context → the generator regenerates → TCs and TDs are created.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r8"></a>8

</td>
<td align="left" valign="top">

**All 844 TCs** (rules are only checked inside other tests)<br>Source: `visa_credit\test_cases\coverage_report.json` → `rules`:<br>• `linked_request_rules` = **605**<br>• `tested_by_own_test_case` = **0**<br>• `referenced_on_happy_paths` = **605**<br>• `response_check_rules` = **19**

</td>
<td align="left" valign="top">

**Coverage gap**<br>(no dedicated test per spec rule)

</td>
<td align="left" valign="top">

**None of the 605 request rules has its own dedicated test case.**<br><br>The generator linked **605** spec rules to the request messages of this BR. `referenced_on_happy_paths` = 605: they are checked as side conditions inside happy-path tests, and `tested_by_own_test_case` = **0**. This BR has 268 negative / boundary TCs (`negative_share` = 0.318).<br><br>**Effect:** a happy path proves that a correct message is accepted; it does not prove that a wrong one is rejected.<br><br>**Fix:** treat the rule coverage as indirect only, and add focused negative TCs for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry), each breaking **one** rule.

</td>
<td align="left" valign="top">

**Example test case:** **TC-012465** (BR2_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**File:** `TD-TC-012465.json`<br><br>**Step 1: What the TC carries.** **8 `rule_checks`**, for example:<br>• **`LEG-TXN-TYPE`**: Prompt Code positions 1-1 must be in `0` (*Appendix G Transaction Type of the leg (element 78 p.400-401)*); sent `0` ✅<br>• **`LEG-CARD-TYPE`**: Prompt Code positions 2-4 must be in `020` (*Appendix E card type (element 78 p.400-401)*); sent `020` ✅<br>• **`LEG-ENTRY-MODE`**: Table 005 positions 1-2 must be in `05` (*Appendix J PAN Entry Mode (Table 005 positions 1-2, p.638; follow-on 90 → 02)*); sent `05` ✅<br><br>**Step 2: What this proves.** Only that a **correct** value is accepted.<br><br>**Step 3: What is missing.** The coverage report counts `tested_by_own_test_case` = 0: no TC was built to break one of these rules on its own and expect the decline.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r9"></a>9

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-012487 → TD-TC-012487.step1.purchase.json, TD-TC-012487.step2.reversal.json (NEEDS_SME `06cf5397`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (296):**<br>TC-012488, TC-012489, TC-012491<br>TC-012493 to TC-012497 (5 TCs)<br>TC-012533 to TC-012535 (3 TCs)<br>TC-012537<br>TC-012539 to TC-012543 (5 TCs)<br>TC-012554<br>TC-012577 to TC-012579 (3 TCs)<br>TC-012581<br>TC-012583 to TC-012587 (5 TCs)<br>TC-012598 to TC-012605 (8 TCs)<br>TC-012627 to TC-012629 (3 TCs)<br>TC-012631<br>TC-012633 to TC-012637 (5 TCs)<br>TC-012667 to TC-012669 (3 TCs)<br>TC-012671<br>TC-012673 to TC-012677 (5 TCs)<br>TC-012708 to TC-012710 (3 TCs)<br>TC-012712<br>TC-012714 to TC-012718 (5 TCs)<br>TC-012749 to TC-012751 (3 TCs)<br>TC-012753<br>TC-012755 to TC-012759 (5 TCs)<br>TC-012794 to TC-012796 (3 TCs)<br>TC-012798<br>TC-012800 to TC-012804 (5 TCs)<br>TC-012812<br>TC-012819 to TC-012824 (6 TCs)<br>TC-012833 to TC-012838 (6 TCs)<br>TC-012847, TC-012849, TC-012850, TC-012853<br>TC-012857 to TC-012859 (3 TCs)<br>TC-012870, TC-012872, TC-012873, TC-012876<br>TC-012880 to TC-012882 (3 TCs)<br>TC-012888, TC-012895, TC-012897, TC-012898, TC-012901<br>TC-012903 to TC-012905 (3 TCs)<br>TC-012915, TC-012917, TC-012918, TC-012921<br>TC-012923 to TC-012925 (3 TCs)<br>TC-012935, TC-012937, TC-012938, TC-012941<br>TC-012943 to TC-012945 (3 TCs)<br>TC-012955, TC-012957, TC-012958, TC-012961<br>TC-012963 to TC-012965 (3 TCs)<br>TC-012975, TC-012977, TC-012978, TC-012981<br>TC-012983 to TC-012985 (3 TCs)<br>TC-012995, TC-012997, TC-012998, TC-013001<br>TC-013003 to TC-013005 (3 TCs)<br>TC-013015<br>TC-013017 to TC-013019 (3 TCs)<br>TC-013024 to TC-013029 (6 TCs)<br>TC-013041<br>TC-013043 to TC-013045 (3 TCs)<br>TC-013051 to TC-013058 (8 TCs)<br>TC-013060 to TC-013067 (8 TCs)<br>TC-013069 to TC-013075 (7 TCs)<br>TC-013077 to TC-013084 (8 TCs)<br>TC-013086 to TC-013092 (7 TCs)<br>TC-013094 to TC-013100 (7 TCs)<br>TC-013102 to TC-013108 (7 TCs)<br>TC-013110 to TC-013116 (7 TCs)<br>TC-013118 to TC-013120 (3 TCs)<br>TC-013122 to TC-013124 (3 TCs)<br>TC-013126, TC-013127, TC-013129, TC-013130, TC-013132, TC-013133<br>TC-013135, TC-013136, TC-013138, TC-013139, TC-013141, TC-013142<br>TC-013173, TC-013177, TC-013181, TC-013184, TC-013187, TC-013190<br>TC-013193<br>TC-013209 to TC-013215 (7 TCs)<br>TC-013217, TC-013218, TC-013223, TC-013224, TC-013229, TC-013230<br>TC-013234, TC-013235, TC-013239, TC-013240, TC-013244, TC-013246<br>TC-013249, TC-013253, TC-013256, TC-013258, TC-013261, TC-013265<br>TC-013267, TC-013270, TC-013272, TC-013275, TC-013277, TC-013280<br>TC-013282, TC-013285, TC-013287, TC-013290, TC-013292, TC-013295<br>TC-013297, TC-013301, TC-013302, TC-013307, TC-013308, TC-013312<br>TC-013313, TC-013316, TC-013317, TC-013320, TC-013321<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`C-04`

</td>
<td align="left" valign="top">

**The test case accepts several response codes or leaves the expected code open.**<br><br>The definition accepts more than one Response Code (or none) for a step. Without a verified single code the test cannot fail for the right reason; the code must come from BUYPASS or a reference run.<br><br>**Action:** An operation-specific Response Code oracle<br><br>
**Recorded reviews:** `06cf5397`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Visa_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 14](<Visa_Credit_Defect_Demo_Sheet.md#d14>) · [easy-read card 9](<Visa_Credit_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012487** (BR2_TS1_TC24)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-012487.step1.purchase.json`, `TD-TC-012487.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Expected Response Code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-012487.step1.purchase.json, TD-TC-012487.step2.reversal.json. ⚠️<br><br>**Step 4: Action.** An operation-specific Response Code oracle

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r10"></a>10

</td>
<td align="left" valign="top">

**1 reviewed TC** (4 results)<br>TC-012508 → TD-TC-012508.json (NEEDS_SME `55129bcd`, NEEDS_SME `b8660b48`, NEEDS_SME `b6d3f340`, NEEDS_SME `7e0024b1`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Response tables that depend on a request flag cannot be checked from the request alone.**<br><br>These v2026-5 rules describe tables the host returns (K-034, K-038, K-039, K-044, K-045, K-046, K-047) only when the request sets the matching Table 049 sub-table. The opened requests were checked for the flag, but no captured host response is delivered, so the returned table's presence, value and length cannot be certified from the test data.<br><br>**Action:** Check each returned table against its request flag once a captured host response is available<br><br>**Specification check:**<br>
**ADDINFO-RULE-046** (compendium p.264) [AI review]: "I-049/18 = 0/1 or absent → not returned" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=264>)<br>
**ADDINFO-RULE-058** (compendium p.265) [AI review]: "Table 039 returned only when request had I-049/26" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=265>)<br>
**ADDINFO-RULE-061** (compendium p.265) [AI review]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=265>)<br>
**ADDINFO-RULE-063** (compendium p.265) [AI review]: "Table 047 Visa Category Code returned only for card type Visa with I-049/30 in request" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=265>)<br><br>
**Recorded reviews:** `55129bcd` · `b8660b48` · `b6d3f340` · `7e0024b1`; **NEEDS_SME** 4; confidence `medium` 4<br>**Detailed report:** [technical sheet, AI review](<Visa_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012508** (BR2_TS1_TC45)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending Merchant Supplementary Data (Agreement ID returned) → approved"*<br>**Goal:** Response / oracle check: Purchase/Capture sending Merchant Supplementary Data → Agreement ID returned<br>**File:** `TD-TC-012508.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Request I-049/18; response K-034`<br><br>**Step 2: What the test data sends / setup.** `I-049=111Y; gating sub-table 18 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-012508.json and its sidecar. The request lacks Table 049 sub-table 18, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Check a returned Table 034 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r11"></a>11

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-013343 → TD-TC-013343.json (NEEDS_SME `0bcd10ab`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (1):**<br>TC-013344 → TD-TC-013344.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`D-13`

</td>
<td align="left" valign="top">

**Chip-read requests carry only a 4-digit expiry, and the compendium does not define chip card data.**<br><br>The requests are chip, contactless or partial-track reads whose card data is only 4 digits. The basis rules describe Track 2 parsing of a swipe and the keyed expiry, so no chip card-data layout is invented.<br><br>**Action:** Resolve the card-data layout against the actual source card data<br><br>**Specification check:**<br>
**ELEM-A-RULE-010** (compendium p.79) [AI review]: "Track 2 swipe → data between sentinels split at =" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=79>)<br><br>
**Recorded reviews:** `0bcd10ab`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Visa_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 2](<Visa_Credit_Defect_Demo_Sheet.md#d2>) · [easy-read card 5](<Visa_Credit_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013343** (BR2_TS175_TC1)<br>**Name:** *"BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only Required field Prompt Code omitted → declined"*<br>**Goal:** Required field Prompt Code omitted<br>**File:** `TD-TC-013343.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Step 1 Segment 100 -> CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0228; Table 005=021` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-013343.json (line 12) and the sidecar. The request uses partial magnetic-stripe entry mode 02. The basis rules describe Track 2 parsing of a swipe and the keyed expiry; they do not directly define this card-data content, so no layout is invented. ⚠️<br><br>**Step 4: Action.** Resolve the card-data layout against the actual source card data

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r12"></a>12

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-012486 → TD-TC-012486.json (NEEDS_SME `5589b4bf`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The Incremental Authorization transaction number is still a client / simulator value.**<br><br>Table 082 carries an awaited client value. A single original request with a provisional value cannot show that the number is unique per terminal or that it is repeated on every follow-on of the series.<br><br>**Action:** Unique TTN per open original IA; retained across its series<br><br>**Specification check:**<br>
**VARINFO-RULE-196** (compendium p.263) [AI review]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=263>)<br><br>
**Recorded reviews:** `5589b4bf`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Visa_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012486** (BR2_TS1_TC23)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-012486.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 111 -> Table 082`<br><br>**Step 2: What the test data sends / setup.** `6018; awaiting_client_value` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-012486.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. ⚠️<br><br>**Step 4: Action.** Unique TTN per open original IA; retained across its series

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r13"></a>13

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-012727 → TD-TC-012727.json (NEEDS_SME `c3e3d045`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (99):**<br>TC-012729 to TC-012732 (4 TCs)<br>TC-012734 to TC-012738 (5 TCs)<br>TC-012742 to TC-012763 (22 TCs)<br>TC-012765 to TC-012769 (5 TCs)<br>TC-012771, TC-012772<br>TC-012827 to TC-012841 (15 TCs)<br>TC-012970 to TC-012989 (20 TCs)<br>TC-013036 to TC-013050 (15 TCs)<br>TC-013102 to TC-013109 (8 TCs)<br>TC-013138 to TC-013140 (3 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-01`

</td>
<td align="left" valign="top">

**The expiry format for stored credentials (entry mode 10) is not stated in ATL105.**<br><br>The requests use stored-credential entry mode 10. The only expiry-format rule read (MMYY) is for manually keyed cards and cannot decide the stored-credential layout.<br><br>**Action:** Clarify the expiry format for stored credentials<br><br>**Specification check:**<br>
**ELEM-A-RULE-036** (compendium p.80) [AI review]: "Manually keyed card → expiration date MMYY in No. 12" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=80>)<br><br>
**Recorded reviews:** `c3e3d045`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Visa_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 9](<Visa_Credit_Defect_Demo_Sheet.md#d9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012727** (BR2_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-012727.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 100 -> CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0730` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-012727.json. The opened request uses stored-credential entry mode 10, not manual entry. The cited MMYY rule is conditional on manually keyed cards and cannot decide the stored-credential layout. ⚠️<br><br>**Step 4: Action.** Clarify the expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r14"></a>14

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-012860 → TD-TC-012860.step1.auth-only.json, TD-TC-012860.step2.completion.json, TD-TC-012860.step3.totals.json (NEEDS_SME `28156cf8`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (9):**<br>TC-012883 → TD-TC-012883.step1.auth-only.json, TD-TC-012883.step2.completion.json, TD-TC-012883.step3.totals.json<br>TC-012906 → TD-TC-012906.step1.auth-only.json, TD-TC-012906.step2.completion.json, TD-TC-012906.step3.totals.json<br>TC-012926 → TD-TC-012926.step1.auth-only.json, TD-TC-012926.step2.completion.json, TD-TC-012926.step3.totals.json<br>TC-012946 → TD-TC-012946.step1.auth-only.json, TD-TC-012946.step2.completion.json, TD-TC-012946.step3.totals.json<br>TC-012966 → TD-TC-012966.step1.auth-only.json, TD-TC-012966.step2.completion.json, TD-TC-012966.step3.totals.json<br>TC-012986 → TD-TC-012986.step1.auth-only.json, TD-TC-012986.step2.completion.json, TD-TC-012986.step3.totals.json<br>TC-013006 → TD-TC-013006.step1.auth-only.json, TD-TC-013006.step2.completion.json, TD-TC-013006.step3.totals.json<br>TC-013020 → TD-TC-013020.step1.moto-auth-only.json, TD-TC-013020.step2.completion.json, TD-TC-013020.step3.totals.json<br>TC-013046 → TD-TC-013046.step1.moto-auth-only.json, TD-TC-013046.step2.completion.json, TD-TC-013046.step3.totals.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-02`

</td>
<td align="left" valign="top">

**The AO bucket after an Authorization Only flow is not settled.**<br><br>The grand total excludes the AO category, but the rules read do not settle a separate AO bucket after the flow; the arithmetic finding of the same flow is reviewed separately.<br><br>**Action:** Clarify the AO bucket treatment after the flow<br><br>**Specification check:**<br>
**CODE-RULE-053** (compendium p.292) [AI review]: "Grand total excludes AO, SV1, SV3, SV4, HD" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=292>)<br><br>
**Recorded reviews:** `28156cf8`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Visa_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 13](<Visa_Credit_Defect_Demo_Sheet.md#d13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012860** (BR2_TS11_TC21)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-012860.step1.auth-only.json`, `TD-TC-012860.step2.completion.json`, `TD-TC-012860.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Segment 105 -> AO bucket`<br><br>**Step 2: What the test data sends / setup.** `CC  ` ⚠️<br><br>**Step 3: Conclusion.** Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-012860.step1.auth-only.json, TD-TC-012860.step2.completion.json, TD-TC-012860.step3.totals.json. ⚠️<br><br>**Step 4: Action.** Clarify the AO bucket treatment after the flow

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r15"></a>15

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-013013 → TD-TC-013013.step1.moto-auth-only.json, TD-TC-013013.step2.completion.json (NEEDS_SME `31340e0c`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (9):**<br>TC-013014 → TD-TC-013014.step1.moto-auth-only.json, TD-TC-013014.step2.completion.json<br>TC-013016 → TD-TC-013016.step1.moto-auth-only.json, TD-TC-013016.step2.completion.json<br>TC-013020 → TD-TC-013020.step1.moto-auth-only.json, TD-TC-013020.step2.completion.json, TD-TC-013020.step3.totals.json<br>TC-013022 → TD-TC-013022.step1.moto-auth-only.json, TD-TC-013022.step2.completion.json<br>TC-013039 → TD-TC-013039.step1.moto-auth-only.json, TD-TC-013039.step2.completion.json<br>TC-013040 → TD-TC-013040.step1.moto-auth-only.json, TD-TC-013040.step2.completion.json<br>TC-013042 → TD-TC-013042.step1.moto-auth-only.json, TD-TC-013042.step2.completion.json<br>TC-013046 → TD-TC-013046.step1.moto-auth-only.json, TD-TC-013046.step2.completion.json, TD-TC-013046.step3.totals.json<br>TC-013048 → TD-TC-013048.step1.moto-auth-only.json, TD-TC-013048.step2.completion.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-05`

</td>
<td align="left" valign="top">

**The Mail/Phone completion transaction type needs BUYPASS confirmation.**<br><br>The completion of a Mail/Phone Authorization Only is sent with Transaction Type 6; no rule read decides the completion code, so no other code is substituted.<br><br>**Action:** BUYPASS-confirmed Mail/Phone completion Transaction Type<br><br>
**Recorded reviews:** `31340e0c`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Visa_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 7](<Visa_Credit_Defect_Demo_Sheet.md#d7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013013** (BR2_TS19_TC4)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Authorization Only → Mail/Phone Purchase with Sequence Number not matching the original → declined<br>**File:** `TD-TC-013013.step1.moto-auth-only.json`, `TD-TC-013013.step2.completion.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 -> PromptCode`<br><br>**Step 2: What the test data sends / setup.** `6020` ⚠️<br><br>**Step 3: Conclusion.** Opened both Mail/Phone requests and sidecars. The completion step sends Transaction Type 6; the worklist names the completion-code choice as unresolved and no compendium rule read here decides it, so no other code is substituted. Files opened: TD-TC-013013.step1.moto-auth-only.json, TD-TC-013013.step2.completion.json. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed Mail/Phone completion Transaction Type

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r16"></a>16

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-012860 → TD-TC-012860.step1.auth-only.json, TD-TC-012860.step2.completion.json, TD-TC-012860.step3.totals.json (NEEDS_SME `3051e2e9`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (33):**<br>TC-012845, TC-012846<br>TC-012848 to TC-012852 (5 TCs)<br>TC-012855, TC-012856, TC-012863, TC-012868, TC-012869<br>TC-012871 to TC-012875 (5 TCs)<br>TC-012878, TC-012879, TC-012883, TC-012886<br>TC-013245 to TC-013248 (4 TCs)<br>TC-013251, TC-013252<br>TC-013257 to TC-013260 (4 TCs)<br>TC-013263, TC-013264<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-05`

</td>
<td align="left" valign="top">

**Chip data on an EMV completion: the requirement is to be confirmed.**<br><br>The completion of an EMV authorization carries no chip-data segment; no compendium rule read decides this completion-specific requirement.<br><br>**Action:** BUYPASS-confirmed chip-data requirements for this EMV completion<br><br>
**Recorded reviews:** `3051e2e9`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Visa_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 11](<Visa_Credit_Defect_Demo_Sheet.md#d11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012860** (BR2_TS11_TC21)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-012860.step1.auth-only.json`, `TD-TC-012860.step2.completion.json`, `TD-TC-012860.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Step 2 -> Segment 130`<br><br>**Step 2: What the test data sends / setup.** `(absent)` ⚠️<br><br>**Step 3: Conclusion.** Opened the original EMV request, the completion and their sidecars. The completion carries no chip-data segment; the worklist supplies no compendium basis that decides this completion-specific requirement. Files opened: TD-TC-012860.step1.auth-only.json, TD-TC-012860.step2.completion.json, TD-TC-012860.step3.totals.json. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed chip-data requirements for this EMV completion

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r17"></a>17

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-013057 → TD-TC-013057.step1.return.json, TD-TC-013057.step2.totals.json (NEEDS_SME `e269db79`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (7):**<br>TC-013066 → TD-TC-013066.step1.return.json, TD-TC-013066.step2.totals.json<br>TC-013075 → TD-TC-013075.step1.return.json, TD-TC-013075.step2.totals.json<br>TC-013084 → TD-TC-013084.step1.return.json, TD-TC-013084.step2.totals.json<br>TC-013092 → TD-TC-013092.step1.return.json, TD-TC-013092.step2.totals.json<br>TC-013100 → TD-TC-013100.step1.return.json, TD-TC-013100.step2.totals.json<br>TC-013108 → TD-TC-013108.step1.return.json, TD-TC-013108.step2.totals.json<br>TC-013116 → TD-TC-013116.step1.return.json, TD-TC-013116.step2.totals.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-06`

</td>
<td align="left" valign="top">

**ATL105 does not define the sign of a negative totals amount after a return.**<br><br>A Merchandise Return reduces the dollar total; no signed representation of a negative amount is defined and the sidecars await the device totals.<br><br>**Action:** BUYPASS-confirmed encoding of a negative amount after the return<br><br>**Specification check:**<br>
**CODE-RULE-052** (compendium p.292) [AI review]: "Merchandise Return +count/−amount" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=292>)<br><br>
**Recorded reviews:** `e269db79`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Visa_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 15](<Visa_Credit_Defect_Demo_Sheet.md#d15>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013057** (BR2_TS21_TC7)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-013057.step1.return.json`, `TD-TC-013057.step2.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Segment 105 -> totals`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-013057.step1.return.json, TD-TC-013057.step2.totals.json. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed encoding of a negative amount after the return

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r18"></a>18

</td>
<td align="left" valign="top">

**42 TCs** (validator rule `PARTIAL_APPROVAL_PRECONDITION`)<br>TC-012489, TC-012490, TC-012535, TC-012536, TC-012579, TC-012580<br>TC-012629, TC-012630, TC-012669, TC-012670, TC-012710, TC-012711<br>TC-012751, TC-012752, TC-012796, TC-012797, TC-012853, TC-012854<br>TC-012876, TC-012877, TC-012901, TC-012902, TC-012921, TC-012922<br>TC-012941, TC-012942, TC-012961, TC-012962, TC-012981, TC-012982<br>TC-013001, TC-013002, TC-013249, TC-013250, TC-013261, TC-013262<br>TC-013275, TC-013276, TC-013285, TC-013286, TC-013295, TC-013296<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME confirmation**<br>(Other points to confirm)<br>`S-05`

</td>
<td align="left" valign="top">

**A partial approval needs a client test card with a balance below the amount.**<br><br>**What the validator reports:**<br>• Step 1 needs a partial-approval test card: Step 1 expects Response Code F (partial approval). BUYPASS returns F only when Partial Approval Indicator 1 is sent and the network approves less than the $15.00 requested, so the test needs a card whose available balance is below $15.00.<br><br>**How to check:** See finding text.<br><br>**Action:**<br>• Client to supply a partial-approval test card or simulator trigger (the test case is already 'needs_client_input').<br><br>
**Detailed report:** [technical sheet, Defect 11](<Visa_Credit_Defect_Demo_Sheet.md#d11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012489** (BR2_TS1_TC26)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved"*<br>**Goal:** Valid flow: Purchase/Capture partially approved → Purchase Reversal for the approved amount<br>**File:** `TD-TC-012489.step1.purchase.json`, `TD-TC-012489.step2.void.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-012489.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`083`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`4729054883658659`**<br>• **Card Discretionary Block Data** = **`311120119874489`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-012489.step2.void.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`077`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `020`<br>• **Account Number** = **`4729054883658659`**<br>• **Card Discretionary Block Data** = **`3111`**<br>• **Nonfuel Amount** = **`750`**<br>• **Approval Number** = **`EH0MNK`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** Step 1 needs a partial-approval test card ⚠️<br>• **Where** = `test case step 1 expected Response Code`<br>• **Actual** = `F` ⚠️<br>• **Expected** = Client to supply a partial-approval test card or simulator trigger (the test case is already 'needs_client_input').<br><br>**Why:** Step 1 expects Response Code F (partial approval). BUYPASS returns F only when Partial Approval Indicator 1 is sent and the network approves less than the $15.00 requested, so the test needs a card whose available balance is below $15.00.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r19"></a>19

</td>
<td align="left" valign="top">

**843 TCs** (validator rule `TERMINAL_PLACEHOLDER`)<br>TC-012465 to TC-012555 (91 TCs)<br>TC-012557 to TC-012560 (4 TCs)<br>TC-012562 to TC-012566 (5 TCs)<br>TC-012570 to TC-012573 (4 TCs)<br>TC-012575 to TC-012606 (32 TCs)<br>TC-012608 to TC-012611 (4 TCs)<br>TC-012613 to TC-012617 (5 TCs)<br>TC-012621 to TC-012624 (4 TCs)<br>TC-012626 to TC-012645 (20 TCs)<br>TC-012647 to TC-012650 (4 TCs)<br>TC-012652 to TC-012656 (5 TCs)<br>TC-012660 to TC-012663 (4 TCs)<br>TC-012665<br>TC-012667 to TC-012687 (21 TCs)<br>TC-012689 to TC-012692 (4 TCs)<br>TC-012694 to TC-012698 (5 TCs)<br>TC-012702 to TC-012705 (4 TCs)<br>TC-012707 to TC-012727 (21 TCs)<br>TC-012729 to TC-012732 (4 TCs)<br>TC-012734 to TC-012738 (5 TCs)<br>TC-012742 to TC-012763 (22 TCs)<br>TC-012765 to TC-012769 (5 TCs)<br>TC-012771 to TC-012773 (3 TCs)<br>TC-012775 to TC-012778 (4 TCs)<br>TC-012780 to TC-012784 (5 TCs)<br>TC-012788 to TC-012791 (4 TCs)<br>TC-012793 to TC-013338 (546 TCs)<br>TC-013340<br>TC-013342 to TC-013344 (3 TCs)<br>TC-013346 to TC-013348 (3 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Terminal Identifier is a generated placeholder)<br>`I-01`

</td>
<td align="left" valign="top">

**The Terminal Identifier is a generated placeholder, yet the test cases are marked ready.**<br><br>**What the validator reports:**<br>• The Terminal Identifier is a placeholder: The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.<br><br>**BA explanation:** *"Every request uses a made-up terminal. BUYPASS only accepts terminals it has set up, so these tests cannot run until the real Terminal ID is supplied - and they should not be 'ready' until then."*<br><br>**Expected:** Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.<br><br>**How to check:** merchant_provenance = placeholder; flags MERCHANT_PLACEHOLDER.<br><br>**Action:**<br>• Client / BUYPASS supply the real Terminal Identifier of the merchant's terminal; every step uses it and the Segment 100 length is recalculated.<br>• A test case with a placeholder terminal has a status other than 'ready'.<br>• A regression check flags 'ready' test cases whose merchant is a placeholder.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "The Terminal Identifier must be assigned by and set up at BUYPASS." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code)." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br><br>
**Detailed report:** [technical sheet, Defect 4](<Visa_Credit_Defect_Demo_Sheet.md#d4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012465** (BR2_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-012465.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`4870813597449052`**<br>• **Card Discretionary Block Data** = **`311220132172596`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`** ⚠️<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is awaited.** The Terminal Identifier is a placeholder ⚠️<br>• **Where** = `Standard Message Data Segment -> TerminalIdentifier (every step)`<br>• **Actual** = `JX41894821001` ⚠️<br>• **Expected** = Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location.<br><br>**Why:** The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r20"></a>20

</td>
<td align="left" valign="top">

**241 TCs** (validator rules: `EMV_CA_CHECKSUM_SAMPLE` 241, `EMV_PLACEHOLDER_CRYPTO` 241, `EMV_CONTACTLESS_TEMPLATE` 119)<br>TC-012465 to TC-012553 (89 TCs)<br>TC-012842 to TC-012887 (46 TCs)<br>TC-013051 to TC-013068 (18 TCs)<br>TC-013118 to TC-013125 (8 TCs)<br>TC-013144 to TC-013147 (4 TCs)<br>TC-013158 to TC-013161 (4 TCs)<br>TC-013172 to TC-013179 (8 TCs)<br>TC-013195 to TC-013198 (4 TCs)<br>TC-013209, TC-013210<br>TC-013216 to TC-013227 (12 TCs)<br>TC-013243 to TC-013266 (24 TCs)<br>TC-013299 to TC-013310 (12 TCs)<br>TC-013323, TC-013324, TC-013330, TC-013331, TC-013338, TC-013340<br>TC-013342, TC-013344, TC-013346, TC-013348<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(EMV chip data is generated, not from a card / simulator)<br>`I-04`

</td>
<td align="left" valign="top">

**EMV chip data is generated, not captured from a card or simulator.**<br><br>**What the validator reports:**<br>• The CA Public Key File Checksum is a sample value: The format is right (25 digits), but the value must be the checksum received in the device's last CA Public Key File Load; the test case marks it as a configured test-data value.<br>• Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders: ATL105 requires the exact values from the card-to-terminal interface; generated values cannot be authenticated by the issuer.<br>• Contactless chip data reuses the contact tag set: The contactless request carries the same tags as the contact requests and no contactless-specific tag (9F6E, 9F6D, 9F7C, 9F66). ATL105 Appendix R lists an example only, so this cannot be decided from the spec.<br><br>**BA explanation:** *"Cryptogram, counters and terminal results in the chip data are generated values. The issuer cannot validate them, so the test needs chip data from the client's test card or simulator."*<br><br>**Expected:** Confirm the checksum of the host's current CA Public Key file before execution. Produce the chip data with a card simulator / HSM before execution.<br><br>**How to check:** See the EMV finding text in the guide / sheet.<br><br>**Action:**<br>• Element 190 comes from the client's test card or simulator; the CA Public Key checksum comes from the current key load.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.470** (printed 13-137), Element 187 CA Public Key File Checksum (Chapter 13): "Once received, the checksum must be used for all subsequent EMV transaction requests from this device." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=470>)<br>
**ATL105 2026-3, PDF p.471** (printed 13-138), Element 190 EMV Chip Data (Chapter 13): "All data elements must contain the exact values that were present on the card to terminal interface." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=471>)<br>
**ATL105 2026-3, PDF p.690** (printed Appendix R-1), Appendix R. EMV Chip Data Example: "The below table does not contain complete list of tags." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=690>)<br><br>
**Detailed report:** [technical sheet, Defect 8](<Visa_Credit_Defect_Demo_Sheet.md#d8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012465** (BR2_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-012465.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`4870813597449052`**<br>• **Card Discretionary Block Data** = **`311220132172596`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.** ⚠️<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is awaited.** The CA Public Key File Checksum is a sample value ⚠️<br>• **Where** = `EMV Request Data Segment -> CAPublicKeyFileChecksum (every EMV request)`<br>• **Actual** = `2012091700000100000102171` ⚠️<br>• **Expected** = Confirm the checksum of the host's current CA Public Key file before execution.<br><br>**Why:** The format is right (25 digits), but the value must be the checksum received in the device's last CA Public Key File Load; the test case marks it as a configured test-data value.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r21"></a>21

</td>
<td align="left" valign="top">

**74 TCs** (validator rule `TOTALS_VERSION_PLACEHOLDER`)<br>TC-012497, TC-012498, TC-012543, TC-012544, TC-012587, TC-012588<br>TC-012637, TC-012638, TC-012677, TC-012678, TC-012718, TC-012719<br>TC-012759, TC-012760, TC-012804, TC-012805, TC-012824, TC-012825<br>TC-012838, TC-012839<br>TC-012859 to TC-012861 (3 TCs)<br>TC-012882 to TC-012884 (3 TCs)<br>TC-012905 to TC-012907 (3 TCs)<br>TC-012925 to TC-012927 (3 TCs)<br>TC-012945 to TC-012947 (3 TCs)<br>TC-012965 to TC-012967 (3 TCs)<br>TC-012985 to TC-012987 (3 TCs)<br>TC-013005 to TC-013007 (3 TCs)<br>TC-013019 to TC-013021 (3 TCs)<br>TC-013045 to TC-013047 (3 TCs)<br>TC-013056, TC-013057, TC-013065, TC-013066, TC-013074, TC-013075<br>TC-013083, TC-013084, TC-013091, TC-013092, TC-013099, TC-013100<br>TC-013107, TC-013108, TC-013115, TC-013116, TC-013119, TC-013123<br>TC-013127, TC-013130, TC-013133, TC-013136, TC-013139, TC-013142<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Totals Request device versions are generated placeholders)<br>`I-05`

</td>
<td align="left" valign="top">

**Totals Request device versions are generated placeholders.**<br><br>**What the validator reports:**<br>• The device version fields of the Totals Request are generated values: ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.<br><br>**Expected:** Use the versions of the certified device that runs the test.<br><br>**How to check:** Hardware/Software/Firmware Version hold random strings.<br><br>**Action:**<br>• Client to supply the versions of the certified device.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.379** (printed 13-46), Element 43 Hardware Version (Chapter 13): "Fixed length of four or eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=379>)<br>
**ATL105 2026-3, PDF p.407** (printed 13-74), Element 96 Software Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=407>)<br>
**ATL105 2026-3, PDF p.377** (printed 13-44), Element 39 Firmware Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=377>)<br><br>
**Detailed report:** [technical sheet, Defect 12](<Visa_Credit_Defect_Demo_Sheet.md#d12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012497** (BR2_TS1_TC34)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-012497.step1.purchase.json`, `TD-TC-012497.step2.reversal.json`, `TD-TC-012497.step3.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-012497.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`083`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`4758188594816448`**<br>• **Card Discretionary Block Data** = **`310720184918374`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-012497.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `020`<br>• **Account Number** = **`4758188594816448`**<br>• **Card Discretionary Block Data** = **`3107`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`8LT8XC`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-012497.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`084`** ⚠️<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br><br>**What is awaited.** The device version fields of the Totals Request are generated values ⚠️<br>• **Where** = `TD-TC-012497.step3.totals.json -> Totals Data Segment`<br>• **Actual** = `KWN85B9Q, Q9E9WR8P, UZLXBNA5` ⚠️<br>• **Expected** = Use the versions of the certified device that runs the test.<br><br>**Why:** ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r22"></a>22

</td>
<td align="left" valign="top">

**106 TCs** (validator rule `KB_DECLARED_STAND_IN`)<br>Reviewed by the AI: TC-012507 (CONFIRMED `d3bfe642`), TC-012499 (CONFIRMED `3f3f26a7`)<br>TC-012499, TC-012507, TC-012531, TC-012551, TC-012589, TC-012593<br>TC-012598 to TC-012604 (7 TCs)<br>TC-012639, TC-012643, TC-012679, TC-012683, TC-012720, TC-012724<br>TC-012765, TC-012806, TC-012810, TC-012826, TC-012840, TC-012863<br>TC-012864, TC-012886, TC-012887, TC-012908, TC-012909, TC-012928<br>TC-012929, TC-012948, TC-012949, TC-012968, TC-012969, TC-012988<br>TC-012989, TC-013008, TC-013009<br>TC-013022 to TC-013029 (8 TCs)<br>TC-013048, TC-013049, TC-013059, TC-013068, TC-013076, TC-013085<br>TC-013093, TC-013101, TC-013109, TC-013117, TC-013121, TC-013125<br>TC-013128, TC-013131, TC-013134, TC-013137, TC-013140, TC-013143<br>TC-013145, TC-013147, TC-013149, TC-013151, TC-013153, TC-013155<br>TC-013157, TC-013159, TC-013161, TC-013163, TC-013165, TC-013167<br>TC-013169, TC-013171, TC-013175, TC-013179, TC-013182, TC-013185<br>TC-013188, TC-013191, TC-013194, TC-013196, TC-013198, TC-013200<br>TC-013202, TC-013204, TC-013206, TC-013208, TC-013221, TC-013227<br>TC-013232, TC-013237, TC-013242, TC-013254, TC-013266, TC-013278<br>TC-013288, TC-013298, TC-013343, TC-013344<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value))<br>`I-12`

</td>
<td align="left" valign="top">

**Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value).**<br><br>**What the validator reports:**<br>• Declared stand-in (awaiting_client_value): Account Number: Declared stand-in: test_data_meta/TD-TC-012507.meta.json lists AccountNumber = '4489588974125235' as awaiting_client_value (replaced by client outcome test card (config/test_data/issuer_outcome_profiles.json)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '4489588974125235'.<br><br>**Why it matters:** Declared stand-in: test_data_meta/TD-TC-013343.meta.json lists AccountNumber = '4503747657183513' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '4503747657183513'.<br><br>**Expected:** Client to supply the value; recalculate the segment length when it is filled in.<br><br>**How to check:** Open the step's test_data_meta/&lt;file&gt;.meta.json: valueSubstitutions lists the field with kind awaiting_client_value; the test case lists it in awaiting_inputs.<br><br>**Action:**<br>• Client to supply the value; recalculate the segment length when it is filled in.<br><br>**AI review:** **CONFIRMED** for TC-012507 (`d3bfe642`): Opened TD-TC-012507.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.; **CONFIRMED** for TC-012499 (`3f3f26a7`): Opened TD-TC-012499.json (line 16) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.<br><br>
**Detailed report:** [technical sheet, Defect 10](<Visa_Credit_Defect_Demo_Sheet.md#d10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012507** (BR2_TS1_TC44)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** Response / oracle check: Purchase/Capture → declined (issuer decline)<br>**File:** `TD-TC-012507.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`4489588974125235`** ⚠️<br>• **Card Discretionary Block Data** = **`270920184133698`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is awaited.** Declared stand-in (awaiting_client_value): Account Number ⚠️<br>• **Where** = `TD-TC-012507.json -> Standard Message Data Segment -> AccountNumber`<br>• **Actual** = `4489588974125235` ⚠️<br>• **Expected** = Client to supply the value; recalculate the segment length when it is filled in.<br><br>**Why:** Declared stand-in: test_data_meta/TD-TC-012507.meta.json lists AccountNumber = '4489588974125235' as awaiting_client_value (replaced by client outcome test card (config/test_data/issuer_outcome_profiles.json)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '4489588974125235'.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r23"></a>23

</td>
<td align="left" valign="top">

**All 844 TCs** by status (`status` field in `test_cases.jsonl`):<br>• **`pending_sme`**: **136**<br>• **`needs_client_input`**: **622**<br>• **`requires_review`**: **84**<br>• **`blocked_verification`**: **1** (TC-012576)<br>• **`ready`**: **1** (TC-013339)<br><br>Scenario mapping (`requirements_scenarios\business_scenarios.json`): `valid` 155, `unconfirmed` 34, `spec_implied` 7; open SME questions: 9<br><br>Validator result: FAIL 843 · REVIEW 1

</td>
<td align="left" valign="top">

**Execution readiness blocker**

</td>
<td align="left" valign="top">

**Only 1 of 844 test cases is marked ready to run.**<br><br>The generator gives every TC a **status**:<br>• **`pending_sme`** (136): the TC's scenario is not confirmed (`scenario_status` = `unconfirmed` on 136 TCs, `requires_sme` = true on 136). The generator's mapping of this BR's dimension pairs waits for an SME answer: `open_pair_questions.json` lists **9** questions (`txn_category-entry_mode` 8, `program-entry_mode` 1).<br>• **`needs_client_input`** (622): waiting for client values (rows 19-22).<br>• **`requires_review`** (84): a reviewer must check the TC before it runs.<br>• **`blocked_verification`** (1): the generator's own verification failed, e.g. TC-012576: *"FORMAT_INVALID: 1 sent value(s) outside their element's character type / length (TC-012576 Card Discretionary Block Data='TEST/CARDHOLDER^29111012' (AN, max 51))"*.<br>• **`ready`** (1): TC-013339.<br><br>**Client inputs named in the TCs** (`awaiting_inputs`, TCs that name them):<br>• Terminal Identifier registered with BUYPASS (the merchant is a placeholder): 646<br>• Segment 114 client capability: Does the merchant send SKU data?: 197<br>• Segment 153 client capability: Is the merchant entitled to First Data provisioned Network Tokens?: 197<br>• Segment 104 client capability: Purchase-card (commercial) test card and the merchant's purchase-card data (Purchase Code, tax/freight/duty, ship-to).: 131<br>• Segment 108 client capability: Loyalty program data (loyalty card / unit of work) for loyalty-with-payment tests.: 131<br>• Segment 123 SME decision: SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized' (MasterCard Token / DSRP / Visa TAVV), making Segment 123 re…: 95<br><br>**Effect:** the run set is generated and validated, but almost none of it can be executed yet.<br><br>**Action:** the SME answers the open mapping questions (unblocks the `pending_sme` TCs), the client supplies the awaited values (rows 19-22), and the generator rechecks the blocked TCs.

</td>
<td align="left" valign="top">

**Test case:** **TC-013339** (BR2_TS29_TC1), the BR's only `ready` TC<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry required Standard Message Data Segment omitted → declined"*<br>**Goal:** required segment 100 Standard Message Data Segment omitted<br>**File:** `TD-TC-013339.json`, status `ready`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 3: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Why it is ready.**<br>• `status` = `ready` ✅ - the only status that can run as delivered<br>• Test type: `Single rule broken`, polarity `Negative`; `scenario_status` = `valid`<br>• `awaiting_inputs`: none - no client value to wait for ✅<br>• Contrast: the BR's first happy path TC-012465 is `needs_client_input`, awaiting *"Terminal Identifier of merchant M01 registered with the host (merchants.json terminal_id); JX41894821001 is a same-layout generated value"* ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r24"></a>24

</td>
<td align="left" valign="top">

**843 TCs** affected; **1,540 findings** (no test-data change for the rejected examples)<br>Validator rule → findings / TCs:<br>• `FIELD_2` (D-09/D-11) → 1,362 / 843<br>• `FIELD_105_13` (D-11) → 10 / 10<br>• `COF_INDICATORS_MISSING` (D-09/D-11) → 168 / 100

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(rules written for MasterCard Credit)

</td>
<td align="left" valign="top">

**The validator applies MasterCard Credit rules to this credit BR, so these findings do not fit the card family under test.**<br><br>Validator result of this BR: FAIL 843 of 844 TCs (MasterCard Credit itself: FAIL 34 of 839). The rules concerned:<br>• **`FIELD_2`** expects the MasterCard account range 51-55 / 2221-2720 on every card (row 25)<br>• **`FIELD_105_13`** expects the CC (MasterCard / Visa) bucket on every Totals Request (row 27)<br>• **`COF_INDICATORS_MISSING`** expects the MasterCard MIT/CIT table (Table 056 sub-table 09) on credential-on-file requests (row 26)<br><br>**Review:** the AI review rejected the reviewed example of each rule (rows named above). The other findings of the same rules were not reviewed one by one; they stay listed in the easy-read sheet. This is a validator limitation, not proof that every listed request is correct.<br><br>**Action (framework owners):** make these rules network-aware before the next run. **Don't raise them as test-data defects** without checking the card family's own rules.

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** network-specific validation<br><br>**Step 1: Which rules?** The 3 validator rules in column 2. ⚠️<br><br>**Step 2: What was checked.** One reviewed example per rule, rejected with the evidence in its own row.<br><br>**Step 3: What is missing.** The other findings of those rules were not reviewed one by one.<br><br>**Step 4: Action.** Read the rows named in the description, then check the remaining TCs of a rule only if the rule is made network-aware.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r25"></a>25

</td>
<td align="left" valign="top">

**4 reviewed TCs**<br>TC-012481 → TD-TC-012481.step1.purchase.json, TD-TC-012481.step2.reversal.json (REJECTED `0be45503`)<br>TC-012465 → TD-TC-012465.json (REJECTED `b0e116c3`)<br>TC-012507 → TD-TC-012507.json (REJECTED `d4ed60aa`)<br>TC-012598 → TD-TC-012598.json (REJECTED `c71c7f4c`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (839):**<br>TC-012466 to TC-012480 (15 TCs)<br>TC-012482 to TC-012506 (25 TCs)<br>TC-012508 to TC-012555 (48 TCs)<br>TC-012557 to TC-012560 (4 TCs)<br>TC-012562 to TC-012566 (5 TCs)<br>TC-012570 to TC-012573 (4 TCs)<br>TC-012575 to TC-012597 (23 TCs)<br>TC-012599 to TC-012606 (8 TCs)<br>TC-012608 to TC-012611 (4 TCs)<br>TC-012613 to TC-012617 (5 TCs)<br>TC-012621 to TC-012624 (4 TCs)<br>TC-012626 to TC-012645 (20 TCs)<br>TC-012647 to TC-012650 (4 TCs)<br>TC-012652 to TC-012656 (5 TCs)<br>TC-012660 to TC-012663 (4 TCs)<br>TC-012665<br>TC-012667 to TC-012687 (21 TCs)<br>TC-012689 to TC-012692 (4 TCs)<br>TC-012694 to TC-012698 (5 TCs)<br>TC-012702 to TC-012705 (4 TCs)<br>TC-012707 to TC-012727 (21 TCs)<br>TC-012729 to TC-012732 (4 TCs)<br>TC-012734 to TC-012738 (5 TCs)<br>TC-012742 to TC-012763 (22 TCs)<br>TC-012765 to TC-012769 (5 TCs)<br>TC-012771 to TC-012773 (3 TCs)<br>TC-012775 to TC-012778 (4 TCs)<br>TC-012780 to TC-012784 (5 TCs)<br>TC-012788 to TC-012791 (4 TCs)<br>TC-012793 to TC-013338 (546 TCs)<br>TC-013340<br>TC-013342 to TC-013344 (3 TCs)<br>TC-013346 to TC-013348 (3 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-09`, `D-11`

</td>
<td align="left" valign="top">

**The account number fits its own card brand; the MasterCard range does not apply.**<br><br>The validator applies the MasterCard range 51-55 / 2221-2720 to every card. The reviewed numbers belong to the network's own brand, are up to 24 digits and pass the check-digit test.<br><br>**Conclusion:** A 16-digit Visa Credit account number with a valid check digit; the MasterCard range does not apply<br><br>**Specification check:**<br>
**ELEM-A-RULE-003** (compendium p.79) [AI review]: "variable, ≤24 bytes" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=79>)<br><br>
**Recorded reviews:** `0be45503` · `b0e116c3` · `d4ed60aa` · `c71c7f4c`; **REJECTED** 4; confidence `high` 4<br>**Detailed report:** [technical sheet, AI review](<Visa_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 1](<Visa_Credit_Defect_Demo_Sheet.md#d1>) · [technical sheet, Defect 5](<Visa_Credit_Defect_Demo_Sheet.md#d5>) · [easy-read card 2](<Visa_Credit_Defect_Sheet_Easy_Read.md#p2>) · [easy-read card 6](<Visa_Credit_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012481** (BR2_TS1_TC18)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-012481.step1.purchase.json`, `TD-TC-012481.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 100 -> AccountNumber`<br><br>**Step 2: What the test data sends / setup.** `4097646178495327 (BIN 409764, 16 digits, check digit valid)` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-012481.step1.purchase.json line 14. The validator applies the MasterCard range 51-55 / 2221-2720 to every card, but this is a test of Visa Credit; the ATL105 Account Number format is variable up to 24 bytes and the value passes the check-digit test, so the MasterCard-range finding is a framework false positive for this network.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** A 16-digit Visa Credit account number with a valid check digit; the MasterCard range does not apply

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r26"></a>26

</td>
<td align="left" valign="top">

**2 reviewed TCs**<br>TC-012742 → TD-TC-012742.step1.purchase.json, TD-TC-012742.step2.reversal.json (REJECTED `1e645f2b`)<br>TC-012727 → TD-TC-012727.json (REJECTED `c7db4b81`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (98):**<br>TC-012729 to TC-012732 (4 TCs)<br>TC-012734 to TC-012738 (5 TCs)<br>TC-012743 to TC-012763 (21 TCs)<br>TC-012765 to TC-012769 (5 TCs)<br>TC-012771, TC-012772<br>TC-012827 to TC-012841 (15 TCs)<br>TC-012970 to TC-012989 (20 TCs)<br>TC-013036 to TC-013050 (15 TCs)<br>TC-013102 to TC-013109 (8 TCs)<br>TC-013138 to TC-013140 (3 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-09`, `D-11`

</td>
<td align="left" valign="top">

**The MasterCard MIT/CIT table is not required for this card brand.**<br><br>The credential-on-file requests already send Table 032/08 and Table 049/02; the only missing item the validator names is Table 056 sub-table 09, which ATL105 describes for the MasterCard card type.<br><br>**Conclusion:** No Table 056 sub-table 09 for a Visa Credit card; the COF indicators 032/08 and 049/02 are sent<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.142** (printed 10-65) [AI review]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=142>)<br><br>
**Recorded reviews:** `1e645f2b` · `c7db4b81`; **REJECTED** 2; confidence `high` 2<br>**Detailed report:** [technical sheet, AI review](<Visa_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 5](<Visa_Credit_Defect_Demo_Sheet.md#d5>) · [technical sheet, Defect 1](<Visa_Credit_Defect_Demo_Sheet.md#d1>) · [easy-read card 3](<Visa_Credit_Defect_Sheet_Easy_Read.md#p3>) · [easy-read card 7](<Visa_Credit_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012742** (BR2_TS7_TC11)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-012742.step1.purchase.json`, `TD-TC-012742.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Step 1 Segment 111 -> Table 056 sub-table 09`<br><br>**Step 2: What the test data sends / setup.** `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-012742.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a Visa Credit test.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** No Table 056 sub-table 09 for a Visa Credit card; the COF indicators 032/08 and 049/02 are sent

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r27"></a>27

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-012861 → TD-TC-012861.step1.auth-only.json, TD-TC-012861.step2.totals.json (REJECTED `f2467382`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (9):**<br>TC-012884 → TD-TC-012884.step1.auth-only.json, TD-TC-012884.step2.totals.json<br>TC-012907 → TD-TC-012907.step1.auth-only.json, TD-TC-012907.step2.totals.json<br>TC-012927 → TD-TC-012927.step1.auth-only.json, TD-TC-012927.step2.totals.json<br>TC-012947 → TD-TC-012947.step1.auth-only.json, TD-TC-012947.step2.totals.json<br>TC-012967 → TD-TC-012967.step1.auth-only.json, TD-TC-012967.step2.totals.json<br>TC-012987 → TD-TC-012987.step1.auth-only.json, TD-TC-012987.step2.totals.json<br>TC-013007 → TD-TC-013007.step1.auth-only.json, TD-TC-013007.step2.totals.json<br>TC-013021 → TD-TC-013021.step1.moto-auth-only.json, TD-TC-013021.step2.totals.json<br>TC-013047 → TD-TC-013047.step1.moto-auth-only.json, TD-TC-013047.step2.totals.json

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-11`

</td>
<td align="left" valign="top">

**The totals card label matches this card family; the CC bucket does not apply.**<br><br>The validator expects the CC bucket of a MasterCard Credit card on every Totals Request; Section 9.2 lists the category that the reviewed label names (AO, TE, DS, DB, FL, PR, CK, EF).<br><br>**Conclusion:** 'AO' (Section 9.2 category of this flow), as sent<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.69** (printed 9-7) [AI review]: "AO Authorization only" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=69>)<br><br>
**Recorded reviews:** `f2467382`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<Visa_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 5](<Visa_Credit_Defect_Demo_Sheet.md#d5>) · [easy-read card 8](<Visa_Credit_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012861** (BR2_TS11_TC22)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only approved → Totals Request<br>**File:** `TD-TC-012861.step1.auth-only.json`, `TD-TC-012861.step2.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 105 -> CardLabel`<br><br>**Step 2: What the test data sends / setup.** `'AO'` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-012861.step1.auth-only.json, TD-TC-012861.step2.totals.json. The totals request (line 20) uses the 'AO' category and every financial step is an Authorization Only, which Section 9.2 groups under 'AO'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** 'AO' (Section 9.2 category of this flow), as sent

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r28"></a>28

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-013339 → TD-TC-013339.json (REJECTED `a1a47815`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (48):**<br>TC-012482, TC-012484, TC-012527, TC-012529, TC-012571, TC-012573<br>TC-012622, TC-012624, TC-012661, TC-012663, TC-012703, TC-012705<br>TC-012743, TC-012745, TC-012789, TC-012791, TC-012815, TC-012817<br>TC-012829, TC-012831, TC-012844, TC-012846, TC-012867, TC-012869<br>TC-012892, TC-012894, TC-012912, TC-012914, TC-012932, TC-012934<br>TC-012952, TC-012954, TC-012972, TC-012974, TC-012992, TC-012994<br>TC-013012, TC-013014, TC-013038, TC-013040, TC-013053, TC-013062<br>TC-013071, TC-013080, TC-013088, TC-013096, TC-013104, TC-013112<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`C-07`

</td>
<td align="left" valign="top">

**The 'different terminal' is an environment value, not a test-data defect.**<br><br>The second terminal of a different-terminal test is generated; the recorded BA/dev decision classes it as an environment value assigned by BUYPASS. Where Segment 100 is deliberately omitted there is no terminal at all.<br><br>**Conclusion:** Do not infer a different generated terminal from an omitted segment<br><br>
**Recorded reviews:** `a1a47815`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<Visa_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 6](<Visa_Credit_Defect_Demo_Sheet.md#d6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013339** (BR2_TS29_TC1)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry required Standard Message Data Segment omitted → declined"*<br>**Goal:** required segment 100 Standard Message Data Segment omitted<br>**File:** `TD-TC-013339.json`, status `ready`<br><br>**Step 1: What the TC carries.** `Segment 100 -> TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `Segment 100 omitted; no TerminalIdentifier` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened TD-TC-013339.json. The negative objective (required segment 100 Standard Message Data Segment omitted) omits Segment 100; the finding's empty value comes from that design, not from an unregistered terminal. The recorded C-07 filter also treats the generated terminal as an environment value, not a test-data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** Do not infer a different generated terminal from an omitted segment

</td>
</tr>
</tbody>
</table>
