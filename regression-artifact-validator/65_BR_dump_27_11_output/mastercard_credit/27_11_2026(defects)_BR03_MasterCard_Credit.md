# Run Set 27-11-2026: Defect Sheet (BR3 MasterCard Credit, ATL105 2026-4)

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

[`65_BR_dump_27_11\mastercard_credit\test_cases\test_cases.jsonl`](<../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl>) (839 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

[`65_BR_dump_27_11\mastercard_credit\test_data`](<../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data>) (1,440 files)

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

`atl105-full-generated-942cca839b` (business requirement **BR3**, Credit card family; generator run `20261127T140204857886Z`, state `CANDIDATE`, dimension mapping `candidate`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

[MasterCard_Credit_Defect_Demo_Sheet.md](<MasterCard_Credit_Defect_Demo_Sheet.md>) (technical sheet) · [MasterCard_Credit_Defect_Sheet_Easy_Read.md](<MasterCard_Credit_Defect_Sheet_Easy_Read.md>) (easy-read sheet)

</td>
</tr>
<tr>
<td align="left" valign="top">

Validation

</td>
<td align="left" valign="top">

`atl105_kb.py validate-run`, run key `mastercard_credit:main:20261130-165005-eff5e6`: BLOCKED 804 · FAIL 34 · REVIEW 1; AI review: 26 recorded results (NEEDS_SME 13 · COMPLIANT 7 · CONFIRMED 4 · REJECTED 2); `finalize` citation problems: 0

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

5-8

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

12-27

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

28-29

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

**Coverage of the main report:** every section of [MasterCard_Credit_Defect_Demo_Sheet.md](<MasterCard_Credit_Defect_Demo_Sheet.md>) and every card of [MasterCard_Credit_Defect_Sheet_Easy_Read.md](<MasterCard_Credit_Defect_Sheet_Easy_Read.md>) has a row here.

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

§ Purpose and scope: readiness of the 839 TCs (618 `needs_client_input`, 134 `pending_sme`, 84 `requires_review`, 2 `blocked_verification`, 1 `ready`)

</td>
<td align="left" valign="top">

27

</td>
</tr>
<tr>
<td align="left" valign="top">

§ What changed since the 27-11 run

</td>
<td align="left" valign="top">

No defect row: compared with the 27-11 MasterCard Credit run, every defect kind has the same count (new: none; gone: none)

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Declared stand-in values (sidecar `valueSubstitutions`)

</td>
<td align="left" valign="top">

26

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 1: Other negative tests that break a second rule besides the one under test (`D-09`; 3 TCs)

</td>
<td align="left" valign="top">

3-4, 21

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 2: Card read from the chip or stripe, but the card data is only an MMYY expiry (`D-13`; 4 TCs)

</td>
<td align="left" valign="top">

14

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

§ Defect 4: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready (`I-01`; 838 TCs)

</td>
<td align="left" valign="top">

23

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 5: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) (`D-11`; 11 TCs)

</td>
<td align="left" valign="top">

2, 28

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 6: 'Different terminal' negative tests use a terminal BUYPASS does not know (`C-07`; 49 TCs)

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

18

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 8: EMV chip data is generated, not captured from a card or simulator (`I-04`; 243 TCs)

</td>
<td align="left" valign="top">

24

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 9: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (`I-12`; 102 TCs)

</td>
<td align="left" valign="top">

26

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 10: Other points to confirm (`S-05`; 76 TCs)

</td>
<td align="left" valign="top">

19, 22

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 11: Totals Request device versions are generated placeholders (`I-05`; 74 TCs)

</td>
<td align="left" valign="top">

25

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 12: Totals: Authorization Only (AO) bucket after the flow (`S-02`; 10 TCs)

</td>
<td align="left" valign="top">

17

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 13: Expiry format for stored credentials (entry mode 10) not stated (`S-01`; 95 TCs)

</td>
<td align="left" valign="top">

16

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 14: Expected Response Code not stated for a step, or several codes accepted (`C-04`; 299 TCs)

</td>
<td align="left" valign="top">

12

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 15: Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts (`S-06`; 8 TCs)

</td>
<td align="left" valign="top">

20

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 16: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (`Q-03, Q-02`; 95 TCs)

</td>
<td align="left" valign="top">

5-8

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Not defects (shown so they are not raised again)

</td>
<td align="left" valign="top">

No defect row: 6 × Intended violation of a negative test (correct), 1 × Information in the sheet's examples; validator groups `INFO` 430 TC findings, `N-01` 121 TC findings, `V-01` 26 TC findings (N-01 = intended violation of a negative test, INFO = information, V-01 = rule not applicable)

</td>
</tr>
<tr>
<td align="left" valign="top">

§ AI review (Copilot): 26 recorded results

</td>
<td align="left" valign="top">

NEEDS_SME 13 (rows 12-21); COMPLIANT 7 (no defect; listed in the technical sheet); CONFIRMED 4 (rows 1-2, 26); REJECTED 2 (rows 28-29)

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

Easy-read card 2: The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

2

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 3: Table 005 length is wrong (Other negative tests that break a second rule besides the one under test) (`D-09`)

</td>
<td align="left" valign="top">

3

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 4: The terminal is described two different ways in the same message (Other negative tests that break a second rule besides the one under test) (`D-09`)

</td>
<td align="left" valign="top">

4

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 5: Card read from the chip or stripe, but the card data is only an MMYY expiry (`D-13`)

</td>
<td align="left" valign="top">

14

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 6: Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

28

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 7: Expected Response Code not stated for a step, or several codes accepted (`C-04`)

</td>
<td align="left" valign="top">

12

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 8: The quote cited for p.87 comes from an unrelated section (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context) (`Q-04`)

</td>
<td align="left" valign="top">

5

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 9: The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context) (`Q-03`)

</td>
<td align="left" valign="top">

6

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 10: The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context) (`Q-04`)

</td>
<td align="left" valign="top">

7

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 11: Outdated page cited for the POS Entry Mode table (Table 005) (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context) (`Q-02`)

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

27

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

**28 TCs**<br>TC-009226 → TD-TC-009226.step1.auth-only.json, TD-TC-009226.step2.completion.json, TD-TC-009226.step3.totals.json<br>TC-009227 → TD-TC-009227.step1.auth-only.json, TD-TC-009227.step2.totals.json<br>TC-009250 → TD-TC-009250.step1.auth-only.json, TD-TC-009250.step2.completion.json, TD-TC-009250.step3.totals.json<br>TC-009251 → TD-TC-009251.step1.auth-only.json, TD-TC-009251.step2.totals.json<br>TC-009276 → TD-TC-009276.step1.auth-only.json, TD-TC-009276.step2.completion.json, TD-TC-009276.step3.totals.json<br>TC-009277 → TD-TC-009277.step1.auth-only.json, TD-TC-009277.step2.totals.json<br>TC-009297 → TD-TC-009297.step1.auth-only.json, TD-TC-009297.step2.completion.json, TD-TC-009297.step3.totals.json<br>TC-009298 → TD-TC-009298.step1.auth-only.json, TD-TC-009298.step2.totals.json<br>TC-009318 → TD-TC-009318.step1.auth-only.json, TD-TC-009318.step2.completion.json, TD-TC-009318.step3.totals.json<br>TC-009319 → TD-TC-009319.step1.auth-only.json, TD-TC-009319.step2.totals.json<br>TC-009339 → TD-TC-009339.step1.auth-only.json, TD-TC-009339.step2.completion.json, TD-TC-009339.step3.totals.json<br>TC-009340 → TD-TC-009340.step1.auth-only.json, TD-TC-009340.step2.totals.json<br>TC-009360 → TD-TC-009360.step1.auth-only.json, TD-TC-009360.step2.completion.json, TD-TC-009360.step3.totals.json<br>TC-009361 → TD-TC-009361.step1.auth-only.json, TD-TC-009361.step2.totals.json<br>TC-009381 → TD-TC-009381.step1.auth-only.json, TD-TC-009381.step2.completion.json, TD-TC-009381.step3.totals.json<br>TC-009382 → TD-TC-009382.step1.auth-only.json, TD-TC-009382.step2.totals.json<br>TC-009395 → TD-TC-009395.step1.moto-auth-only.json, TD-TC-009395.step2.completion.json, TD-TC-009395.step3.totals.json<br>TC-009396 → TD-TC-009396.step1.moto-auth-only.json, TD-TC-009396.step2.totals.json<br>TC-009424 → TD-TC-009424.step1.moto-auth-only.json, TD-TC-009424.step2.completion.json, TD-TC-009424.step3.totals.json<br>TC-009425 → TD-TC-009425.step1.moto-auth-only.json, TD-TC-009425.step2.totals.json<br>TC-009433 → TD-TC-009433.step1.return.json, TD-TC-009433.step2.void-return.json, TD-TC-009433.step3.totals.json<br>TC-009442 → TD-TC-009442.step1.return.json, TD-TC-009442.step2.void-return.json, TD-TC-009442.step3.totals.json<br>TC-009451 → TD-TC-009451.step1.return.json, TD-TC-009451.step2.void-return.json, TD-TC-009451.step3.totals.json<br>TC-009461 → TD-TC-009461.step1.return.json, TD-TC-009461.step2.void-return.json, TD-TC-009461.step3.totals.json<br>TC-009469 → TD-TC-009469.step1.return.json, TD-TC-009469.step2.void-return.json, TD-TC-009469.step3.totals.json<br>TC-009477 → TD-TC-009477.step1.return.json, TD-TC-009477.step2.void-return.json, TD-TC-009477.step3.totals.json<br>TC-009485 → TD-TC-009485.step1.return.json, TD-TC-009485.step2.void-return.json, TD-TC-009485.step3.totals.json<br>TC-009493 → TD-TC-009493.step1.return.json, TD-TC-009493.step2.void-return.json, TD-TC-009493.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(The final totals do not add up the approved transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**The final totals do not add up the approved transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Why (AI review):** Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation.<br><br>**Review:** ❌ confirmed by the AI review on TC-009226 (result `efada6d3`, high confidence); the other 27 listed TCs carry the same validator finding and were not reviewed one by one.<br><br>**Fix:** count 00001, amount 00001500, grand total 00001500 for this flow<br><br>**Specification check:**<br>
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
**Detailed report:** [easy-read card 1](<MasterCard_Credit_Defect_Sheet_Easy_Read.md#p1>) · [technical sheet, Defect 3](<MasterCard_Credit_Defect_Demo_Sheet.md#d3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009226** (BR3_TS11_TC23)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-009226.step1.auth-only.json`, `TD-TC-009226.step2.completion.json`, `TD-TC-009226.step3.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-009226.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`083`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `3` + `020`<br>• **Account Number** = **`5196663933849620`**<br>• **Card Discretionary Block Data** = **`320220148087727`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-009226.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5196663933849620`**<br>• **Card Discretionary Block Data** = **`3202`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`UYQ1F2`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-009226.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Card Label** = **`CC  `**<br>• **Card Type Total Count** = **`00001`** ✅ (matches the expected value)<br>• **Card Type Total Amount** = **`00000000`** ❌<br>• **Grand Total** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-009226.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step3.totals.json#L5) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r2"></a>2

</td>
<td align="left" valign="top">

**1 TC**<br>TC-009135 → TD-TC-009135.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(A stored-card purchase is missing its transaction-initiation indicator)<br>`D-11`

</td>
<td align="left" valign="top">

**A stored-card purchase is missing its transaction-initiation indicator.**<br><br>Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M').<br><br>**Why (AI review):** Opened TD-TC-009135.json and its sidecar. Entry mode 10 and Table 032/08=C identify a subsequent credential-on-file transaction; Table 049 does not carry the required Transaction Initiation Indicator.<br><br>**Review:** ❌ confirmed by the AI review on TC-009135 (result `b54c4d52`, high confidence).<br><br>**Fix:** Table 049 sub-table 02 present with M or C<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.568** (printed Appendix I-26), Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08: "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=568)<br>
**ATL105 2026-3, PDF p.583** (printed Appendix I-41), Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02: "This field is required for all subsequent Credential on File transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=583)<br>
**ATL105 2026-3, PDF p.142** (printed 10-65), Section 10.13.2.4.2 Stored Credential Use Cases: "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=142)<br>
**ATL105 2026-3, PDF p.631** (printed Appendix J-1), Appendix J. Valid Point-of-Service Entry Mode Codes: "10 Credential on file" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=631)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)<br>
**VARINFO-RULE-098** (compendium p.260) [AI review]: "All subsequent COF txns → 049/02 present (M or C)" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=260)<br>
**VARINFO-RULE-098** (compendium p.260): "All subsequent COF txns → 049/02 present (M or C) pI-40" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=260)<br><br>
**Detailed report:** [easy-read card 2](<MasterCard_Credit_Defect_Sheet_Easy_Read.md#p2>) · [technical sheet, Defect 5](<MasterCard_Credit_Defect_Demo_Sheet.md#d5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009135** (BR3_TS7_TC32)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved"*<br>**Goal:** Response / oracle check: Purchase/Capture sending Merchant Supplementary Data → Merchant Advice Code returned<br>**File:** `TD-TC-009135.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5161527891760486`**<br>• **Card Discretionary Block Data** = **`0929`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `078`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`** ❌<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`071Y`**<br>• Table `056` **Stored Credentials Transaction Additional Data**: Length = **`008`**, Data = **`0904C101`**<br><br>**What is wrong.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'). ❌<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049, 056` ❌<br>• **Expected** = Add Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M').<br><br>**Check by hand:** step 1, [TD-TC-009135.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009135.json#L27) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r3"></a>3

</td>
<td align="left" valign="top">

**1 TC**<br>TC-009729 → TD-TC-009729.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The oversized table data has no declared table length)<br>`D-09`

</td>
<td align="left" valign="top">

**The oversized table data has no declared table length.**<br><br>**What the checker reports:** '' is declared, but the table data 'AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA' is 983 characters long.<br><br>**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** 983<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.243** (printed 12-29), Section 12.10 Variable Information Data Segment: "Identifies the length of Variable Information (Element No. 113)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)<br>
**ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548)<br>
**Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=228)<br><br>
**Detailed report:** [easy-read card 3](<MasterCard_Credit_Defect_Sheet_Easy_Read.md#p3>) · [technical sheet, Defect 1](<MasterCard_Credit_Defect_Demo_Sheet.md#d1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009729** (BR3_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Variable Information one byte over its documented maximum length → declined"*<br>**Goal:** Variable Information one byte over its documented maximum length (982)<br>**File:** `TD-TC-009729.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5194112665756134`**<br>• **Card Discretionary Block Data** = **`300520194983167`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `1019`.** ⚠️<br>• Table `005` **Point-of-Service Entry Mode**: Length = **empty**, Data = `AAAA…A` (983 characters)<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What the checker reports.** '' is declared, but the table data 'AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA' is 983 characters long. ⚠️<br>• **Actual** = (empty) ⚠️<br>• **Expected** = 983<br><br>**Check by hand:** step 1, [TD-TC-009729.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009729.json#L27) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r4"></a>4

</td>
<td align="left" valign="top">

**1 TC**<br>TC-009730 → TD-TC-009730.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The entry-mode capability digit and the terminal capability disagree)<br>`D-09`

</td>
<td align="left" valign="top">

**The entry-mode capability digit and the terminal capability disagree.**<br><br>**What the checker reports:** Table 005 '328' says: 32 entry on a terminal with code 8 (contactless magnetic stripe read capability), which Appendix J note 1 reserves for a terminal with a contactless magstripe reader and no chip. Table 031 '12' says: hybrid reader: contact chip and contactless chip, so the terminal has a chip reader. Both cannot be true for the same terminal: a chip-capable terminal must send 1 (not 8), and a terminal without a chip cannot be 12.<br><br>**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Keep Table 005 = 328 and change Table 031 to 07, which means contactless magnetic stripe read (no contact or contactless chip). Use a separate RFID terminal, not the hybrid chip terminal used by the other test cases.<br><br>**Specification check:**<br>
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
**Detailed report:** [easy-read card 4](<MasterCard_Credit_Defect_Sheet_Easy_Read.md#p4>) · [technical sheet, Defect 1](<MasterCard_Credit_Defect_Demo_Sheet.md#d1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009730** (BR3_TS11_TC3)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only Variable Information Indicator value not in its documented valid values → declined"*<br>**Goal:** Variable Information Indicator value not in its documented valid values<br>**File:** `TD-TC-009730.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `3` + `020`<br>• **Account Number** = **`5174901109543833`**<br>• **Card Discretionary Block Data** = **`0928`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `051`.** ⚠️<br>• Table `AAA` **Table AAA**: Length = **`003`**, Data = **`000`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`328`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What the checker reports.** Table 005 '328' says: 32 entry on a terminal with code 8 (contactless magnetic stripe read capability), which Appendix J note 1 reserves for a terminal with a contactless magstripe reader and no chip. Table 031 '12' says: hybrid reader: contact chip and contactless chip, so the terminal has a chip reader. Both cannot be true for the same terminal: a chip-capable terminal must send 1 (not 8), and a terminal without a chip cannot be 12. ⚠️<br>• **Actual** = `Table 005 = 328, Table 031 = 12` ⚠️<br>• **Expected** = Keep Table 005 = 328 and change Table 031 to 07, which means contactless magnetic stripe read (no contact or contactless chip). Use a separate RFID terminal, not the hybrid chip terminal used by the other test cases.<br><br>**Check by hand:** step 1, [TD-TC-009730.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009730.json#L27) → Variable Information Data Segment (Segment 111) → `Table 005 and Table 031`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r5"></a>5

</td>
<td align="left" valign="top">

**50 TCs**<br>TC-008876, TC-008877, TC-008881, TC-008920, TC-008921, TC-008925<br>TC-008963, TC-008964, TC-008968, TC-009003, TC-009004, TC-009008<br>TC-009042, TC-009043, TC-009047, TC-009081, TC-009082, TC-009086<br>TC-009121, TC-009122, TC-009126, TC-009161, TC-009162, TC-009166<br>TC-009219, TC-009220, TC-009243, TC-009244, TC-009271, TC-009272<br>TC-009292, TC-009293, TC-009313, TC-009314, TC-009334, TC-009335<br>TC-009355, TC-009356, TC-009376, TC-009377, TC-009627, TC-009628<br>TC-009639, TC-009640, TC-009655, TC-009656, TC-009665, TC-009666<br>TC-009675, TC-009676<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 quote cited in the test case comes from an unrelated section)<br>`Q-04`

</td>
<td align="left" valign="top">

**The ATL105 quote cited in the test case comes from an unrelated section.**<br><br>**What the checker reports:** The quote is word-for-word, but it comes from Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service), 2026-4 PDF p.87 (printed 10-8); that section is about FSA/HRA healthcare benefit cards.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Cite Section 10.1.2.1 Partial Approval Transaction, 2026-4 PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.85** (printed 10-8), Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service): "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=85)<br>
**ATL105 2026-3, PDF p.82** (printed 10-5), Section 10.1.2.1 Partial Approval Transaction: "Approved Amount (Element No. 6) contains the approved partial amount, and the POS device must prompt for payment of the remaining balance due on the sale." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=82)<br><br>
**Detailed report:** [easy-read card 8](<MasterCard_Credit_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-008876** (BR3_TS1_TC27)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved"*<br>**Goal:** Valid flow: Purchase/Capture partially approved → Purchase Reversal for the approved amount<br>**File:** `TD-TC-008876.step1.purchase.json`, `TD-TC-008876.step2.void.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-008876.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`083`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5108116058904727`**<br>• **Card Discretionary Block Data** = **`300520108635138`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-008876.step2.void.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`077`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `020`<br>• **Account Number** = **`5108116058904727`**<br>• **Card Discretionary Block Data** = **`3005`**<br>• **Nonfuel Amount** = **`750`**<br>• **Approval Number** = **`Z8SPSX`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What the checker reports.** The quote is word-for-word, but it comes from Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service), 2026-4 PDF p.87 (printed 10-8); that section is about FSA/HRA healthcare benefit cards. ⚠️<br>• **Actual** = `spec_basis[1]` = p.87: "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." ⚠️<br>• **Expected** = Cite Section 10.1.2.1 Partial Approval Transaction, 2026-4 PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 24](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L24)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r6"></a>6

</td>
<td align="left" valign="top">

**44 TCs**<br>TC-008854, TC-008860, TC-008861, TC-008866, TC-008897, TC-008903<br>TC-008904, TC-008909, TC-008940, TC-008947, TC-008980, TC-008987<br>TC-009019, TC-009026, TC-009059, TC-009066, TC-009098, TC-009099<br>TC-009106, TC-009139, TC-009146<br>TC-009399 to TC-009407 (9 TCs)<br>TC-009680, TC-009686, TC-009717, TC-009718, TC-009720<br>TC-009722 to TC-009724 (3 TCs)<br>TC-009726<br>TC-009728 to TC-009732 (5 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 quote cited in the test case is not word for word on its page)<br>`Q-03`

</td>
<td align="left" valign="top">

**The ATL105 quote cited in the test case is not word for word on its page.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [easy-read card 9](<MasterCard_Credit_Defect_Sheet_Easy_Read.md#p9>) · [technical sheet, Defect 16](<MasterCard_Credit_Defect_Demo_Sheet.md#d16>)

</td>
<td align="left" valign="top">

**Test case:** **TC-008854** (BR3_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-008854.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5158644613167836`**<br>• **Card Discretionary Block Data** = **`311020127370826`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What the checker reports.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L2)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r7"></a>7

</td>
<td align="left" valign="top">

**1 TC**<br>TC-009727 → TD-TC-009727.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 rule exists, but the cited page does not state it)<br>`Q-04`

</td>
<td align="left" valign="top">

**The ATL105 rule exists, but the cited page does not state it.**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.77 (printed 9-13) does not say so.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203)<br><br>
**Detailed report:** [easy-read card 10](<MasterCard_Credit_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009727** (BR3_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-009727.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5180544778622934`**<br>• **Card Discretionary Block Data** = **`300420162852830`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**What the checker reports.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 834](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L834)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r8"></a>8

</td>
<td align="left" valign="top">

**1 TC**<br>TC-009729 → TD-TC-009729.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(An outdated page is cited for the POS Entry Mode table)<br>`Q-02`

</td>
<td align="left" valign="top">

**An outdated page is cited for the POS Entry Mode table.**<br><br>**What the checker reports:** The test case cites p.246 for the POS Entry Mode table (Table 005). In ATL105 2026-4, 2026-4 PDF p.246 (printed 12-29) does not contain it; it is on 2026-4 PDF p.555 (printed Appendix I-6).<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Change the cited page from 246 to 555. The data values are not affected.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.548** (printed Appendix I-6), Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005): "Point-of-Service Entry Mode Information" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548)<br>
**ATL105 2026-3, PDF p.419** (printed 13-86): definition of Element 113 Variable Information (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=419)<br>
**ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548)<br>
**Compendium p.92**: Element 113 Variable Information, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=92)<br>
**Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=228)<br><br>
**Detailed report:** [easy-read card 11](<MasterCard_Credit_Defect_Sheet_Easy_Read.md#p11>) · [technical sheet, Defect 16](<MasterCard_Credit_Defect_Demo_Sheet.md#d16>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009729** (BR3_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Variable Information one byte over its documented maximum length → declined"*<br>**Goal:** Variable Information one byte over its documented maximum length (982)<br>**File:** `TD-TC-009729.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5194112665756134`**<br>• **Card Discretionary Block Data** = **`300520194983167`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `1019`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **empty**, Data = `AAAA…A` (983 characters)<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What the checker reports.** The test case cites p.246 for the POS Entry Mode table (Table 005). In ATL105 2026-4, 2026-4 PDF p.246 (printed 12-29) does not contain it; it is on 2026-4 PDF p.555 (printed Appendix I-6). ⚠️<br>• **Actual** = `request → Variable Information Data Segment → Variable Information (source_page), every step` = `null` ⚠️<br>• **Expected** = Change the cited page from 246 to 555. The data values are not affected.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 836](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L836)) → `request -> Variable Information Data Segment -> Variable Information (source_page), every step`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r9"></a>9

</td>
<td align="left" valign="top">

**No TC exists** for these codes<br>Source: `mastercard_credit\test_cases\coverage_report.json` →<br>• `dimension_codes.entry_mode.missing` = `80`, `86`, `95`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(spec values never tested)

</td>
<td align="left" valign="top">

**POS entry modes `80`, `86`, `95` are expected but never used by a positive test case.**<br><br>The generator's own coverage report lists, per dimension, the codes it **expects** for this BR and the codes that appear **in a positive** test:<br>• **POS entry modes** (Appendix J, compendium p.280): expects 12, positive tests use 9; missing: **`80`** = *Chip card capable – unaltered track data read (contact EMV fallback to swiped)*; **`86`** = *Dual interface contactless chip to contact chip*; **`95`** = *ICC read – CVV data unreliable*<br><br>**Effect:** if the host mishandles these values, no positive test of this BR would catch it.<br><br>**Fix:** add at least one happy-path TC per missing code, or record an SME decision that the code is out of scope for this BR.

</td>
<td align="left" valign="top">

**Reference test case:** **TC-008853** (BR3_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Why this one:** it is the BR's first happy path; a test for a missing code would be this message with only that code changed.<br>**File:** `TD-TC-008853.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5158644613167836`**<br>• **Card Discretionary Block Data** = **`311020127370826`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is missing.** no positive TC uses POS entry modes `80`, `86`, `95` (coverage report `in_a_positive` = `01`, `02`, `05`, `07`, `10`, `79`, `82`, `90`, `91`) ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r10"></a>10

</td>
<td align="left" valign="top">

**96 scenarios with no test cases** (no TD files exist)<br>• 28 × `@SUPERMARKET-ATTENDED`<br>• 28 × `@UTILITIES-ATTENDED`<br>• 10 × `@GENERAL_RETAIL-UNATTENDED`<br>• 10 × `@HOSPITALITY-UNATTENDED`<br>• 10 × `@SUPERMARKET-UNATTENDED`<br>• 10 × `@UTILITIES-UNATTENDED`<br>Plus **24 skipped templates** whose leg is not allowed for the context<br>Source: `mastercard_credit\test_cases\coverage_report.json` → `scenarios.without_test_cases`; `skips_by_reason`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(scenarios deferred / skipped)

</td>
<td align="left" valign="top">

**96 of the 196 planned scenarios (49%) produced no test cases.**<br><br>A **scenario** is a combination of card program, transaction, entry mode and merchant context. The generator planned **196** for this BR and built test cases for **100**.<br><br>**Why the others are missing:**<br>• **28 scenarios**: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **28 scenarios**: *"deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **10 scenarios**: *"deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **10 scenarios**: *"deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **10 scenarios**: *"deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **10 scenarios**: *"deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br><br>**Skipped templates** (spec-based exclusions, not gaps):<br>• 17 × *"S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)"*<br>• 7 × *"S-MCC_5542-01: a leg category is not CAT-allowed (p.83)"*<br><br>**Effect:** whole merchant contexts are untested until the SME decides.<br><br>**Fix:** get the SME decision on the deferred contexts, then regenerate.

</td>
<td align="left" valign="top">

**Example scenario (no test data):** **`TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED`**<br><br>**Step 1: Is there a TC?** No. The coverage report lists it under `scenarios.without_test_cases`, so no `TD-TC-…json` file exists.<br><br>**Step 2: Why not?** The coverage report gives the reason: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*.<br><br>**Step 3: Action.** The SME decides on the context → the generator regenerates → TCs and TDs are created.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r11"></a>11

</td>
<td align="left" valign="top">

**All 839 TCs** (rules are only checked inside other tests)<br>Source: `mastercard_credit\test_cases\coverage_report.json` → `rules`:<br>• `linked_request_rules` = **576**<br>• `tested_by_own_test_case` = **0**<br>• `referenced_on_happy_paths` = **576**<br>• `response_check_rules` = **14**

</td>
<td align="left" valign="top">

**Coverage gap**<br>(no dedicated test per spec rule)

</td>
<td align="left" valign="top">

**None of the 576 request rules has its own dedicated test case.**<br><br>The generator linked **576** spec rules to the request messages of this BR. `referenced_on_happy_paths` = 576: they are checked as side conditions inside happy-path tests, and `tested_by_own_test_case` = **0**. This BR has 269 negative / boundary TCs (`negative_share` = 0.321).<br><br>**Effect:** a happy path proves that a correct message is accepted; it does not prove that a wrong one is rejected.<br><br>**Fix:** treat the rule coverage as indirect only, and add focused negative TCs for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry), each breaking **one** rule.

</td>
<td align="left" valign="top">

**Example test case:** **TC-008853** (BR3_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**File:** `TD-TC-008853.json`<br><br>**Step 1: What the TC carries.** **8 `rule_checks`**, for example:<br>• **`LEG-TXN-TYPE`**: Prompt Code positions 1-1 must be in `0` (*Appendix G Transaction Type of the leg (element 78 p.400-401)*); sent `0` ✅<br>• **`LEG-CARD-TYPE`**: Prompt Code positions 2-4 must be in `020` (*Appendix E card type (element 78 p.400-401)*); sent `020` ✅<br>• **`LEG-ENTRY-MODE`**: Table 005 positions 1-2 must be in `05` (*Appendix J PAN Entry Mode (Table 005 positions 1-2, p.638; follow-on 90 → 02)*); sent `05` ✅<br><br>**Step 2: What this proves.** Only that a **correct** value is accepted.<br><br>**Step 3: What is missing.** The coverage report counts `tested_by_own_test_case` = 0: no TC was built to break one of these rules on its own and expect the decline.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r12"></a>12

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-008874 → TD-TC-008874.step1.purchase.json, TD-TC-008874.step2.reversal.json (NEEDS_SME `016f1330`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (298):**<br>TC-008875, TC-008876, TC-008878<br>TC-008880 to TC-008884 (5 TCs)<br>TC-008918 to TC-008920 (3 TCs)<br>TC-008922<br>TC-008924 to TC-008928 (5 TCs)<br>TC-008938, TC-008939<br>TC-008961 to TC-008963 (3 TCs)<br>TC-008965<br>TC-008967 to TC-008971 (5 TCs)<br>TC-008979<br>TC-009001 to TC-009003 (3 TCs)<br>TC-009005<br>TC-009007 to TC-009011 (5 TCs)<br>TC-009040 to TC-009042 (3 TCs)<br>TC-009044<br>TC-009046 to TC-009050 (5 TCs)<br>TC-009079 to TC-009081 (3 TCs)<br>TC-009083<br>TC-009085 to TC-009089 (5 TCs)<br>TC-009098<br>TC-009119 to TC-009121 (3 TCs)<br>TC-009123<br>TC-009125 to TC-009129 (5 TCs)<br>TC-009159 to TC-009161 (3 TCs)<br>TC-009163<br>TC-009165 to TC-009169 (5 TCs)<br>TC-009177, TC-009178<br>TC-009185 to TC-009190 (6 TCs)<br>TC-009199 to TC-009204 (6 TCs)<br>TC-009213, TC-009215, TC-009216, TC-009219<br>TC-009223 to TC-009225 (3 TCs)<br>TC-009237, TC-009239, TC-009240, TC-009243<br>TC-009247 to TC-009249 (3 TCs)<br>TC-009255, TC-009257, TC-009265, TC-009267, TC-009268, TC-009271<br>TC-009273 to TC-009275 (3 TCs)<br>TC-009286, TC-009288, TC-009289, TC-009292<br>TC-009294 to TC-009296 (3 TCs)<br>TC-009307, TC-009309, TC-009310, TC-009313<br>TC-009315 to TC-009317 (3 TCs)<br>TC-009328, TC-009330, TC-009331, TC-009334<br>TC-009336 to TC-009338 (3 TCs)<br>TC-009349, TC-009351, TC-009352, TC-009355<br>TC-009357 to TC-009359 (3 TCs)<br>TC-009370, TC-009372, TC-009373, TC-009376<br>TC-009378 to TC-009380 (3 TCs)<br>TC-009390<br>TC-009392 to TC-009394 (3 TCs)<br>TC-009399 to TC-009407 (9 TCs)<br>TC-009419<br>TC-009421 to TC-009423 (3 TCs)<br>TC-009428 to TC-009435 (8 TCs)<br>TC-009437 to TC-009444 (8 TCs)<br>TC-009446 to TC-009452 (7 TCs)<br>TC-009454 to TC-009462 (9 TCs)<br>TC-009464 to TC-009470 (7 TCs)<br>TC-009472 to TC-009478 (7 TCs)<br>TC-009480 to TC-009486 (7 TCs)<br>TC-009488 to TC-009494 (7 TCs)<br>TC-009496 to TC-009498 (3 TCs)<br>TC-009500 to TC-009502 (3 TCs)<br>TC-009504, TC-009505, TC-009507, TC-009508, TC-009510, TC-009511<br>TC-009513, TC-009514, TC-009516, TC-009517, TC-009519, TC-009520<br>TC-009551, TC-009555, TC-009559, TC-009562, TC-009565, TC-009568<br>TC-009571<br>TC-009587 to TC-009593 (7 TCs)<br>TC-009595, TC-009596, TC-009601, TC-009602, TC-009607, TC-009608<br>TC-009612, TC-009613, TC-009617, TC-009618, TC-009622, TC-009624<br>TC-009627, TC-009631, TC-009634, TC-009636, TC-009639, TC-009643<br>TC-009645, TC-009647, TC-009650, TC-009652, TC-009655, TC-009657<br>TC-009660, TC-009662, TC-009665, TC-009667, TC-009670, TC-009672<br>TC-009675, TC-009677, TC-009681, TC-009682, TC-009687, TC-009688<br>TC-009692, TC-009693, TC-009696, TC-009697, TC-009700, TC-009701<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`C-04`

</td>
<td align="left" valign="top">

**The test case accepts several response codes or leaves the expected code open.**<br><br>The definition accepts more than one Response Code (or none) for a step. Without a verified single code the test cannot fail for the right reason; the code must come from BUYPASS or a reference run.<br><br>**Action:** An operation-specific Response Code oracle<br><br>
**Recorded reviews:** `016f1330`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 14](<MasterCard_Credit_Defect_Demo_Sheet.md#d14>) · [easy-read card 7](<MasterCard_Credit_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-008874** (BR3_TS1_TC25)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-008874.step1.purchase.json`, `TD-TC-008874.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Expected Response Code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-008874.step1.purchase.json, TD-TC-008874.step2.reversal.json. ⚠️<br><br>**Step 4: Action.** An operation-specific Response Code oracle

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r13"></a>13

</td>
<td align="left" valign="top">

**1 reviewed TC** (4 results)<br>TC-008893 → TD-TC-008893.json (NEEDS_SME `94f3fe0f`, NEEDS_SME `8e5b4cdd`, NEEDS_SME `946b74f7`, NEEDS_SME `8bd8776d`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Response tables that depend on a request flag cannot be checked from the request alone.**<br><br>These v2026-5 rules describe tables the host returns (K-034, K-038, K-039, K-044, K-045, K-046, K-047) only when the request sets the matching Table 049 sub-table. The opened requests were checked for the flag, but no captured host response is delivered, so the returned table's presence, value and length cannot be certified from the test data.<br><br>**Action:** Check each returned table against its request flag once a captured host response is available<br><br>**Specification check:**<br>
**ADDINFO-RULE-046** (compendium p.264) [AI review]: "I-049/18 = 0/1 or absent → not returned" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=264>)<br>
**ADDINFO-RULE-051** (compendium p.264) [AI review]: "MasterCard/Maestro + I-049/22 = Y → Table 038 Transaction Link ID (ans, 22, special characters allowed); otherwise absent" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=264>)<br>
**ADDINFO-RULE-058** (compendium p.265) [AI review]: "Table 039 returned only when request had I-049/26" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=265>)<br>
**ADDINFO-RULE-061** (compendium p.265) [AI review]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=265>)<br><br>
**Recorded reviews:** `94f3fe0f` · `8e5b4cdd` · `946b74f7` · `8bd8776d`; **NEEDS_SME** 4; confidence `medium` 4<br>**Detailed report:** [technical sheet, AI review](<MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-008893** (BR3_TS1_TC44)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved"*<br>**Goal:** Response / oracle check: Purchase/Capture sending Merchant Supplementary Data → Merchant Advice Code returned<br>**File:** `TD-TC-008893.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Request I-049/18; response K-034`<br><br>**Step 2: What the test data sends / setup.** `I-049=071Y; gating sub-table 18 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-008893.json and its sidecar. The request lacks Table 049 sub-table 18, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Check a returned Table 034 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r14"></a>14

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-009723 → TD-TC-009723.json (NEEDS_SME `47dfe73e`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (3):**<br>TC-009724 → TD-TC-009724.json<br>TC-009730 → TD-TC-009730.json<br>TC-009731 → TD-TC-009731.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`D-13`

</td>
<td align="left" valign="top">

**Chip-read requests carry only a 4-digit expiry, and the compendium does not define chip card data.**<br><br>The requests are chip, contactless or partial-track reads whose card data is only 4 digits. The basis rules describe Track 2 parsing of a swipe and the keyed expiry, so no chip card-data layout is invented.<br><br>**Action:** Resolve the card-data layout against the actual source card data<br><br>**Specification check:**<br>
**ELEM-A-RULE-010** (compendium p.79) [AI review]: "Track 2 swipe → data between sentinels split at =" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=79>)<br><br>
**Recorded reviews:** `47dfe73e`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 2](<MasterCard_Credit_Defect_Demo_Sheet.md#d2>) · [easy-read card 5](<MasterCard_Credit_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009723** (BR3_TS175_TC1)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only Required field Prompt Code omitted → declined"*<br>**Goal:** Required field Prompt Code omitted<br>**File:** `TD-TC-009723.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Step 1 Segment 100 -> CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `1030; Table 005=021` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-009723.json (line 12) and the sidecar. The request uses partial magnetic-stripe entry mode 02. The basis rules describe Track 2 parsing of a swipe and the keyed expiry; they do not directly define this card-data content, so no layout is invented. ⚠️<br><br>**Step 4: Action.** Resolve the card-data layout against the actual source card data

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r15"></a>15

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-008873 → TD-TC-008873.json (NEEDS_SME `10fcb85a`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The Incremental Authorization transaction number is still a client / simulator value.**<br><br>Table 082 carries an awaited client value. A single original request with a provisional value cannot show that the number is unique per terminal or that it is repeated on every follow-on of the series.<br><br>**Action:** Unique TTN per open original IA; retained across its series<br><br>**Specification check:**<br>
**VARINFO-RULE-196** (compendium p.263) [AI review]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=263>)<br><br>
**Recorded reviews:** `10fcb85a`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-008873** (BR3_TS1_TC24)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-008873.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 111 -> Table 082`<br><br>**Step 2: What the test data sends / setup.** `0318; awaiting_client_value` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-008873.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. ⚠️<br><br>**Step 4: Action.** Unique TTN per open original IA; retained across its series

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r16"></a>16

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-009135 → TD-TC-009135.json (NEEDS_SME `201442c8`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (94):**<br>TC-009098, TC-009099<br>TC-009101 to TC-009103 (3 TCs)<br>TC-009105 to TC-009108 (4 TCs)<br>TC-009112 to TC-009132 (21 TCs)<br>TC-009134<br>TC-009136 to TC-009138 (3 TCs)<br>TC-009193 to TC-009206 (14 TCs)<br>TC-009343 to TC-009363 (21 TCs)<br>TC-009414 to TC-009427 (14 TCs)<br>TC-009480 to TC-009487 (8 TCs)<br>TC-009516 to TC-009518 (3 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-01`

</td>
<td align="left" valign="top">

**The expiry format for stored credentials (entry mode 10) is not stated in ATL105.**<br><br>The requests use stored-credential entry mode 10. The only expiry-format rule read (MMYY) is for manually keyed cards and cannot decide the stored-credential layout.<br><br>**Action:** Clarify the expiry format for stored credentials<br><br>**Specification check:**<br>
**ELEM-A-RULE-036** (compendium p.80) [AI review]: "Manually keyed card → expiration date MMYY in No. 12" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=80>)<br><br>
**Recorded reviews:** `201442c8`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 13](<MasterCard_Credit_Defect_Demo_Sheet.md#d13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009135** (BR3_TS7_TC32)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved"*<br>**Goal:** Response / oracle check: Purchase/Capture sending Merchant Supplementary Data → Merchant Advice Code returned<br>**File:** `TD-TC-009135.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 100 -> CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0929` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-009135.json. The opened request uses stored-credential entry mode 10, not manual entry. The cited MMYY rule is conditional on manually keyed cards and cannot decide the stored-credential layout. ⚠️<br><br>**Step 4: Action.** Clarify the expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r17"></a>17

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-009226 → TD-TC-009226.step1.auth-only.json, TD-TC-009226.step2.completion.json, TD-TC-009226.step3.totals.json (NEEDS_SME `0911cc23`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (9):**<br>TC-009250 → TD-TC-009250.step1.auth-only.json, TD-TC-009250.step2.completion.json, TD-TC-009250.step3.totals.json<br>TC-009276 → TD-TC-009276.step1.auth-only.json, TD-TC-009276.step2.completion.json, TD-TC-009276.step3.totals.json<br>TC-009297 → TD-TC-009297.step1.auth-only.json, TD-TC-009297.step2.completion.json, TD-TC-009297.step3.totals.json<br>TC-009318 → TD-TC-009318.step1.auth-only.json, TD-TC-009318.step2.completion.json, TD-TC-009318.step3.totals.json<br>TC-009339 → TD-TC-009339.step1.auth-only.json, TD-TC-009339.step2.completion.json, TD-TC-009339.step3.totals.json<br>TC-009360 → TD-TC-009360.step1.auth-only.json, TD-TC-009360.step2.completion.json, TD-TC-009360.step3.totals.json<br>TC-009381 → TD-TC-009381.step1.auth-only.json, TD-TC-009381.step2.completion.json, TD-TC-009381.step3.totals.json<br>TC-009395 → TD-TC-009395.step1.moto-auth-only.json, TD-TC-009395.step2.completion.json, TD-TC-009395.step3.totals.json<br>TC-009424 → TD-TC-009424.step1.moto-auth-only.json, TD-TC-009424.step2.completion.json, TD-TC-009424.step3.totals.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-02`

</td>
<td align="left" valign="top">

**The AO bucket after an Authorization Only flow is not settled.**<br><br>The grand total excludes the AO category, but the rules read do not settle a separate AO bucket after the flow; the arithmetic finding of the same flow is reviewed separately.<br><br>**Action:** Clarify the AO bucket treatment after the flow<br><br>**Specification check:**<br>
**CODE-RULE-053** (compendium p.292) [AI review]: "Grand total excludes AO, SV1, SV3, SV4, HD" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=292>)<br><br>
**Recorded reviews:** `0911cc23`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 12](<MasterCard_Credit_Defect_Demo_Sheet.md#d12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009226** (BR3_TS11_TC23)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-009226.step1.auth-only.json`, `TD-TC-009226.step2.completion.json`, `TD-TC-009226.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Segment 105 -> AO bucket`<br><br>**Step 2: What the test data sends / setup.** `CC  ` ⚠️<br><br>**Step 3: Conclusion.** Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-009226.step1.auth-only.json, TD-TC-009226.step2.completion.json, TD-TC-009226.step3.totals.json. ⚠️<br><br>**Step 4: Action.** Clarify the AO bucket treatment after the flow

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r18"></a>18

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-009388 → TD-TC-009388.step1.moto-auth-only.json, TD-TC-009388.step2.completion.json (NEEDS_SME `0d0a3446`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (9):**<br>TC-009389 → TD-TC-009389.step1.moto-auth-only.json, TD-TC-009389.step2.completion.json<br>TC-009391 → TD-TC-009391.step1.moto-auth-only.json, TD-TC-009391.step2.completion.json<br>TC-009395 → TD-TC-009395.step1.moto-auth-only.json, TD-TC-009395.step2.completion.json, TD-TC-009395.step3.totals.json<br>TC-009397 → TD-TC-009397.step1.moto-auth-only.json, TD-TC-009397.step2.completion.json<br>TC-009417 → TD-TC-009417.step1.moto-auth-only.json, TD-TC-009417.step2.completion.json<br>TC-009418 → TD-TC-009418.step1.moto-auth-only.json, TD-TC-009418.step2.completion.json<br>TC-009420 → TD-TC-009420.step1.moto-auth-only.json, TD-TC-009420.step2.completion.json<br>TC-009424 → TD-TC-009424.step1.moto-auth-only.json, TD-TC-009424.step2.completion.json, TD-TC-009424.step3.totals.json<br>TC-009426 → TD-TC-009426.step1.moto-auth-only.json, TD-TC-009426.step2.completion.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-05`

</td>
<td align="left" valign="top">

**The Mail/Phone completion transaction type needs BUYPASS confirmation.**<br><br>The completion of a Mail/Phone Authorization Only is sent with Transaction Type 6; no rule read decides the completion code, so no other code is substituted.<br><br>**Action:** BUYPASS-confirmed Mail/Phone completion Transaction Type<br><br>
**Recorded reviews:** `0d0a3446`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 7](<MasterCard_Credit_Defect_Demo_Sheet.md#d7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009388** (BR3_TS19_TC4)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Authorization Only → Mail/Phone Purchase with Sequence Number not matching the original → declined<br>**File:** `TD-TC-009388.step1.moto-auth-only.json`, `TD-TC-009388.step2.completion.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 -> PromptCode`<br><br>**Step 2: What the test data sends / setup.** `6020` ⚠️<br><br>**Step 3: Conclusion.** Opened both Mail/Phone requests and sidecars. The completion step sends Transaction Type 6; the worklist names the completion-code choice as unresolved and no compendium rule read here decides it, so no other code is substituted. Files opened: TD-TC-009388.step1.moto-auth-only.json, TD-TC-009388.step2.completion.json. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed Mail/Phone completion Transaction Type

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r19"></a>19

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-009226 → TD-TC-009226.step1.auth-only.json, TD-TC-009226.step2.completion.json, TD-TC-009226.step3.totals.json (NEEDS_SME `774c858a`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (33):**<br>TC-009211, TC-009212<br>TC-009214 to TC-009218 (5 TCs)<br>TC-009221, TC-009222, TC-009229, TC-009235, TC-009236<br>TC-009238 to TC-009242 (5 TCs)<br>TC-009245, TC-009246, TC-009250, TC-009253<br>TC-009623 to TC-009626 (4 TCs)<br>TC-009629, TC-009630<br>TC-009635 to TC-009638 (4 TCs)<br>TC-009641, TC-009642<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-05`

</td>
<td align="left" valign="top">

**Chip data on an EMV completion: the requirement is to be confirmed.**<br><br>The completion of an EMV authorization carries no chip-data segment; no compendium rule read decides this completion-specific requirement.<br><br>**Action:** BUYPASS-confirmed chip-data requirements for this EMV completion<br><br>
**Recorded reviews:** `774c858a`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 10](<MasterCard_Credit_Defect_Demo_Sheet.md#d10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009226** (BR3_TS11_TC23)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-009226.step1.auth-only.json`, `TD-TC-009226.step2.completion.json`, `TD-TC-009226.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Step 2 -> Segment 130`<br><br>**Step 2: What the test data sends / setup.** `(absent)` ⚠️<br><br>**Step 3: Conclusion.** Opened the original EMV request, the completion and their sidecars. The completion carries no chip-data segment; the worklist supplies no compendium basis that decides this completion-specific requirement. Files opened: TD-TC-009226.step1.auth-only.json, TD-TC-009226.step2.completion.json, TD-TC-009226.step3.totals.json. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed chip-data requirements for this EMV completion

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r20"></a>20

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-009434 → TD-TC-009434.step1.return.json, TD-TC-009434.step2.totals.json (NEEDS_SME `cb7c2825`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (7):**<br>TC-009443 → TD-TC-009443.step1.return.json, TD-TC-009443.step2.totals.json<br>TC-009452 → TD-TC-009452.step1.return.json, TD-TC-009452.step2.totals.json<br>TC-009462 → TD-TC-009462.step1.return.json, TD-TC-009462.step2.totals.json<br>TC-009470 → TD-TC-009470.step1.return.json, TD-TC-009470.step2.totals.json<br>TC-009478 → TD-TC-009478.step1.return.json, TD-TC-009478.step2.totals.json<br>TC-009486 → TD-TC-009486.step1.return.json, TD-TC-009486.step2.totals.json<br>TC-009494 → TD-TC-009494.step1.return.json, TD-TC-009494.step2.totals.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-06`

</td>
<td align="left" valign="top">

**ATL105 does not define the sign of a negative totals amount after a return.**<br><br>A Merchandise Return reduces the dollar total; no signed representation of a negative amount is defined and the sidecars await the device totals.<br><br>**Action:** BUYPASS-confirmed encoding of a negative amount after the return<br><br>**Specification check:**<br>
**CODE-RULE-052** (compendium p.292) [AI review]: "Merchandise Return +count/−amount" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=292>)<br><br>
**Recorded reviews:** `cb7c2825`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 15](<MasterCard_Credit_Defect_Demo_Sheet.md#d15>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009434** (BR3_TS21_TC8)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-009434.step1.return.json`, `TD-TC-009434.step2.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Segment 105 -> totals`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-009434.step1.return.json, TD-TC-009434.step2.totals.json. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed encoding of a negative amount after the return

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r21"></a>21

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-009723 → TD-TC-009723.json (NEEDS_SME `0a0f023e`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`D-09`

</td>
<td align="left" valign="top">

**A magnetic-stripe negative test uses the partial-track entry mode.**<br><br>Appendix J lists 02 as magnetic stripe with partial track data and 90 as full track; the evidence does not establish that the test needs full track data, so this is not confidently a second violation.<br><br>**Action:** Resolve whether this scenario requires full rather than partial track data<br><br>**Specification check:**<br>
**VARINFO-RULE-013** (compendium p.257) [AI review]: "Table 005 POS Entry Mode populated, 3 digits (Appendix J)" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=257>)<br><br>
**Recorded reviews:** `0a0f023e`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 1](<MasterCard_Credit_Defect_Demo_Sheet.md#d1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009723** (BR3_TS175_TC1)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only Required field Prompt Code omitted → declined"*<br>**Goal:** Required field Prompt Code omitted<br>**File:** `TD-TC-009723.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 111 -> Table 005`<br><br>**Step 2: What the test data sends / setup.** `021` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-009723.json. The negative objective is 'Required field Prompt Code omitted'. Appendix J lists 02 as magnetic stripe with partial track data and 90 as full track; the finding assumes a magnetic-stripe test always means 90, which the evidence does not establish, so this is not confidently a second violation. ⚠️<br><br>**Step 4: Action.** Resolve whether this scenario requires full rather than partial track data

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r22"></a>22

</td>
<td align="left" valign="top">

**42 TCs** (validator rule `PARTIAL_APPROVAL_PRECONDITION`)<br>TC-008876, TC-008877, TC-008920, TC-008921, TC-008963, TC-008964<br>TC-009003, TC-009004, TC-009042, TC-009043, TC-009081, TC-009082<br>TC-009121, TC-009122, TC-009161, TC-009162, TC-009219, TC-009220<br>TC-009243, TC-009244, TC-009271, TC-009272, TC-009292, TC-009293<br>TC-009313, TC-009314, TC-009334, TC-009335, TC-009355, TC-009356<br>TC-009376, TC-009377, TC-009627, TC-009628, TC-009639, TC-009640<br>TC-009655, TC-009656, TC-009665, TC-009666, TC-009675, TC-009676<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME confirmation**<br>(Other points to confirm)<br>`S-05`

</td>
<td align="left" valign="top">

**A partial approval needs a client test card with a balance below the amount.**<br><br>**What the validator reports:**<br>• Step 1 needs a partial-approval test card: Step 1 expects Response Code F (partial approval). BUYPASS returns F only when Partial Approval Indicator 1 is sent and the network approves less than the $15.00 requested, so the test needs a card whose available balance is below $15.00.<br><br>**How to check:** See finding text.<br><br>**Action:**<br>• Client to supply a partial-approval test card or simulator trigger (the test case is already 'needs_client_input').<br><br>
**Detailed report:** [technical sheet, Defect 10](<MasterCard_Credit_Defect_Demo_Sheet.md#d10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-008876** (BR3_TS1_TC27)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved"*<br>**Goal:** Valid flow: Purchase/Capture partially approved → Purchase Reversal for the approved amount<br>**File:** `TD-TC-008876.step1.purchase.json`, `TD-TC-008876.step2.void.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-008876.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`083`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5108116058904727`**<br>• **Card Discretionary Block Data** = **`300520108635138`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-008876.step2.void.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`077`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `020`<br>• **Account Number** = **`5108116058904727`**<br>• **Card Discretionary Block Data** = **`3005`**<br>• **Nonfuel Amount** = **`750`**<br>• **Approval Number** = **`Z8SPSX`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** Step 1 needs a partial-approval test card ⚠️<br>• **Where** = `test case step 1 expected Response Code`<br>• **Actual** = `F` ⚠️<br>• **Expected** = Client to supply a partial-approval test card or simulator trigger (the test case is already 'needs_client_input').<br><br>**Why:** Step 1 expects Response Code F (partial approval). BUYPASS returns F only when Partial Approval Indicator 1 is sent and the network approves less than the $15.00 requested, so the test needs a card whose available balance is below $15.00.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r23"></a>23

</td>
<td align="left" valign="top">

**838 TCs** (validator rule `TERMINAL_PLACEHOLDER`)<br>TC-008853 to TC-008940 (88 TCs)<br>TC-008942 to TC-008944 (3 TCs)<br>TC-008946 to TC-008949 (4 TCs)<br>TC-008953 to TC-008957 (5 TCs)<br>TC-008959 to TC-008980 (22 TCs)<br>TC-008982 to TC-008984 (3 TCs)<br>TC-008986 to TC-008989 (4 TCs)<br>TC-008993 to TC-008997 (5 TCs)<br>TC-008999 to TC-009019 (21 TCs)<br>TC-009021 to TC-009023 (3 TCs)<br>TC-009025 to TC-009028 (4 TCs)<br>TC-009032 to TC-009036 (5 TCs)<br>TC-009038<br>TC-009040 to TC-009057 (18 TCs)<br>TC-009059<br>TC-009061 to TC-009063 (3 TCs)<br>TC-009065 to TC-009068 (4 TCs)<br>TC-009072 to TC-009076 (5 TCs)<br>TC-009078 to TC-009096 (19 TCs)<br>TC-009098, TC-009099<br>TC-009101 to TC-009103 (3 TCs)<br>TC-009105 to TC-009108 (4 TCs)<br>TC-009112 to TC-009132 (21 TCs)<br>TC-009134 to TC-009139 (6 TCs)<br>TC-009141 to TC-009143 (3 TCs)<br>TC-009145 to TC-009148 (4 TCs)<br>TC-009152 to TC-009156 (5 TCs)<br>TC-009158 to TC-009718 (561 TCs)<br>TC-009720<br>TC-009722 to TC-009724 (3 TCs)<br>TC-009726 to TC-009732 (7 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Terminal Identifier is a generated placeholder)<br>`I-01`

</td>
<td align="left" valign="top">

**The Terminal Identifier is a generated placeholder, yet the test cases are marked ready.**<br><br>**What the validator reports:**<br>• The Terminal Identifier is a placeholder: The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.<br><br>**BA explanation:** *"Every request uses a made-up terminal. BUYPASS only accepts terminals it has set up, so these tests cannot run until the real Terminal ID is supplied - and they should not be 'ready' until then."*<br><br>**Expected:** Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.<br><br>**How to check:** merchant_provenance = placeholder; flags MERCHANT_PLACEHOLDER.<br><br>**Action:**<br>• Client / BUYPASS supply the real Terminal Identifier of the merchant's terminal; every step uses it and the Segment 100 length is recalculated.<br>• A test case with a placeholder terminal has a status other than 'ready'.<br>• A regression check flags 'ready' test cases whose merchant is a placeholder.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "The Terminal Identifier must be assigned by and set up at BUYPASS." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code)." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br><br>
**Detailed report:** [technical sheet, Defect 4](<MasterCard_Credit_Defect_Demo_Sheet.md#d4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-008853** (BR3_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-008853.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5158644613167836`**<br>• **Card Discretionary Block Data** = **`311020127370826`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`** ⚠️<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is awaited.** The Terminal Identifier is a placeholder ⚠️<br>• **Where** = `Standard Message Data Segment -> TerminalIdentifier (every step)`<br>• **Actual** = `JX41894821001` ⚠️<br>• **Expected** = Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location.<br><br>**Why:** The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r24"></a>24

</td>
<td align="left" valign="top">

**243 TCs** (validator rules: `EMV_CA_CHECKSUM_SAMPLE` 243, `EMV_PLACEHOLDER_CRYPTO` 243, `EMV_CONTACTLESS_TEMPLATE` 118)<br>TC-008853 to TC-008937 (85 TCs)<br>TC-009207 to TC-009254 (48 TCs)<br>TC-009428 to TC-009445 (18 TCs)<br>TC-009496 to TC-009503 (8 TCs)<br>TC-009522 to TC-009525 (4 TCs)<br>TC-009536 to TC-009539 (4 TCs)<br>TC-009550 to TC-009557 (8 TCs)<br>TC-009573 to TC-009576 (4 TCs)<br>TC-009587, TC-009588<br>TC-009594 to TC-009605 (12 TCs)<br>TC-009621 to TC-009644 (24 TCs)<br>TC-009679 to TC-009690 (12 TCs)<br>TC-009703, TC-009704, TC-009710, TC-009711, TC-009718, TC-009720<br>TC-009722, TC-009724, TC-009726<br>TC-009728 to TC-009732 (5 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(EMV chip data is generated, not from a card / simulator)<br>`I-04`

</td>
<td align="left" valign="top">

**EMV chip data is generated, not captured from a card or simulator.**<br><br>**What the validator reports:**<br>• The CA Public Key File Checksum is a sample value: The format is right (25 digits), but the value must be the checksum received in the device's last CA Public Key File Load; the test case marks it as a configured test-data value.<br>• Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders: ATL105 requires the exact values from the card-to-terminal interface; generated values cannot be authenticated by the issuer.<br>• Contactless chip data reuses the contact tag set: The contactless request carries the same tags as the contact requests and no contactless-specific tag (9F6E, 9F6D, 9F7C, 9F66). ATL105 Appendix R lists an example only, so this cannot be decided from the spec.<br><br>**BA explanation:** *"Cryptogram, counters and terminal results in the chip data are generated values. The issuer cannot validate them, so the test needs chip data from the client's test card or simulator."*<br><br>**Expected:** Confirm the checksum of the host's current CA Public Key file before execution. Produce the chip data with a card simulator / HSM before execution.<br><br>**How to check:** See the EMV finding text in the guide / sheet.<br><br>**Action:**<br>• Element 190 comes from the client's test card or simulator; the CA Public Key checksum comes from the current key load.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.470** (printed 13-137), Element 187 CA Public Key File Checksum (Chapter 13): "Once received, the checksum must be used for all subsequent EMV transaction requests from this device." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=470>)<br>
**ATL105 2026-3, PDF p.471** (printed 13-138), Element 190 EMV Chip Data (Chapter 13): "All data elements must contain the exact values that were present on the card to terminal interface." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=471>)<br>
**ATL105 2026-3, PDF p.690** (printed Appendix R-1), Appendix R. EMV Chip Data Example: "The below table does not contain complete list of tags." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=690>)<br><br>
**Detailed report:** [technical sheet, Defect 8](<MasterCard_Credit_Defect_Demo_Sheet.md#d8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-008853** (BR3_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-008853.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5158644613167836`**<br>• **Card Discretionary Block Data** = **`311020127370826`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.** ⚠️<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is awaited.** The CA Public Key File Checksum is a sample value ⚠️<br>• **Where** = `EMV Request Data Segment -> CAPublicKeyFileChecksum (every EMV request)`<br>• **Actual** = `2012091700000100000102171` ⚠️<br>• **Expected** = Confirm the checksum of the host's current CA Public Key file before execution.<br><br>**Why:** The format is right (25 digits), but the value must be the checksum received in the device's last CA Public Key File Load; the test case marks it as a configured test-data value.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r25"></a>25

</td>
<td align="left" valign="top">

**74 TCs** (validator rule `TOTALS_VERSION_PLACEHOLDER`)<br>TC-008884, TC-008885, TC-008928, TC-008929, TC-008971, TC-008972<br>TC-009011, TC-009012, TC-009050, TC-009051, TC-009089, TC-009090<br>TC-009129, TC-009130, TC-009169, TC-009170, TC-009190, TC-009191<br>TC-009204, TC-009205<br>TC-009225 to TC-009227 (3 TCs)<br>TC-009249 to TC-009251 (3 TCs)<br>TC-009275 to TC-009277 (3 TCs)<br>TC-009296 to TC-009298 (3 TCs)<br>TC-009317 to TC-009319 (3 TCs)<br>TC-009338 to TC-009340 (3 TCs)<br>TC-009359 to TC-009361 (3 TCs)<br>TC-009380 to TC-009382 (3 TCs)<br>TC-009394 to TC-009396 (3 TCs)<br>TC-009423 to TC-009425 (3 TCs)<br>TC-009433, TC-009434, TC-009442, TC-009443, TC-009451, TC-009452<br>TC-009461, TC-009462, TC-009469, TC-009470, TC-009477, TC-009478<br>TC-009485, TC-009486, TC-009493, TC-009494, TC-009497, TC-009501<br>TC-009505, TC-009508, TC-009511, TC-009514, TC-009517, TC-009520<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Totals Request device versions are generated placeholders)<br>`I-05`

</td>
<td align="left" valign="top">

**Totals Request device versions are generated placeholders.**<br><br>**What the validator reports:**<br>• The device version fields of the Totals Request are generated values: ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.<br><br>**Expected:** Use the versions of the certified device that runs the test.<br><br>**How to check:** Hardware/Software/Firmware Version hold random strings.<br><br>**Action:**<br>• Client to supply the versions of the certified device.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.379** (printed 13-46), Element 43 Hardware Version (Chapter 13): "Fixed length of four or eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=379>)<br>
**ATL105 2026-3, PDF p.407** (printed 13-74), Element 96 Software Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=407>)<br>
**ATL105 2026-3, PDF p.377** (printed 13-44), Element 39 Firmware Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=377>)<br><br>
**Detailed report:** [technical sheet, Defect 11](<MasterCard_Credit_Defect_Demo_Sheet.md#d11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-008884** (BR3_TS1_TC35)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-008884.step1.purchase.json`, `TD-TC-008884.step2.reversal.json`, `TD-TC-008884.step3.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-008884.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`083`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5100885232408601`**<br>• **Card Discretionary Block Data** = **`270120137394914`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-008884.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `020`<br>• **Account Number** = **`5100885232408601`**<br>• **Card Discretionary Block Data** = **`2701`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`UFWS5Y`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-008884.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`084`** ⚠️<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br><br>**What is awaited.** The device version fields of the Totals Request are generated values ⚠️<br>• **Where** = `TD-TC-008884.step3.totals.json -> Totals Data Segment`<br>• **Actual** = `3W92CYI0, PWPVVWSL, BF8NGGH9` ⚠️<br>• **Expected** = Use the versions of the certified device that runs the test.<br><br>**Why:** ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r26"></a>26

</td>
<td align="left" valign="top">

**102 TCs** (validator rule `KB_DECLARED_STAND_IN`)<br>Reviewed by the AI: TC-008892 (CONFIRMED `a639a901`), TC-008886 (CONFIRMED `aae0dec4`)<br>TC-008886, TC-008892, TC-008916, TC-008934, TC-008973, TC-008976<br>TC-009013, TC-009016, TC-009052, TC-009055, TC-009091, TC-009094<br>TC-009134, TC-009171, TC-009174, TC-009192, TC-009206, TC-009229<br>TC-009230, TC-009253, TC-009254, TC-009278, TC-009279, TC-009299<br>TC-009300, TC-009320, TC-009321, TC-009341, TC-009342, TC-009362<br>TC-009363, TC-009383, TC-009384<br>TC-009397 to TC-009407 (11 TCs)<br>TC-009426, TC-009427, TC-009436, TC-009445, TC-009453, TC-009463<br>TC-009471, TC-009479, TC-009487, TC-009495, TC-009499, TC-009503<br>TC-009506, TC-009509, TC-009512, TC-009515, TC-009518, TC-009521<br>TC-009523, TC-009525, TC-009527, TC-009529, TC-009531, TC-009533<br>TC-009535, TC-009537, TC-009539, TC-009541, TC-009543, TC-009545<br>TC-009547, TC-009549, TC-009553, TC-009557, TC-009560, TC-009563<br>TC-009566, TC-009569, TC-009572, TC-009574, TC-009576, TC-009578<br>TC-009580, TC-009582, TC-009584, TC-009586, TC-009599, TC-009605<br>TC-009610, TC-009615, TC-009620, TC-009632, TC-009644, TC-009658<br>TC-009668, TC-009678, TC-009723, TC-009724<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value))<br>`I-12`

</td>
<td align="left" valign="top">

**Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value).**<br><br>**What the validator reports:**<br>• Declared stand-in (awaiting_client_value): Account Number: Declared stand-in: test_data_meta/TD-TC-008892.meta.json lists AccountNumber = '5117992295665209' as awaiting_client_value (replaced by client outcome test card (config/test_data/issuer_outcome_profiles.json)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5117992295665209'.<br><br>**Why it matters:** Declared stand-in: test_data_meta/TD-TC-009723.meta.json lists AccountNumber = '5187745894117864' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5187745894117864'.<br><br>**Expected:** Client to supply the value; recalculate the segment length when it is filled in.<br><br>**How to check:** Open the step's test_data_meta/&lt;file&gt;.meta.json: valueSubstitutions lists the field with kind awaiting_client_value; the test case lists it in awaiting_inputs.<br><br>**Action:**<br>• Client to supply the value; recalculate the segment length when it is filled in.<br><br>**AI review:** **CONFIRMED** for TC-008892 (`a639a901`): Opened TD-TC-008892.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.; **CONFIRMED** for TC-008886 (`aae0dec4`): Opened TD-TC-008886.json (line 16) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.<br><br>
**Detailed report:** [technical sheet, Defect 9](<MasterCard_Credit_Defect_Demo_Sheet.md#d9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-008892** (BR3_TS1_TC43)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** Response / oracle check: Purchase/Capture → declined (issuer decline)<br>**File:** `TD-TC-008892.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5117992295665209`** ⚠️<br>• **Card Discretionary Block Data** = **`300420134400200`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is awaited.** Declared stand-in (awaiting_client_value): Account Number ⚠️<br>• **Where** = `TD-TC-008892.json -> Standard Message Data Segment -> AccountNumber`<br>• **Actual** = `5117992295665209` ⚠️<br>• **Expected** = Client to supply the value; recalculate the segment length when it is filled in.<br><br>**Why:** Declared stand-in: test_data_meta/TD-TC-008892.meta.json lists AccountNumber = '5117992295665209' as awaiting_client_value (replaced by client outcome test card (config/test_data/issuer_outcome_profiles.json)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5117992295665209'.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r27"></a>27

</td>
<td align="left" valign="top">

**All 839 TCs** by status (`status` field in `test_cases.jsonl`):<br>• **`pending_sme`**: **134**<br>• **`needs_client_input`**: **618**<br>• **`requires_review`**: **84**<br>• **`blocked_verification`**: **2** (TC-008960, TC-009000)<br>• **`ready`**: **1** (TC-009719)<br><br>Scenario mapping (`requirements_scenarios\business_scenarios.json`): `valid` 155, `unconfirmed` 34, `spec_implied` 7; open SME questions: 9<br><br>Validator result: BLOCKED 804 · FAIL 34 · REVIEW 1

</td>
<td align="left" valign="top">

**Execution readiness blocker**

</td>
<td align="left" valign="top">

**Only 1 of 839 test cases is marked ready to run.**<br><br>The generator gives every TC a **status**:<br>• **`pending_sme`** (134): the TC's scenario is not confirmed (`scenario_status` = `unconfirmed` on 134 TCs, `requires_sme` = true on 134). The generator's mapping of this BR's dimension pairs waits for an SME answer: `open_pair_questions.json` lists **9** questions (`txn_category-entry_mode` 8, `program-entry_mode` 1).<br>• **`needs_client_input`** (618): waiting for client values (rows 23-26).<br>• **`requires_review`** (84): a reviewer must check the TC before it runs.<br>• **`blocked_verification`** (2): the generator's own verification failed, e.g. TC-008960: *"FORMAT_INVALID: 1 sent value(s) outside their element's character type / length (TC-008960 Card Discretionary Block Data='TEST/CARDHOLDER^30051013' (AN, max 51))"*.<br>• **`ready`** (1): TC-009719.<br><br>**Client inputs named in the TCs** (`awaiting_inputs`, TCs that name them):<br>• Terminal Identifier registered with BUYPASS (the merchant is a placeholder): 639<br>• Segment 114 client capability: Does the merchant send SKU data?: 199<br>• Segment 153 client capability: Is the merchant entitled to First Data provisioned Network Tokens?: 199<br>• Segment 104 client capability: Purchase-card (commercial) test card and the merchant's purchase-card data (Purchase Code, tax/freight/duty, ship-to).: 133<br>• Segment 108 client capability: Loyalty program data (loyalty card / unit of work) for loyalty-with-payment tests.: 133<br>• Segment 123 SME decision: SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized' (MasterCard Token / DSRP / Visa TAVV), making Segment 123 re…: 95<br><br>**Effect:** the run set is generated and validated, but almost none of it can be executed yet.<br><br>**Action:** the SME answers the open mapping questions (unblocks the `pending_sme` TCs), the client supplies the awaited values (rows 23-26), and the generator rechecks the blocked TCs.

</td>
<td align="left" valign="top">

**Test case:** **TC-009719** (BR3_TS29_TC1), the BR's only `ready` TC<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry required Standard Message Data Segment omitted → declined"*<br>**Goal:** required segment 100 Standard Message Data Segment omitted<br>**File:** `TD-TC-009719.json`, status `ready`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 3: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Why it is ready.**<br>• `status` = `ready` ✅ - the only status that can run as delivered<br>• Test type: `Single rule broken`, polarity `Negative`; `scenario_status` = `valid`<br>• `awaiting_inputs`: none - no client value to wait for ✅<br>• Contrast: the BR's first happy path TC-008853 is `needs_client_input`, awaiting *"Terminal Identifier of merchant M01 registered with the host (merchants.json terminal_id); JX41894821001 is a same-layout generated value"* ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r28"></a>28

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-009227 → TD-TC-009227.step1.auth-only.json, TD-TC-009227.step2.totals.json (REJECTED `fc8ba37f`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (9):**<br>TC-009251 → TD-TC-009251.step1.auth-only.json, TD-TC-009251.step2.totals.json<br>TC-009277 → TD-TC-009277.step1.auth-only.json, TD-TC-009277.step2.totals.json<br>TC-009298 → TD-TC-009298.step1.auth-only.json, TD-TC-009298.step2.totals.json<br>TC-009319 → TD-TC-009319.step1.auth-only.json, TD-TC-009319.step2.totals.json<br>TC-009340 → TD-TC-009340.step1.auth-only.json, TD-TC-009340.step2.totals.json<br>TC-009361 → TD-TC-009361.step1.auth-only.json, TD-TC-009361.step2.totals.json<br>TC-009382 → TD-TC-009382.step1.auth-only.json, TD-TC-009382.step2.totals.json<br>TC-009396 → TD-TC-009396.step1.moto-auth-only.json, TD-TC-009396.step2.totals.json<br>TC-009425 → TD-TC-009425.step1.moto-auth-only.json, TD-TC-009425.step2.totals.json

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-11`

</td>
<td align="left" valign="top">

**The totals card label matches this card family; the CC bucket does not apply.**<br><br>The validator expects the CC bucket of a MasterCard Credit card on every Totals Request; Section 9.2 lists the category that the reviewed label names (AO, TE, DS, DB, FL, PR, CK, EF).<br><br>**Conclusion:** 'AO' (Section 9.2 category of this flow), as sent<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.69** (printed 9-7) [AI review]: "AO Authorization only" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=69>)<br><br>
**Recorded reviews:** `fc8ba37f`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 5](<MasterCard_Credit_Defect_Demo_Sheet.md#d5>) · [easy-read card 6](<MasterCard_Credit_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009227** (BR3_TS11_TC24)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only approved → Totals Request<br>**File:** `TD-TC-009227.step1.auth-only.json`, `TD-TC-009227.step2.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 105 -> CardLabel`<br><br>**Step 2: What the test data sends / setup.** `'AO'` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-009227.step1.auth-only.json, TD-TC-009227.step2.totals.json. The totals request (line 20) uses the 'AO' category and every financial step is an Authorization Only, which Section 9.2 groups under 'AO'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** 'AO' (Section 9.2 category of this flow), as sent

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r29"></a>29

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-009719 → TD-TC-009719.json (REJECTED `06b1c444`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (48):**<br>TC-008868, TC-008870, TC-008911, TC-008913, TC-008954, TC-008956<br>TC-008994, TC-008996, TC-009033, TC-009035, TC-009073, TC-009075<br>TC-009113, TC-009115, TC-009153, TC-009155, TC-009181, TC-009183<br>TC-009195, TC-009197, TC-009210, TC-009212, TC-009234, TC-009236<br>TC-009262, TC-009264, TC-009283, TC-009285, TC-009304, TC-009306<br>TC-009325, TC-009327, TC-009346, TC-009348, TC-009367, TC-009369<br>TC-009387, TC-009389, TC-009416, TC-009418, TC-009430, TC-009439<br>TC-009448, TC-009458, TC-009466, TC-009474, TC-009482, TC-009490<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`C-07`

</td>
<td align="left" valign="top">

**The 'different terminal' is an environment value, not a test-data defect.**<br><br>The second terminal of a different-terminal test is generated; the recorded BA/dev decision classes it as an environment value assigned by BUYPASS. Where Segment 100 is deliberately omitted there is no terminal at all.<br><br>**Conclusion:** Do not infer a different generated terminal from an omitted segment<br><br>
**Recorded reviews:** `06b1c444`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<MasterCard_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 6](<MasterCard_Credit_Defect_Demo_Sheet.md#d6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-009719** (BR3_TS29_TC1)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry required Standard Message Data Segment omitted → declined"*<br>**Goal:** required segment 100 Standard Message Data Segment omitted<br>**File:** `TD-TC-009719.json`, status `ready`<br><br>**Step 1: What the TC carries.** `Segment 100 -> TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `Segment 100 omitted; no TerminalIdentifier` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened TD-TC-009719.json. The negative objective (required segment 100 Standard Message Data Segment omitted) omits Segment 100; the finding's empty value comes from that design, not from an unregistered terminal. The recorded C-07 filter also treats the generated terminal as an environment value, not a test-data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** Do not infer a different generated terminal from an omitted segment

</td>
</tr>
</tbody>
</table>
