# Run Set 27-11-2026: Defect Sheet (BR4 MasterCard Fleet, ATL105 2026-4)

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

[`65_BR_dump_27_11\mastercard_fleet\test_cases\test_cases.jsonl`](<../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl>) (559 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

[`65_BR_dump_27_11\mastercard_fleet\test_data`](<../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data>) (851 files)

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

`atl105-full-generated-fa81c8f742` (business requirement **BR4**, Fleet card family; generator run `20261127T140204857886Z`, state `CANDIDATE`, dimension mapping `candidate`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

[MasterCard_Fleet_Defect_Demo_Sheet.md](<MasterCard_Fleet_Defect_Demo_Sheet.md>) (technical sheet) · [MasterCard_Fleet_Defect_Sheet_Easy_Read.md](<MasterCard_Fleet_Defect_Sheet_Easy_Read.md>) (easy-read sheet)

</td>
</tr>
<tr>
<td align="left" valign="top">

Validation

</td>
<td align="left" valign="top">

`atl105_kb.py validate-run`, run key `mastercard_fleet:main:20261130-170734-afc341`: BLOCKED 3 · FAIL 555 · REVIEW 1; AI review: 31 recorded results (NEEDS_SME 14 · COMPLIANT 6 · CONFIRMED 6 · REJECTED 5); `finalize` citation problems: 0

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

1-7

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

8-11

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

12-14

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

15-30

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

31-35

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

**Coverage of the main report:** every section of [MasterCard_Fleet_Defect_Demo_Sheet.md](<MasterCard_Fleet_Defect_Demo_Sheet.md>) and every card of [MasterCard_Fleet_Defect_Sheet_Easy_Read.md](<MasterCard_Fleet_Defect_Sheet_Easy_Read.md>) has a row here.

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

§ Purpose and scope: readiness of the 559 TCs (263 `needs_client_input`, 233 `pending_sme`, 60 `requires_review`, 3 `ready`)

</td>
<td align="left" valign="top">

30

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

29

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 1: Follow-on steps send the keyed card's expiry as MMYY instead of YYMM (`D-16`; 45 TCs)

</td>
<td align="left" valign="top">

16

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 2: Other negative tests that break a second rule besides the one under test (`D-09`; 141 TCs)

</td>
<td align="left" valign="top">

2, 6-7, 32

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 3: Card read from the chip or stripe, but the card data is only an MMYY expiry (`D-13`; 2 TCs)

</td>
<td align="left" valign="top">

19

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 4: Totals Request does not match the transactions of the flow (`D-01`; 16 TCs)

</td>
<td align="left" valign="top">

1

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 5: Negative tests whose premise is not in ATL105 - the expected decline is not justified (`C-02`; 3 TCs)

</td>
<td align="left" valign="top">

18

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 6: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready (`I-01`; 557 TCs)

</td>
<td align="left" valign="top">

26

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 7: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) (`D-11`; 414 TCs)

</td>
<td align="left" valign="top">

3, 5, 32-33

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 8: Positive boundary test: the value is not at the documented limit or is not a valid value (`D-15`; 1 TCs)

</td>
<td align="left" valign="top">

4

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 9: 'Different terminal' negative tests use a terminal BUYPASS does not know (`C-07`; 27 TCs)

</td>
<td align="left" valign="top">

34

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 10: EMV chip data is generated, not captured from a card or simulator (`I-04`; 176 TCs)

</td>
<td align="left" valign="top">

27

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 11: Expiry format for stored credentials (entry mode 10) not stated (`S-01`; 47 TCs)

</td>
<td align="left" valign="top">

22

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 12: Other points to confirm (`S-05`; 32 TCs)

</td>
<td align="left" valign="top">

24

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 13: Totals Request device versions are generated placeholders (`I-05`; 40 TCs)

</td>
<td align="left" valign="top">

28

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 14: Totals: Authorization Only (AO) bucket after the flow (`S-02`; 8 TCs)

</td>
<td align="left" valign="top">

23

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 15: Expected Response Code not stated for a step, or several codes accepted (`C-04`; 115 TCs)

</td>
<td align="left" valign="top">

15

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 16: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (`I-12`; 58 TCs)

</td>
<td align="left" valign="top">

29

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 17: Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts (`S-06`; 8 TCs)

</td>
<td align="left" valign="top">

25

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 18: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (`Q-03`; 55 TCs)

</td>
<td align="left" valign="top">

8-11

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Not defects (shown so they are not raised again)

</td>
<td align="left" valign="top">

No defect row: 1 × Information, 4 × Intended violation of a negative test (correct) in the sheet's examples; validator groups `INFO` 224 TC findings, `N-01` 73 TC findings, `V-01` 27 TC findings (N-01 = intended violation of a negative test, INFO = information, V-01 = rule not applicable)

</td>
</tr>
<tr>
<td align="left" valign="top">

§ AI review (Copilot): 31 recorded results

</td>
<td align="left" valign="top">

NEEDS_SME 14 (rows 15-25); COMPLIANT 6 (no defect; listed in the technical sheet); CONFIRMED 6 (rows 1-4, 29); REJECTED 5 (rows 32-35)

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 1: Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test) (`D-09`)

</td>
<td align="left" valign="top">

2

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 2: Totals Request does not match the transactions of the flow (`D-01`)

</td>
<td align="left" valign="top">

1

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 3: The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

3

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

Easy-read card 5: Follow-on steps send the keyed card's expiry as MMYY instead of YYMM (`D-16`)

</td>
<td align="left" valign="top">

16

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 6: Prompt Code is not valid (Other negative tests that break a second rule besides the one under test) (`D-09`)

</td>
<td align="left" valign="top">

32

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 7: The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test) (`D-09`)

</td>
<td align="left" valign="top">

6

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 8: Table 005 value is not valid (Other negative tests that break a second rule besides the one under test) (`D-09`)

</td>
<td align="left" valign="top">

7

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 9: Card read from the chip or stripe, but the card data is only an MMYY expiry (`D-13`)

</td>
<td align="left" valign="top">

19

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 10: Negative tests whose premise is not in ATL105 - the expected decline is not justified (`C-02`)

</td>
<td align="left" valign="top">

18

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 11: Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

32

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 12: Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

33

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 13: Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

5

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 14: Expected Response Code not stated for a step, or several codes accepted (`C-04`)

</td>
<td align="left" valign="top">

15

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 15: The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context) (`Q-03`)

</td>
<td align="left" valign="top">

8

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 16: The quote cited for p.583 is on the neighbouring page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context) (`Q-02`)

</td>
<td align="left" valign="top">

9

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 17: The quote cited for p.627 is not in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context) (`Q-01`)

</td>
<td align="left" valign="top">

10

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 18: The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context) (`Q-04`)

</td>
<td align="left" valign="top">

11

</td>
</tr>
<tr>
<td align="left" valign="top">

Generator coverage report (`test_cases\coverage_report.json`)

</td>
<td align="left" valign="top">

12-14

</td>
</tr>
<tr>
<td align="left" valign="top">

Scenario mapping and SME questions (`requirements_scenarios\`)

</td>
<td align="left" valign="top">

30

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

**16 TCs**<br>TC-013643 → TD-TC-013643.step1.auth-only.json, TD-TC-013643.step2.completion.json, TD-TC-013643.step3.totals.json<br>TC-013644 → TD-TC-013644.step1.auth-only.json, TD-TC-013644.step2.totals.json<br>TC-013659 → TD-TC-013659.step1.auth-only.json, TD-TC-013659.step2.completion.json, TD-TC-013659.step3.totals.json<br>TC-013660 → TD-TC-013660.step1.auth-only.json, TD-TC-013660.step2.totals.json<br>TC-013675 → TD-TC-013675.step1.auth-only.json, TD-TC-013675.step2.completion.json, TD-TC-013675.step3.totals.json<br>TC-013676 → TD-TC-013676.step1.auth-only.json, TD-TC-013676.step2.totals.json<br>TC-013688 → TD-TC-013688.step1.auth-only.json, TD-TC-013688.step2.completion.json, TD-TC-013688.step3.totals.json<br>TC-013689 → TD-TC-013689.step1.auth-only.json, TD-TC-013689.step2.totals.json<br>TC-013701 → TD-TC-013701.step1.auth-only.json, TD-TC-013701.step2.completion.json, TD-TC-013701.step3.totals.json<br>TC-013702 → TD-TC-013702.step1.auth-only.json, TD-TC-013702.step2.totals.json<br>TC-013714 → TD-TC-013714.step1.auth-only.json, TD-TC-013714.step2.completion.json, TD-TC-013714.step3.totals.json<br>TC-013715 → TD-TC-013715.step1.auth-only.json, TD-TC-013715.step2.totals.json<br>TC-013727 → TD-TC-013727.step1.auth-only.json, TD-TC-013727.step2.completion.json, TD-TC-013727.step3.totals.json<br>TC-013728 → TD-TC-013728.step1.auth-only.json, TD-TC-013728.step2.totals.json<br>TC-013740 → TD-TC-013740.step1.auth-only.json, TD-TC-013740.step2.completion.json, TD-TC-013740.step3.totals.json<br>TC-013741 → TD-TC-013741.step1.auth-only.json, TD-TC-013741.step2.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(The final totals do not add up the approved transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**The final totals do not add up the approved transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Why (AI review):** Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation.<br><br>**Review:** ❌ confirmed by the AI review on TC-013643 (result `d02c3f91`, high confidence); the other 15 listed TCs carry the same validator finding and were not reviewed one by one.<br><br>**Fix:** count 00001, amount 00001500, grand total 00001500 for this flow<br><br>**Specification check:**<br>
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
**Detailed report:** [easy-read card 2](<MasterCard_Fleet_Defect_Sheet_Easy_Read.md#p2>) · [technical sheet, Defect 4](<MasterCard_Fleet_Defect_Demo_Sheet.md#d4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013643** (BR4_TS9_TC14)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-013643.step1.auth-only.json`, `TD-TC-013643.step2.completion.json`, `TD-TC-013643.step3.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-013643.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `3` + `080`<br>• **Account Number** = **`5567507029481916`**<br>• **Card Discretionary Block Data** = **`28042015705765344312`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-013643.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `080`<br>• **Account Number** = **`5567507029481916`**<br>• **Card Discretionary Block Data** = **`2804`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`YOK3WH`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-013643.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Card Label** = **`FL  `**<br>• **Card Type Total Count** = **`00001`** ✅ (matches the expected value)<br>• **Card Type Total Amount** = **`00000000`** ❌<br>• **Grand Total** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-013643.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step3.totals.json#L5) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r2"></a>2

</td>
<td align="left" valign="top">

**1 TC**<br>TC-013881 → TD-TC-013881.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(A negative test also leaves out Table 030, a second violation)<br>`D-09`

</td>
<td align="left" valign="top">

**A negative test also leaves out Table 030, a second violation.**<br><br>This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions.<br><br>**Why (AI review):** Opened TD-TC-013881.json and its sidecar. The step is a credential-on-file transaction (entry mode 10) and sends no Table 030; the negative objective ('Enhanced Fleet Request (segment 145) omitted where p.590 requires it') targets another rule, so the missing table is a second violation.<br><br>**Review:** ❌ confirmed by the AI review on TC-013881 (result `2de24d58`, high confidence).<br><br>**Fix:** Table 030 (10 characters) for the certified terminal<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.561** (printed Appendix I-19), Appendix I. Variable Information Data Layouts - POS Condition Code (Table 030): "Required for all EMV transactions, all internet based transactions (Ex: Mobile Commerce, ecommerce and In App), and all Credential on File transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=561)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)<br>
**ATL105 2026-3, PDF p.561** (printed Appendix I-19): definition of Table 030 POS Condition Code (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=561)<br>
**VARINFO-RULE-044** (compendium p.258) [AI review]: "EMV, internet (mCommerce, eCommerce, In-App) or COF txn → Table 030 present, 10 chars" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=258)<br>
**VARINFO-RULE-044** (compendium p.258): "EMV, internet (mCommerce, eCommerce, In-App) or COF txn → Table 030 present, 10 chars pI-19" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=258)<br>
**Compendium p.232**: Table 030 POS Condition Code, the table in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=232)<br><br>
**Detailed report:** [easy-read card 1](<MasterCard_Fleet_Defect_Sheet_Easy_Read.md#p1>) · [technical sheet, Defect 2](<MasterCard_Fleet_Defect_Demo_Sheet.md#d2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013881** (BR4_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined"*<br>**Goal:** Enhanced Fleet Request (segment 145) omitted where p.590 requires it<br>**File:** `TD-TC-013881.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `080`<br>• **Account Number** = **`5560884231909118`**<br>• **Card Discretionary Block Data** = **`0627`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 101 (Fleet), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Segment 102 (Product Code), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Segment 111 (Variable Information), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ❌<br>• **Actual** = `tables sent: 005, 031` ❌<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-013881.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013881.json#L58) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r3"></a>3

</td>
<td align="left" valign="top">

**1 TC**<br>TC-013595 → TD-TC-013595.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(A stored-card purchase is missing its transaction-initiation indicator)<br>`D-11`

</td>
<td align="left" valign="top">

**A stored-card purchase is missing its transaction-initiation indicator.**<br><br>Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M').<br><br>**Why (AI review):** Opened TD-TC-013595.json and its sidecar. Entry mode 10 and Table 032/08=C identify a subsequent credential-on-file transaction, but Table 049 does not carry the required Transaction Initiation Indicator.<br><br>**Review:** ❌ confirmed by the AI review on TC-013595 (result `73d67732`, high confidence).<br><br>**Fix:** Table 049 sub-table 02 present with M or C<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.568** (printed Appendix I-26), Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08: "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=568)<br>
**ATL105 2026-3, PDF p.583** (printed Appendix I-41), Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02: "This field is required for all subsequent Credential on File transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=583)<br>
**ATL105 2026-3, PDF p.142** (printed 10-65), Section 10.13.2.4.2 Stored Credential Use Cases: "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=142)<br>
**ATL105 2026-3, PDF p.631** (printed Appendix J-1), Appendix J. Valid Point-of-Service Entry Mode Codes: "10 Credential on file" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=631)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)<br>
**VARINFO-RULE-098** (compendium p.260) [AI review]: "All subsequent COF txns → 049/02 present (M or C)" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=260)<br>
**VARINFO-RULE-098** (compendium p.260): "All subsequent COF txns → 049/02 present (M or C) pI-40" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=260)<br><br>
**Detailed report:** [easy-read card 3](<MasterCard_Fleet_Defect_Sheet_Easy_Read.md#p3>) · [technical sheet, Defect 7](<MasterCard_Fleet_Defect_Demo_Sheet.md#d7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013595** (BR4_TS7_TC28)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved"*<br>**Goal:** Response / oracle check: Purchase/Capture sending Merchant Supplementary Data → Merchant Advice Code returned<br>**File:** `TD-TC-013595.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `080`<br>• **Account Number** = **`5560893600980923`**<br>• **Card Discretionary Block Data** = **`0327`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 101 (Fleet), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Segment 102 (Product Code), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Segment 111 (Variable Information), Length `078`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`** ❌<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`071Y`**<br>• Table `056` **Stored Credentials Transaction Additional Data**: Length = **`008`**, Data = **`0904C101`**<br><br>**What is wrong.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'). ❌<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049, 056` ❌<br>• **Expected** = Add Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M').<br><br>**Check by hand:** step 1, [TD-TC-013595.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013595.json#L58) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r4"></a>4

</td>
<td align="left" valign="top">

**1 TC**<br>TC-013890 → TD-TC-013890.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(A maximum-length boundary test sends a value shorter than the maximum)<br>`D-15`

</td>
<td align="left" valign="top">

**A maximum-length boundary test sends a value shorter than the maximum.**<br><br>The test is meant to send Vehicle Number at exactly 10 characters, but '0042' has 4, so the boundary is not tested.<br><br>**Why (AI review):** Opened TD-TC-013890.json and its sidecar. The positive boundary test claims the value is exactly at its documented maximum of 10, but the file sends 4 characters, so the boundary is not exercised; a declared stand-in must still meet the test's own format.<br><br>**Review:** ❌ confirmed by the AI review on TC-013890 (result `96435e97`, high confidence).<br><br>**Fix:** A valid value of exactly 10 characters<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.414** (printed 13-81): definition of Element 108 Vehicle Number (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=414)<br>
**Compendium p.86**: Element 108 Vehicle Number, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=86)<br><br>
**Detailed report:** [easy-read card 4](<MasterCard_Fleet_Defect_Sheet_Easy_Read.md#p4>) · [technical sheet, Defect 8](<MasterCard_Fleet_Defect_Demo_Sheet.md#d8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013890** (BR4_TS178_TC1)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only Vehicle Number exactly at its documented maximum length (10 bytes) is accepted → approved"*<br>**Goal:** Vehicle Number exactly at its documented maximum length (10 bytes) is accepted<br>**File:** `TD-TC-013890.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `090`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `5` + `080`<br>• **Account Number** = **`5565270928211932`**<br>• **Card Discretionary Block Data** = **`31102013018156288512`**<br>• **Pump/Lane Number** = **`01`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`VZ15598162001`**<br><br>**Step 3: Segment 101 (Fleet), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`** ❌<br><br>**Step 4: Segment 102 (Product Code), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`00`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`1000000007`**<br><br>**Step 6: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** The test is meant to send Vehicle Number at exactly 10 characters, but '0042' has 4, so the boundary is not tested. ❌<br>• **Actual** = `0042` ❌<br>• **Expected** = A valid Vehicle Number of exactly 10 characters, or drop the test if no such value can be approved.<br><br>**Check by hand:** step 1, [TD-TC-013890.json line 31](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013890.json#L31) → Fleet Data Segment (Segment 101) → `VehicleNumber`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r5"></a>5

</td>
<td align="left" valign="top">

**4 TCs**<br>TC-013461 → TD-TC-013461.json<br>TC-013910 → TD-TC-013910.json<br>TC-013924 → TD-TC-013924.json<br>TC-013935 → TD-TC-013935.json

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
**Detailed report:** [easy-read card 13](<MasterCard_Fleet_Defect_Sheet_Easy_Read.md#p13>) · [technical sheet, Defect 7](<MasterCard_Fleet_Defect_Demo_Sheet.md#d7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013461** (BR4_TS3_TC36)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-013461.json`, status `requires_review`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `S` + `080`<br>• **Account Number** = **`5564556257447704`**<br>• **Card Discretionary Block Data** = **`2705`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **empty** ⚠️<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 101 (Fleet), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Segment 102 (Product Code), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Segment 111 (Variable Information), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What the checker reports.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-013461.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013461.json#L23) → Standard Message Data Segment (Segment 100) → `ApprovalNumber`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r6"></a>6

</td>
<td align="left" valign="top">

**1 TC**<br>TC-013881 → TD-TC-013881.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The checker reports missing Credential on File indicators in a negative test)<br>`D-09`

</td>
<td align="left" valign="top">

**The checker reports missing Credential on File indicators in a negative test.**<br><br>**What the checker reports:** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.568** (printed Appendix I-26), Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08: "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=568)<br>
**ATL105 2026-3, PDF p.583** (printed Appendix I-41), Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02: "This field is required for all subsequent Credential on File transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=583)<br>
**ATL105 2026-3, PDF p.142** (printed 10-65), Section 10.13.2.4.2 Stored Credential Use Cases: "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=142)<br>
**ATL105 2026-3, PDF p.631** (printed Appendix J-1), Appendix J. Valid Point-of-Service Entry Mode Codes: "10 Credential on file" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=631)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)<br><br>
**Detailed report:** [easy-read card 7](<MasterCard_Fleet_Defect_Sheet_Easy_Read.md#p7>) · [technical sheet, Defect 2](<MasterCard_Fleet_Defect_Demo_Sheet.md#d2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013881** (BR4_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined"*<br>**Goal:** Enhanced Fleet Request (segment 145) omitted where p.590 requires it<br>**File:** `TD-TC-013881.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `080`<br>• **Account Number** = **`5560884231909118`**<br>• **Card Discretionary Block Data** = **`0627`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 101 (Fleet), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Segment 102 (Product Code), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Segment 111 (Variable Information), Length `026`.** ⚠️<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What the checker reports.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-013881.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013881.json#L58) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r7"></a>7

</td>
<td align="left" valign="top">

**1 TC**<br>TC-013882 → TD-TC-013882.json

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
**Detailed report:** [easy-read card 8](<MasterCard_Fleet_Defect_Sheet_Easy_Read.md#p8>) · [technical sheet, Defect 2](<MasterCard_Fleet_Defect_Demo_Sheet.md#d2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013882** (BR4_TS11_TC1)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Required field Terminal Identifier omitted → declined"*<br>**Goal:** Required field Terminal Identifier omitted<br>**File:** `TD-TC-013882.json`, status `ready`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `075`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `3` + `080`<br>• **Account Number** = **`5569613935455362`**<br>• **Card Discretionary Block Data** = **`32071018382205900812`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **empty**<br><br>**Step 3: Segment 101 (Fleet), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Segment 102 (Product Code), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Segment 111 (Variable Information), Length `026`.** ⚠️<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What the checker reports.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Check by hand:** step 1, [TD-TC-013882.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013882.json#L58) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r8"></a>8

</td>
<td align="left" valign="top">

**55 TCs**<br>TC-013349, TC-013355, TC-013356, TC-013359, TC-013386, TC-013392<br>TC-013393, TC-013396, TC-013422, TC-013424, TC-013430, TC-013431<br>TC-013459, TC-013460, TC-013462, TC-013464, TC-013470, TC-013471<br>TC-013497, TC-013503, TC-013504, TC-013531, TC-013537, TC-013538<br>TC-013565, TC-013566, TC-013572, TC-013573, TC-013599, TC-013605<br>TC-013606, TC-013664<br>TC-013876 to TC-013884 (9 TCs)<br>TC-013886, TC-013889, TC-013890<br>TC-013892 to TC-013894 (3 TCs)<br>TC-013896, TC-013897<br>TC-013899 to TC-013904 (6 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 quote cited in the test case is not word for word on its page)<br>`Q-03`

</td>
<td align="left" valign="top">

**The ATL105 quote cited in the test case is not word for word on its page.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [easy-read card 15](<MasterCard_Fleet_Defect_Sheet_Easy_Read.md#p15>) · [technical sheet, Defect 18](<MasterCard_Fleet_Defect_Demo_Sheet.md#d18>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013349** (BR4_TS1_TC6)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-013349.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `080`<br>• **Account Number** = **`5532433406782846`**<br>• **Card Discretionary Block Data** = **`29122011918773546812`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 101 (Fleet), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Segment 102 (Product Code), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What the checker reports.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L1)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r9"></a>9

</td>
<td align="left" valign="top">

**6 TCs**<br>TC-013431 → TD-TC-013431.json<br>TC-013471 → TD-TC-013471.json<br>TC-013504 → TD-TC-013504.json<br>TC-013538 → TD-TC-013538.json<br>TC-013573 → TD-TC-013573.json<br>TC-013606 → TD-TC-013606.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 quote cited in the test case is on the neighbouring page)<br>`Q-02`

</td>
<td align="left" valign="top">

**The ATL105 quote cited in the test case is on the neighbouring page.**<br><br>**What the checker reports:** The test case quotes "Cardholder Language from the ISO 639-2 standard (e.g. - eng = English, fre = French)." for p.583. Found on a neighbouring page, not the cited one (p.584).<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Cite p.584 instead of p.583.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [easy-read card 16](<MasterCard_Fleet_Defect_Sheet_Easy_Read.md#p16>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013431** (BR4_TS3_TC9)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 042 Cardholder Language<br>**File:** `TD-TC-013431.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `080`<br>• **Account Number** = **`5567295678754243`**<br>• **Card Discretionary Block Data** = **`32101017058393581512`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 101 (Fleet), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Segment 102 (Product Code), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Segment 111 (Variable Information), Length `035`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `042` **Cardholder Language**: Length = **`003`**, Data = **`eng`**<br><br>**What the checker reports.** The test case quotes "Cardholder Language from the ISO 639-2 standard (e.g. - eng = English, fre = French)." for p.583. Found on a neighbouring page, not the cited one (p.584). ⚠️<br>• **Actual** = `spec_basis[0]` = p.583: "Cardholder Language from the ISO 639-2 standard (e.g. - eng = English, fre = French)." ⚠️<br>• **Expected** = Cite p.584 instead of p.583.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 82](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L82)) → `spec_basis[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r10"></a>10

</td>
<td align="left" valign="top">

**2 TCs**<br>TC-013422 → TD-TC-013422.step1.purchase.json, TD-TC-013422.step2.reversal.json<br>TC-013664 → TD-TC-013664.step1.auth-only.json, TD-TC-013664.step2.completion.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited in the test case is not in ATL105)<br>`Q-01`

</td>
<td align="left" valign="top">

**The quote cited in the test case is not in ATL105.**<br><br>**What the checker reports:** The test case quotes "Send transaction link identifier for MasterCard/Maestro transactions. The value will be provided by MasterCard network in original transaction response (in Segment 112, table ID 038), and merchants should retain the Software Version: ATL105 value and send in request for subsequent transactions." for p.627. Not found in ATL105.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [easy-read card 17](<MasterCard_Fleet_Defect_Sheet_Easy_Read.md#p17>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013422** (BR4_TS3_TC1)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Transaction Link Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Transaction Link Identifier) → Purchase Reversal sending Table 072 Transaction Link Identifier<br>**File:** `TD-TC-013422.step1.purchase.json`, `TD-TC-013422.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-013422.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `080`<br>• **Account Number** = **`5569672765611650`**<br>• **Card Discretionary Block Data** = **`31121018627361507712`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`036`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`221Y`**<br><br>**Step 2 file: `TD-TC-013422.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `080`<br>• **Account Number** = **`5569672765611650`**<br>• **Card Discretionary Block Data** = **`3112`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`D5CW8O`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`054`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `072` **Transaction Link Identifier**: Length = **`022`**, Data = **`5GTJF7MQILJ4UAOJ3HYJ5E`**<br><br>**What the checker reports.** The test case quotes "Send transaction link identifier for MasterCard/Maestro transactions. The value will be provided by MasterCard network in original transaction response (in Segment 112, table ID 038), and merchants should retain the Software Version: ATL105 value and send in request for subsequent transactions." for p.627. Not found in ATL105. ⚠️<br>• **Actual** = `spec_basis[0]` = p.627: "Send transaction link identifier for MasterCard/Maestro transactions. The value will be provided by MasterCard network in original transaction response (in Segment 112, table ID 038), and merchants should retain the Software Version: ATL105 value and send in request for subsequent transactions." ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 74](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L74)) → `spec_basis[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r11"></a>11

</td>
<td align="left" valign="top">

**1 TC**<br>TC-013899 → TD-TC-013899.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 rule exists, but the cited page does not state it)<br>`Q-04`

</td>
<td align="left" valign="top">

**The ATL105 rule exists, but the cited page does not state it.**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.77 (printed 9-13) does not say so.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203)<br><br>
**Detailed report:** [easy-read card 18](<MasterCard_Fleet_Defect_Sheet_Easy_Read.md#p18>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013899** (BR4_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-013899.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `080`<br>• **Account Number** = **`5560905151782068`**<br>• **Card Discretionary Block Data** = **`29072019119811269012`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 101 (Fleet), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Segment 102 (Product Code), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**What the checker reports.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 518](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L518)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r12"></a>12

</td>
<td align="left" valign="top">

**No TC exists** for these codes<br>Source: `mastercard_fleet\test_cases\coverage_report.json` →<br>• `dimension_codes.entry_mode.missing` = `80`, `86`, `95`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(spec values never tested)

</td>
<td align="left" valign="top">

**POS entry modes `80`, `86`, `95` are expected but never used by a positive test case.**<br><br>The generator's own coverage report lists, per dimension, the codes it **expects** for this BR and the codes that appear **in a positive** test:<br>• **POS entry modes** (Appendix J, compendium p.280): expects 12, positive tests use 9; missing: **`80`** = *Chip card capable – unaltered track data read (contact EMV fallback to swiped)*; **`86`** = *Dual interface contactless chip to contact chip*; **`95`** = *ICC read – CVV data unreliable*<br><br>**Effect:** if the host mishandles these values, no positive test of this BR would catch it.<br><br>**Fix:** add at least one happy-path TC per missing code, or record an SME decision that the code is out of scope for this BR.

</td>
<td align="left" valign="top">

**Reference test case:** **TC-013349** (BR4_TS1_TC6)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Why this one:** it is the BR's first happy path; a test for a missing code would be this message with only that code changed.<br>**File:** `TD-TC-013349.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `080`<br>• **Account Number** = **`5532433406782846`**<br>• **Card Discretionary Block Data** = **`29122011918773546812`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 101 (Fleet), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Segment 102 (Product Code), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is missing.** no positive TC uses POS entry modes `80`, `86`, `95` (coverage report `in_a_positive` = `01`, `02`, `05`, `07`, `10`, `79`, `82`, `90`, `91`) ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r13"></a>13

</td>
<td align="left" valign="top">

**113 scenarios with no test cases** (no TD files exist)<br>• 21 × `@SUPERMARKET-ATTENDED`<br>• 21 × `@MAIL_ORDER-ATTENDED`<br>• 21 × `@UTILITIES-ATTENDED`<br>• 10 × `@GENERAL_RETAIL-UNATTENDED`<br>• 10 × `@HOSPITALITY-UNATTENDED`<br>• 10 × `@SUPERMARKET-UNATTENDED`<br>• 10 × `@MAIL_ORDER-UNATTENDED`<br>• 10 × `@UTILITIES-UNATTENDED`<br>Plus **59 skipped templates** whose leg is not allowed for the context<br>Source: `mastercard_fleet\test_cases\coverage_report.json` → `scenarios.without_test_cases`; `skips_by_reason`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(scenarios deferred / skipped)

</td>
<td align="left" valign="top">

**113 of the 201 planned scenarios (56%) produced no test cases.**<br><br>A **scenario** is a combination of card program, transaction, entry mode and merchant context. The generator planned **201** for this BR and built test cases for **88**.<br><br>**Why the others are missing:**<br>• **21 scenarios**: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **21 scenarios**: *"deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **21 scenarios**: *"deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **10 scenarios**: *"deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **10 scenarios**: *"deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **10 scenarios**: *"deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br><br>**Skipped templates** (spec-based exclusions, not gaps):<br>• 37 × *"S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)"*<br>• 22 × *"S-MCC_5542-01: a leg category is not CAT-allowed (p.83)"*<br><br>**Effect:** whole merchant contexts are untested until the SME decides.<br><br>**Fix:** get the SME decision on the deferred contexts, then regenerate.

</td>
<td align="left" valign="top">

**Example scenario (no test data):** **`TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED`**<br><br>**Step 1: Is there a TC?** No. The coverage report lists it under `scenarios.without_test_cases`, so no `TD-TC-…json` file exists.<br><br>**Step 2: Why not?** The coverage report gives the reason: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*.<br><br>**Step 3: Action.** The SME decides on the context → the generator regenerates → TCs and TDs are created.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r14"></a>14

</td>
<td align="left" valign="top">

**All 559 TCs** (rules are only checked inside other tests)<br>Source: `mastercard_fleet\test_cases\coverage_report.json` → `rules`:<br>• `linked_request_rules` = **793**<br>• `tested_by_own_test_case` = **0**<br>• `referenced_on_happy_paths` = **793**<br>• `response_check_rules` = **21**

</td>
<td align="left" valign="top">

**Coverage gap**<br>(no dedicated test per spec rule)

</td>
<td align="left" valign="top">

**None of the 793 request rules has its own dedicated test case.**<br><br>The generator linked **793** spec rules to the request messages of this BR. `referenced_on_happy_paths` = 793: they are checked as side conditions inside happy-path tests, and `tested_by_own_test_case` = **0**. This BR has 145 negative / boundary TCs (`negative_share` = 0.259).<br><br>**Effect:** a happy path proves that a correct message is accepted; it does not prove that a wrong one is rejected.<br><br>**Fix:** treat the rule coverage as indirect only, and add focused negative TCs for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry), each breaking **one** rule.

</td>
<td align="left" valign="top">

**Example test case:** **TC-013349** (BR4_TS1_TC6)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**File:** `TD-TC-013349.json`<br><br>**Step 1: What the TC carries.** **14 `rule_checks`**, for example:<br>• **`LEG-TXN-TYPE`**: Prompt Code positions 1-1 must be in `0` (*Appendix G Transaction Type of the leg (element 78 p.400-401)*); sent `0` ✅<br>• **`LEG-CARD-TYPE`**: Prompt Code positions 2-4 must be in `080` (*Appendix E card type (element 78 p.400-401)*); sent `080` ✅<br>• **`LEG-ENTRY-MODE`**: Table 005 positions 1-2 must be in `05` (*Appendix J PAN Entry Mode (Table 005 positions 1-2, p.638; follow-on 90 → 02)*); sent `05` ✅<br><br>**Step 2: What this proves.** Only that a **correct** value is accepted.<br><br>**Step 3: What is missing.** The coverage report counts `tested_by_own_test_case` = 0: no TC was built to break one of these rules on its own and expect the decline.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r15"></a>15

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-013461 → TD-TC-013461.json (NEEDS_SME `b2c226ae`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (114):**<br>TC-013369 to TC-013371 (3 TCs)<br>TC-013373 to TC-013376 (4 TCs)<br>TC-013407 to TC-013409 (3 TCs)<br>TC-013411 to TC-013414 (4 TCs)<br>TC-013422, TC-013423<br>TC-013443 to TC-013445 (3 TCs)<br>TC-013447 to TC-013450 (4 TCs)<br>TC-013463<br>TC-013483 to TC-013485 (3 TCs)<br>TC-013487 to TC-013490 (4 TCs)<br>TC-013516 to TC-013518 (3 TCs)<br>TC-013520 to TC-013523 (4 TCs)<br>TC-013550 to TC-013552 (3 TCs)<br>TC-013554 to TC-013557 (4 TCs)<br>TC-013565<br>TC-013583 to TC-013585 (3 TCs)<br>TC-013587 to TC-013590 (4 TCs)<br>TC-013618 to TC-013620 (3 TCs)<br>TC-013622 to TC-013625 (4 TCs)<br>TC-013637, TC-013638, TC-013653, TC-013654, TC-013671, TC-013672<br>TC-013684, TC-013685, TC-013697, TC-013698, TC-013710, TC-013711<br>TC-013723, TC-013724, TC-013736, TC-013737<br>TC-013744 to TC-013746 (3 TCs)<br>TC-013748 to TC-013750 (3 TCs)<br>TC-013752, TC-013753, TC-013755, TC-013756, TC-013758, TC-013759<br>TC-013761, TC-013762, TC-013764, TC-013765, TC-013767, TC-013768<br>TC-013778, TC-013781, TC-013785, TC-013788, TC-013791, TC-013794<br>TC-013797<br>TC-013820 to TC-013826 (7 TCs)<br>TC-013910, TC-013911, TC-013924, TC-013925, TC-013935, TC-013936<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`C-04`

</td>
<td align="left" valign="top">

**The test case accepts several response codes or leaves the expected code open.**<br><br>The definition accepts more than one Response Code (or none) for a step. Without a verified single code the test cannot fail for the right reason; the code must come from BUYPASS or a reference run.<br><br>**Action:** An operation-specific Response Code oracle<br><br>
**Recorded reviews:** `b2c226ae`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<MasterCard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 15](<MasterCard_Fleet_Defect_Demo_Sheet.md#d15>) · [easy-read card 14](<MasterCard_Fleet_Defect_Sheet_Easy_Read.md#p14>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013461** (BR4_TS3_TC36)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-013461.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Expected Response Code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-013461.json. ⚠️<br><br>**Step 4: Action.** An operation-specific Response Code oracle

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r16"></a>16

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-013508 → TD-TC-013508.step1.purchase.json, TD-TC-013508.step2.reversal.json (NEEDS_SME `d6e8b6ce`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (44):**<br>TC-013509 to TC-013511 (3 TCs)<br>TC-013516 to TC-013523 (8 TCs)<br>TC-013542 to TC-013545 (4 TCs)<br>TC-013550 to TC-013557 (8 TCs)<br>TC-013565<br>TC-013577 to TC-013580 (4 TCs)<br>TC-013583 to TC-013590 (8 TCs)<br>TC-013697, TC-013698, TC-013710, TC-013711, TC-013723, TC-013724<br>TC-013791, TC-013794<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`D-16`

</td>
<td align="left" valign="top">

**The follow-on expiry format is stated only for credit, debit and stored value cards.**<br><br>The follow-on step repeats the keyed MMYY expiry, which read as YYMM is not a valid month. ATL105 states the YYMM follow-on format for credit, debit and stored value processing, but not for these card families; the statement is not generalized.<br><br>**Action:** BUYPASS-confirmed follow-on card data format for MasterCard Fleet (if YYMM as for credit, debit and stored value: 2709)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15) [AI review]: "followed by the 4 digit Expiration Date (Storage format – YYMM)" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br><br>
**Recorded reviews:** `d6e8b6ce`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<MasterCard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 1](<MasterCard_Fleet_Defect_Demo_Sheet.md#d1>) · [easy-read card 5](<MasterCard_Fleet_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013508** (BR4_TS5_TC10)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-013508.step1.purchase.json`, `TD-TC-013508.step2.reversal.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 -> CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0927 (step 1 keyed MMYY 0927; Table 005=011)` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-013508.step1.purchase.json and TD-TC-013508.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0927) and repeats 0927, which read in the storage format YYMM is month 27 - not a valid month. ATL105 states the YYMM follow-on storage format for credit, debit and stored value processing, but not for fleet card processing; that statement is not generalized to MasterCard Fleet. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed follow-on card data format for MasterCard Fleet (if YYMM as for credit, debit and stored value: 2709)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r17"></a>17

</td>
<td align="left" valign="top">

**1 reviewed TC** (4 results)<br>TC-013383 → TD-TC-013383.json (NEEDS_SME `7b0db011`, NEEDS_SME `1f022904`, NEEDS_SME `d0f11727`, NEEDS_SME `5ff36176`)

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
**Recorded reviews:** `7b0db011` · `1f022904` · `d0f11727` · `5ff36176`; **NEEDS_SME** 4; confidence `medium` 4<br>**Detailed report:** [technical sheet, AI review](<MasterCard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013383** (BR4_TS1_TC40)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved"*<br>**Goal:** Response / oracle check: Purchase/Capture sending Merchant Supplementary Data → Merchant Advice Code returned<br>**File:** `TD-TC-013383.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Request I-049/18; response K-034`<br><br>**Step 2: What the test data sends / setup.** `I-049=071Y; gating sub-table 18 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-013383.json and its sidecar. The request lacks Table 049 sub-table 18, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Check a returned Table 034 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r18"></a>18

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-013460 → TD-TC-013460.json (NEEDS_SME `83f22c36`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (2):**<br>TC-013876 → TD-TC-013876.json<br>TC-013881 → TD-TC-013881.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`C-02`

</td>
<td align="left" valign="top">

**Fleet transaction support is defined outside ATL105.**<br><br>The validator checks the negative premise against the credit card list, but Section 10.6 refers fleet card processing requirements to a separate BUYPASS document.<br><br>**Action:** BUYPASS / Petroleum Industry Processing Specifications: is Mail/Phone Reversal supported for MasterCard Fleet?<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.121** (printed 10-44) [AI review]: "Please refer to the most recent version of the following documents for fleet card processing requirements" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=121>)<br><br>
**Recorded reviews:** `83f22c36`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<MasterCard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 5](<MasterCard_Fleet_Defect_Demo_Sheet.md#d5>) · [easy-read card 10](<MasterCard_Fleet_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013460** (BR4_TS3_TC35)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 MasterCard Fleet card (transaction not supported) → declined<br>**File:** `TD-TC-013460.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Test objective (negative premise)`<br><br>**Step 2: What the test data sends / setup.** `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 MasterCard Fleet card (transaction not supported) -> de` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-013460.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of MasterCard Fleet, and Section 10.6 sends fleet card processing requirements to a separate document, so ATL105 alone cannot confirm or reject that the transaction is unsupported. ⚠️<br><br>**Step 4: Action.** BUYPASS / Petroleum Industry Processing Specifications: is Mail/Phone Reversal supported for MasterCard Fleet?

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r19"></a>19

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-013902 → TD-TC-013902.json (NEEDS_SME `efc185c1`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (1):**<br>TC-013903 → TD-TC-013903.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`D-13`

</td>
<td align="left" valign="top">

**Chip-read requests carry only a 4-digit expiry, and the compendium does not define chip card data.**<br><br>The requests are chip, contactless or partial-track reads whose card data is only 4 digits. The basis rules describe Track 2 parsing of a swipe and the keyed expiry, so no chip card-data layout is invented.<br><br>**Action:** Resolve the card-data layout against the actual source card data<br><br>**Specification check:**<br>
**ELEM-A-RULE-010** (compendium p.79) [AI review]: "Track 2 swipe → data between sentinels split at =" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=79>)<br><br>
**Recorded reviews:** `efc185c1`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<MasterCard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 3](<MasterCard_Fleet_Defect_Demo_Sheet.md#d3>) · [easy-read card 9](<MasterCard_Fleet_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013902** (BR4_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field Variable Information Indicator sent empty → declined"*<br>**Goal:** Required field Variable Information Indicator sent empty<br>**File:** `TD-TC-013902.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Step 1 Segment 100 -> CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0728; first Segment 111 table indicator '' (deliberately broken)` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-013902.json (line 15) and the sidecar. The negative objective is 'Required field Variable Information Indicator sent empty', so the entry-mode table's indicator is the deliberate violation and the entry mode cannot be read from it. The basis rules describe Track 2 parsing of a swipe and the keyed expiry; they do not directly define the chip card-data content, so no second violation is asserted. ⚠️<br><br>**Step 4: Action.** Resolve the card-data layout against the actual source card data

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r20"></a>20

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-013367 → TD-TC-013367.json (NEEDS_SME `f5227b49`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The Incremental Authorization transaction number is still a client / simulator value.**<br><br>Table 082 carries an awaited client value. A single original request with a provisional value cannot show that the number is unique per terminal or that it is repeated on every follow-on of the series.<br><br>**Action:** Unique TTN per open original IA; retained across its series<br><br>**Specification check:**<br>
**VARINFO-RULE-196** (compendium p.263) [AI review]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=263>)<br><br>
**Recorded reviews:** `f5227b49`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<MasterCard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013367** (BR4_TS1_TC24)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-013367.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 111 -> Table 082`<br><br>**Step 2: What the test data sends / setup.** `3980; awaiting_client_value` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-013367.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. ⚠️<br><br>**Step 4: Action.** Unique TTN per open original IA; retained across its series

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r21"></a>21

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-013349 → TD-TC-013349.json (NEEDS_SME `a3d5cf63`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A non-fuel product is sent without a measurement-code table, and the rule does not say it is required here.**<br><br>Segment 102 sends product 400 (General merchandise) and no Table 078 sub-table 14. The rule says where the non-fuel measurement code is carried, especially for MasterCard Enhanced Fleet EMV, but these requests are not Enhanced Fleet requests.<br><br>**Action:** BUYPASS-confirmed whether this request must carry the non-fuel measurement code in Table 078 sub-table 14<br><br>**Specification check:**<br>
**ELEM-B-RULE-140** (compendium p.215) [AI review]: "Non-Fuel products in DS 102 (especially MasterCard Enhanced Fleet EMV) 243 identifies the Non-Fuel product measurement code" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=215>)<br><br>
**Recorded reviews:** `a3d5cf63`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<MasterCard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013349** (BR4_TS1_TC6)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-013349.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 102 -> non-fuel product; Segment 111 -> Table 078 sub-table 14`<br><br>**Step 2: What the test data sends / setup.** `Segment 102 ProductCode=400 UnitofMeasure=U; Table 078 (absent); no Enhanced Fleet segment` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-013349.json and its sidecar. Segment 102 carries product 400 (General merchandise, a non-fuel product) and no Table 078. The rule says where the non-fuel measurement code is carried, especially for MasterCard Enhanced Fleet EMV, but this request is not an Enhanced Fleet request and the rule does not state that it must send the code. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed whether this request must carry the non-fuel measurement code in Table 078 sub-table 14

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r22"></a>22

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-013595 → TD-TC-013595.json (NEEDS_SME `8b07ab9a`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (46):**<br>TC-013565 to TC-013569 (5 TCs)<br>TC-013571 to TC-013574 (4 TCs)<br>TC-013577 to TC-013593 (17 TCs)<br>TC-013596 to TC-013598 (3 TCs)<br>TC-013718 to TC-013730 (13 TCs)<br>TC-013764 to TC-013766 (3 TCs)<br>TC-013881<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-01`

</td>
<td align="left" valign="top">

**The expiry format for stored credentials (entry mode 10) is not stated in ATL105.**<br><br>The requests use stored-credential entry mode 10. The only expiry-format rule read (MMYY) is for manually keyed cards and cannot decide the stored-credential layout.<br><br>**Action:** Clarify the expiry format for stored credentials<br><br>**Specification check:**<br>
**ELEM-A-RULE-036** (compendium p.80) [AI review]: "Manually keyed card → expiration date MMYY in No. 12" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=80>)<br><br>
**Recorded reviews:** `8b07ab9a`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<MasterCard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 11](<MasterCard_Fleet_Defect_Demo_Sheet.md#d11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013595** (BR4_TS7_TC28)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved"*<br>**Goal:** Response / oracle check: Purchase/Capture sending Merchant Supplementary Data → Merchant Advice Code returned<br>**File:** `TD-TC-013595.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 -> CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0327` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-013595.json. The opened request uses stored-credential entry mode 10, not manual entry. The cited MMYY rule is conditional on manually keyed cards and cannot decide the stored-credential layout. ⚠️<br><br>**Step 4: Action.** Clarify the expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r23"></a>23

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-013643 → TD-TC-013643.step1.auth-only.json, TD-TC-013643.step2.completion.json, TD-TC-013643.step3.totals.json (NEEDS_SME `3cb19dc2`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (7):**<br>TC-013659 → TD-TC-013659.step1.auth-only.json, TD-TC-013659.step2.completion.json, TD-TC-013659.step3.totals.json<br>TC-013675 → TD-TC-013675.step1.auth-only.json, TD-TC-013675.step2.completion.json, TD-TC-013675.step3.totals.json<br>TC-013688 → TD-TC-013688.step1.auth-only.json, TD-TC-013688.step2.completion.json, TD-TC-013688.step3.totals.json<br>TC-013701 → TD-TC-013701.step1.auth-only.json, TD-TC-013701.step2.completion.json, TD-TC-013701.step3.totals.json<br>TC-013714 → TD-TC-013714.step1.auth-only.json, TD-TC-013714.step2.completion.json, TD-TC-013714.step3.totals.json<br>TC-013727 → TD-TC-013727.step1.auth-only.json, TD-TC-013727.step2.completion.json, TD-TC-013727.step3.totals.json<br>TC-013740 → TD-TC-013740.step1.auth-only.json, TD-TC-013740.step2.completion.json, TD-TC-013740.step3.totals.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-02`

</td>
<td align="left" valign="top">

**The AO bucket after an Authorization Only flow is not settled.**<br><br>The grand total excludes the AO category, but the rules read do not settle a separate AO bucket after the flow; the arithmetic finding of the same flow is reviewed separately.<br><br>**Action:** Clarify the AO bucket treatment after the flow<br><br>**Specification check:**<br>
**CODE-RULE-053** (compendium p.292) [AI review]: "Grand total excludes AO, SV1, SV3, SV4, HD" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=292>)<br><br>
**Recorded reviews:** `3cb19dc2`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<MasterCard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 14](<MasterCard_Fleet_Defect_Demo_Sheet.md#d14>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013643** (BR4_TS9_TC14)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-013643.step1.auth-only.json`, `TD-TC-013643.step2.completion.json`, `TD-TC-013643.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Segment 105 -> AO bucket`<br><br>**Step 2: What the test data sends / setup.** `FL  ` ⚠️<br><br>**Step 3: Conclusion.** Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-013643.step1.auth-only.json, TD-TC-013643.step2.completion.json, TD-TC-013643.step3.totals.json. ⚠️<br><br>**Step 4: Action.** Clarify the AO bucket treatment after the flow

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r24"></a>24

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-013643 → TD-TC-013643.step1.auth-only.json, TD-TC-013643.step2.completion.json, TD-TC-013643.step3.totals.json (NEEDS_SME `cecff28c`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (31):**<br>TC-013634 to TC-013642 (9 TCs)<br>TC-013646<br>TC-013650 to TC-013659 (10 TCs)<br>TC-013662<br>TC-013840 to TC-013844 (5 TCs)<br>TC-013848 to TC-013852 (5 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-05`

</td>
<td align="left" valign="top">

**Chip data on an EMV completion: the requirement is to be confirmed.**<br><br>The completion of an EMV authorization carries no chip-data segment; no compendium rule read decides this completion-specific requirement.<br><br>**Action:** BUYPASS-confirmed chip-data requirements for this EMV completion<br><br>
**Recorded reviews:** `cecff28c`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<MasterCard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 12](<MasterCard_Fleet_Defect_Demo_Sheet.md#d12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013643** (BR4_TS9_TC14)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-013643.step1.auth-only.json`, `TD-TC-013643.step2.completion.json`, `TD-TC-013643.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Step 2 -> Segment 130`<br><br>**Step 2: What the test data sends / setup.** `(absent)` ⚠️<br><br>**Step 3: Conclusion.** Opened the original EMV request, the completion and their sidecars. The completion carries no chip-data segment; the worklist supplies no compendium basis that decides this completion-specific requirement. Files opened: TD-TC-013643.step1.auth-only.json, TD-TC-013643.step2.completion.json, TD-TC-013643.step3.totals.json. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed chip-data requirements for this EMV completion

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r25"></a>25

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-013745 → TD-TC-013745.step1.return.json, TD-TC-013745.step2.totals.json (NEEDS_SME `f92ab5d9`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (7):**<br>TC-013749 → TD-TC-013749.step1.return.json, TD-TC-013749.step2.totals.json<br>TC-013753 → TD-TC-013753.step1.return.json, TD-TC-013753.step2.totals.json<br>TC-013756 → TD-TC-013756.step1.return.json, TD-TC-013756.step2.totals.json<br>TC-013759 → TD-TC-013759.step1.return.json, TD-TC-013759.step2.totals.json<br>TC-013762 → TD-TC-013762.step1.return.json, TD-TC-013762.step2.totals.json<br>TC-013765 → TD-TC-013765.step1.return.json, TD-TC-013765.step2.totals.json<br>TC-013768 → TD-TC-013768.step1.return.json, TD-TC-013768.step2.totals.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-06`

</td>
<td align="left" valign="top">

**ATL105 does not define the sign of a negative totals amount after a return.**<br><br>A Merchandise Return reduces the dollar total; no signed representation of a negative amount is defined and the sidecars await the device totals.<br><br>**Action:** BUYPASS-confirmed encoding of a negative amount after the return<br><br>**Specification check:**<br>
**CODE-RULE-052** (compendium p.292) [AI review]: "Merchandise Return +count/−amount" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=292>)<br><br>
**Recorded reviews:** `f92ab5d9`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<MasterCard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 17](<MasterCard_Fleet_Defect_Demo_Sheet.md#d17>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013745** (BR4_TS17_TC5)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-013745.step1.return.json`, `TD-TC-013745.step2.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Segment 105 -> totals`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-013745.step1.return.json, TD-TC-013745.step2.totals.json. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed encoding of a negative amount after the return

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r26"></a>26

</td>
<td align="left" valign="top">

**557 TCs** (validator rule `TERMINAL_PLACEHOLDER`)<br>TC-013349 to TC-013427 (79 TCs)<br>TC-013429 to TC-013432 (4 TCs)<br>TC-013435 to TC-013439 (5 TCs)<br>TC-013441 to TC-013467 (27 TCs)<br>TC-013469 to TC-013472 (4 TCs)<br>TC-013475 to TC-013479 (5 TCs)<br>TC-013481 to TC-013500 (20 TCs)<br>TC-013502 to TC-013505 (4 TCs)<br>TC-013508 to TC-013512 (5 TCs)<br>TC-013514 to TC-013529 (16 TCs)<br>TC-013531 to TC-013534 (4 TCs)<br>TC-013536 to TC-013539 (4 TCs)<br>TC-013542 to TC-013546 (5 TCs)<br>TC-013548 to TC-013563 (16 TCs)<br>TC-013565 to TC-013569 (5 TCs)<br>TC-013571 to TC-013574 (4 TCs)<br>TC-013577 to TC-013593 (17 TCs)<br>TC-013595 to TC-013602 (8 TCs)<br>TC-013604 to TC-013607 (4 TCs)<br>TC-013610 to TC-013614 (5 TCs)<br>TC-013616 to TC-013783 (168 TCs)<br>TC-013785 to TC-013831 (47 TCs)<br>TC-013833 to TC-013881 (49 TCs)<br>TC-013883, TC-013884, TC-013886, TC-013889, TC-013890<br>TC-013892 to TC-013894 (3 TCs)<br>TC-013896, TC-013897<br>TC-013899 to TC-013940 (42 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Terminal Identifier is a generated placeholder)<br>`I-01`

</td>
<td align="left" valign="top">

**The Terminal Identifier is a generated placeholder, yet the test cases are marked ready.**<br><br>**What the validator reports:**<br>• The Terminal Identifier is a placeholder: The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.<br><br>**BA explanation:** *"Every request uses a made-up terminal. BUYPASS only accepts terminals it has set up, so these tests cannot run until the real Terminal ID is supplied - and they should not be 'ready' until then."*<br><br>**Expected:** Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.<br><br>**How to check:** merchant_provenance = placeholder; flags MERCHANT_PLACEHOLDER.<br><br>**Action:**<br>• Client / BUYPASS supply the real Terminal Identifier of the merchant's terminal; every step uses it and the Segment 100 length is recalculated.<br>• A test case with a placeholder terminal has a status other than 'ready'.<br>• A regression check flags 'ready' test cases whose merchant is a placeholder.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "The Terminal Identifier must be assigned by and set up at BUYPASS." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code)." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br><br>
**Detailed report:** [technical sheet, Defect 6](<MasterCard_Fleet_Defect_Demo_Sheet.md#d6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013349** (BR4_TS1_TC6)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-013349.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `080`<br>• **Account Number** = **`5532433406782846`**<br>• **Card Discretionary Block Data** = **`29122011918773546812`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`** ⚠️<br><br>**Step 3: Segment 101 (Fleet), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Segment 102 (Product Code), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is awaited.** The Terminal Identifier is a placeholder ⚠️<br>• **Where** = `Standard Message Data Segment -> TerminalIdentifier (every step)`<br>• **Actual** = `JX41894821001` ⚠️<br>• **Expected** = Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location.<br><br>**Why:** The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r27"></a>27

</td>
<td align="left" valign="top">

**176 TCs** (validator rules: `EMV_PLACEHOLDER_CRYPTO` 176, `EMV_CA_CHECKSUM_SAMPLE` 175, `EMV_CONTACTLESS_TEMPLATE` 82)<br>TC-013349 to TC-013421 (73 TCs)<br>TC-013632 to TC-013663 (32 TCs)<br>TC-013744 to TC-013751 (8 TCs)<br>TC-013770, TC-013771<br>TC-013777 to TC-013782 (6 TCs)<br>TC-013799 to TC-013804 (6 TCs)<br>TC-013820, TC-013821<br>TC-013827 to TC-013830 (4 TCs)<br>TC-013838 to TC-013853 (16 TCs)<br>TC-013874 to TC-013876 (3 TCs)<br>TC-013878 to TC-013880 (3 TCs)<br>TC-013883, TC-013884, TC-013886, TC-013889, TC-013890<br>TC-013892 to TC-013894 (3 TCs)<br>TC-013896, TC-013897<br>TC-013900 to TC-013906 (7 TCs)<br>TC-013919, TC-013920, TC-013930, TC-013931<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(EMV chip data is generated, not from a card / simulator)<br>`I-04`

</td>
<td align="left" valign="top">

**EMV chip data is generated, not captured from a card or simulator.**<br><br>**What the validator reports:**<br>• Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders: ATL105 requires the exact values from the card-to-terminal interface; generated values cannot be authenticated by the issuer.<br>• The CA Public Key File Checksum is a sample value: The format is right (25 digits), but the value must be the checksum received in the device's last CA Public Key File Load; the test case marks it as a configured test-data value.<br>• Contactless chip data reuses the contact tag set: The contactless request carries the same tags as the contact requests and no contactless-specific tag (9F6E, 9F6D, 9F7C, 9F66). ATL105 Appendix R lists an example only, so this cannot be decided from the spec.<br><br>**BA explanation:** *"Cryptogram, counters and terminal results in the chip data are generated values. The issuer cannot validate them, so the test needs chip data from the client's test card or simulator."*<br><br>**Expected:** Confirm the checksum of the host's current CA Public Key file before execution. Produce the chip data with a card simulator / HSM before execution.<br><br>**How to check:** See the EMV finding text in the guide / sheet.<br><br>**Action:**<br>• Element 190 comes from the client's test card or simulator; the CA Public Key checksum comes from the current key load.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.470** (printed 13-137), Element 187 CA Public Key File Checksum (Chapter 13): "Once received, the checksum must be used for all subsequent EMV transaction requests from this device." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=470>)<br>
**ATL105 2026-3, PDF p.471** (printed 13-138), Element 190 EMV Chip Data (Chapter 13): "All data elements must contain the exact values that were present on the card to terminal interface." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=471>)<br>
**ATL105 2026-3, PDF p.690** (printed Appendix R-1), Appendix R. EMV Chip Data Example: "The below table does not contain complete list of tags." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=690>)<br><br>
**Detailed report:** [technical sheet, Defect 10](<MasterCard_Fleet_Defect_Demo_Sheet.md#d10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013349** (BR4_TS1_TC6)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-013349.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `080`<br>• **Account Number** = **`5532433406782846`**<br>• **Card Discretionary Block Data** = **`29122011918773546812`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 101 (Fleet), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Segment 102 (Product Code), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: Segment 130 (EMV Request), Length `0204`.** ⚠️<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is awaited.** Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders ⚠️<br>• **Where** = `EMV Request Data Segment -> EMVChipData (every EMV request)`<br>• **Actual** = `9F26=D4E068DE7EE7858E, 9F36=AD1D, 9F37=F85F3D67, 95=8000008000` ⚠️<br>• **Expected** = Produce the chip data with a card simulator / HSM before execution.<br><br>**Why:** ATL105 requires the exact values from the card-to-terminal interface; generated values cannot be authenticated by the issuer.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r28"></a>28

</td>
<td align="left" valign="top">

**40 TCs** (validator rule `TOTALS_VERSION_PLACEHOLDER`)<br>TC-013376, TC-013377, TC-013414, TC-013415, TC-013450, TC-013451<br>TC-013490, TC-013491, TC-013523, TC-013524, TC-013557, TC-013558<br>TC-013590, TC-013591, TC-013625, TC-013626, TC-013643, TC-013644<br>TC-013659, TC-013660, TC-013675, TC-013676, TC-013688, TC-013689<br>TC-013701, TC-013702, TC-013714, TC-013715, TC-013727, TC-013728<br>TC-013740, TC-013741, TC-013745, TC-013749, TC-013753, TC-013756<br>TC-013759, TC-013762, TC-013765, TC-013768<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Totals Request device versions are generated placeholders)<br>`I-05`

</td>
<td align="left" valign="top">

**Totals Request device versions are generated placeholders.**<br><br>**What the validator reports:**<br>• The device version fields of the Totals Request are generated values: ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.<br><br>**Expected:** Use the versions of the certified device that runs the test.<br><br>**How to check:** Hardware/Software/Firmware Version hold random strings.<br><br>**Action:**<br>• Client to supply the versions of the certified device.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.379** (printed 13-46), Element 43 Hardware Version (Chapter 13): "Fixed length of four or eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=379>)<br>
**ATL105 2026-3, PDF p.407** (printed 13-74), Element 96 Software Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=407>)<br>
**ATL105 2026-3, PDF p.377** (printed 13-44), Element 39 Firmware Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=377>)<br><br>
**Detailed report:** [technical sheet, Defect 13](<MasterCard_Fleet_Defect_Demo_Sheet.md#d13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013376** (BR4_TS1_TC33)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-013376.step1.purchase.json`, `TD-TC-013376.step2.reversal.json`, `TD-TC-013376.step3.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-013376.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `080`<br>• **Account Number** = **`5563676011534869`**<br>• **Card Discretionary Block Data** = **`28012012777298332912`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-013376.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `080`<br>• **Account Number** = **`5563676011534869`**<br>• **Card Discretionary Block Data** = **`2801`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`PJ25G4`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-013376.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`084`** ⚠️<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br><br>**What is awaited.** The device version fields of the Totals Request are generated values ⚠️<br>• **Where** = `TD-TC-013376.step3.totals.json -> Totals Data Segment`<br>• **Actual** = `F1UDCSIV, GID9RVM0, I75J7ZOP` ⚠️<br>• **Expected** = Use the versions of the certified device that runs the test.<br><br>**Why:** ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r29"></a>29

</td>
<td align="left" valign="top">

**58 TCs** (validator rule `KB_DECLARED_STAND_IN`)<br>Reviewed by the AI: TC-013646 (CONFIRMED `dc260f1e`), TC-013378 (CONFIRMED `42669245`)<br>TC-013378, TC-013404, TC-013452, TC-013492, TC-013525, TC-013559<br>TC-013627, TC-013646, TC-013647, TC-013662, TC-013663, TC-013677<br>TC-013678, TC-013690, TC-013691, TC-013703, TC-013704, TC-013716<br>TC-013717, TC-013729, TC-013730, TC-013742, TC-013743, TC-013747<br>TC-013751, TC-013754, TC-013757, TC-013760, TC-013763, TC-013766<br>TC-013769, TC-013779, TC-013782, TC-013786, TC-013789, TC-013792<br>TC-013795, TC-013798, TC-013801, TC-013804, TC-013807, TC-013810<br>TC-013813, TC-013816, TC-013819, TC-013828, TC-013830, TC-013833<br>TC-013835, TC-013837, TC-013845, TC-013853, TC-013861, TC-013867<br>TC-013873<br>TC-013892 to TC-013894 (3 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value))<br>`I-12`

</td>
<td align="left" valign="top">

**Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value).**<br><br>**What the validator reports:**<br>• Declared stand-in (awaiting_client_value): Account Number: Declared stand-in: test_data_meta/TD-TC-013646.step1.auth-only.meta.json lists AccountNumber = '5146332580488139' as awaiting_client_value (replaced by client outcome test card (config/test_data/issuer_outcome_profiles.json)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5146332580488139'.<br><br>**Why it matters:** Declared stand-in: test_data_meta/TD-TC-013378.meta.json lists EncryptedPINBlockData = 'FC54B7E75313E247E4580DD55A5272545BDC' as awaiting_client_value (replaced by DUKPT KSN + PIN block from the client's online-PIN test card and key (p.382)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'FC54B7E75313E247E4580DD55A5272545BDC'.<br><br>**Expected:** Client to supply the value; recalculate the segment length when it is filled in.<br><br>**How to check:** Open the step's test_data_meta/&lt;file&gt;.meta.json: valueSubstitutions lists the field with kind awaiting_client_value; the test case lists it in awaiting_inputs.<br><br>**Action:**<br>• Client to supply the value; recalculate the segment length when it is filled in.<br><br>**AI review:** **CONFIRMED** for TC-013646 (`dc260f1e`): Opened TD-TC-013646.step1.auth-only.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.; **CONFIRMED** for TC-013378 (`42669245`): Opened TD-TC-013378.json (line 16) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.<br><br>
**Detailed report:** [technical sheet, Defect 16](<MasterCard_Fleet_Defect_Demo_Sheet.md#d16>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013646** (BR4_TS9_TC17)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** Response / oracle check: Authorization Only → Purchase/Capture → declined (issuer decline)<br>**File:** `TD-TC-013646.step1.auth-only.json`, `TD-TC-013646.step2.completion.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-013646.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`083`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `3` + `080`<br>• **Account Number** = **`5146332580488139`** ⚠️<br>• **Card Discretionary Block Data** = **`310520115025035`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-013646.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `080`<br>• **Account Number** = **`5146332580488139`**<br>• **Card Discretionary Block Data** = **`3105`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`URCC7I`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is awaited.** Declared stand-in (awaiting_client_value): Account Number ⚠️<br>• **Where** = `TD-TC-013646.step1.auth-only.json -> Standard Message Data Segment -> AccountNumber`<br>• **Actual** = `5146332580488139` ⚠️<br>• **Expected** = Client to supply the value; recalculate the segment length when it is filled in.<br><br>**Why:** Declared stand-in: test_data_meta/TD-TC-013646.step1.auth-only.meta.json lists AccountNumber = '5146332580488139' as awaiting_client_value (replaced by client outcome test card (config/test_data/issuer_outcome_profiles.json)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5146332580488139'.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r30"></a>30

</td>
<td align="left" valign="top">

**All 559 TCs** by status (`status` field in `test_cases.jsonl`):<br>• **`pending_sme`**: **233**<br>• **`needs_client_input`**: **263**<br>• **`requires_review`**: **60**<br>• **`ready`**: **3** (TC-013882, TC-013883, TC-013898)<br><br>Scenario mapping (`requirements_scenarios\business_scenarios.json`): `unconfirmed` 86, `valid_conditional` 64, `valid` 46, `spec_implied` 5; open SME questions: 16<br><br>Validator result: BLOCKED 3 · FAIL 555 · REVIEW 1

</td>
<td align="left" valign="top">

**Execution readiness blocker**

</td>
<td align="left" valign="top">

**Only 3 of 559 test cases are marked ready to run.**<br><br>The generator gives every TC a **status**:<br>• **`pending_sme`** (233): the TC's scenario is not confirmed (`scenario_status` = `unconfirmed` on 233 TCs, `requires_sme` = true on 233). The generator's mapping of this BR's dimension pairs waits for an SME answer: `open_pair_questions.json` lists **16** questions (`txn_category-entry_mode` 12, `program-entry_mode` 4).<br>• **`needs_client_input`** (263): waiting for client values (rows 26-29).<br>• **`requires_review`** (60): a reviewer must check the TC before it runs.<br>• **`ready`** (3): TC-013882, TC-013883, TC-013898.<br><br>**Client inputs named in the TCs** (`awaiting_inputs`, TCs that name them):<br>• Terminal Identifier registered with BUYPASS (the merchant is a placeholder): 408<br>• Segment 114 client capability: Does the merchant send SKU data?: 148<br>• Segment 153 client capability: Is the merchant entitled to First Data provisioned Network Tokens?: 148<br>• Segment 104 client capability: Purchase-card (commercial) test card and the merchant's purchase-card data (Purchase Code, tax/freight/duty, ship-to).: 103<br>• Segment 108 client capability: Loyalty program data (loyalty card / unit of work) for loyalty-with-payment tests.: 103<br>• Segment 123 SME decision: SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized' (MasterCard Token / DSRP / Visa TAVV), making Segment 123 re…: 65<br><br>**SME notes in the TCs** (`conformance_notes`): *"EMV AID for MASTERCARD FLEET pending SME (SME-EMV-01)"* (176 TCs)<br><br>**Effect:** the run set is generated and validated, but almost none of it can be executed yet.<br><br>**Action:** the SME answers the open mapping questions (unblocks the `pending_sme` TCs), the client supplies the awaited values (rows 26-29), and the generator rechecks the blocked TCs.

</td>
<td align="left" valign="top">

**Test case:** **TC-013882** (BR4_TS11_TC1), a `ready` TC<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Required field Terminal Identifier omitted → declined"*<br>**Goal:** Required field Terminal Identifier omitted<br>**File:** `TD-TC-013882.json`, status `ready`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `075`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `3` + `080`<br>• **Account Number** = **`5569613935455362`**<br>• **Card Discretionary Block Data** = **`32071018382205900812`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **empty**<br><br>**Step 3: Segment 101 (Fleet), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Segment 102 (Product Code), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Segment 111 (Variable Information), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Why it is ready.**<br>• `status` = `ready` ✅ - the only status that can run as delivered<br>• Test type: `Single rule broken`, polarity `Negative`; `scenario_status` = `valid`<br>• `awaiting_inputs`: none - no client value to wait for ✅<br>• Contrast: the BR's first happy path TC-013349 is `needs_client_input`, awaiting *"Terminal Identifier of merchant M01 registered with the host (merchants.json terminal_id); JX41894821001 is a same-layout generated value"* ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r31"></a>31

</td>
<td align="left" valign="top">

**555 TCs** affected; **839 findings** (no test-data change for the rejected examples)<br>Validator rule → findings / TCs:<br>• `FIELD_78` (D-09/D-11) → 807 / 555<br>• `FIELD_105_13` (D-11) → 32 / 32

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(rules written for MasterCard Credit)

</td>
<td align="left" valign="top">

**The validator applies MasterCard Credit rules to this fleet BR, so these findings do not fit the card family under test.**<br><br>Validator result of this BR: FAIL 555 of 559 TCs (MasterCard Credit itself: FAIL 34 of 839). The rules concerned:<br>• **`FIELD_78`** expects Prompt Code card type 020 (Credit) on every request (row 32)<br>• **`FIELD_105_13`** expects the CC (MasterCard / Visa) bucket on every Totals Request (row 33)<br><br>**Review:** the AI review rejected the reviewed example of each rule (rows named above). The other findings of the same rules were not reviewed one by one; they stay listed in the easy-read sheet. This is a validator limitation, not proof that every listed request is correct.<br><br>**Action (framework owners):** make these rules network-aware before the next run. **Don't raise them as test-data defects** without checking the card family's own rules.

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** network-specific validation<br><br>**Step 1: Which rules?** The 2 validator rules in column 2. ⚠️<br><br>**Step 2: What was checked.** One reviewed example per rule, rejected with the evidence in its own row.<br><br>**Step 3: What is missing.** The other findings of those rules were not reviewed one by one.<br><br>**Step 4: Action.** Read the rows named in the description, then check the remaining TCs of a rule only if the rule is made network-aware.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r32"></a>32

</td>
<td align="left" valign="top">

**2 reviewed TCs**<br>TC-013361 → TD-TC-013361.step1.purchase.json, TD-TC-013361.step2.reversal.json (REJECTED `0ecdb8c2`)<br>TC-013349 → TD-TC-013349.json (REJECTED `abd43ccc`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (553):**<br>TC-013350 to TC-013360 (11 TCs)<br>TC-013362 to TC-013427 (66 TCs)<br>TC-013429 to TC-013432 (4 TCs)<br>TC-013435 to TC-013439 (5 TCs)<br>TC-013441 to TC-013467 (27 TCs)<br>TC-013469 to TC-013472 (4 TCs)<br>TC-013475 to TC-013479 (5 TCs)<br>TC-013481 to TC-013500 (20 TCs)<br>TC-013502 to TC-013505 (4 TCs)<br>TC-013508 to TC-013512 (5 TCs)<br>TC-013514 to TC-013529 (16 TCs)<br>TC-013531 to TC-013534 (4 TCs)<br>TC-013536 to TC-013539 (4 TCs)<br>TC-013542 to TC-013546 (5 TCs)<br>TC-013548 to TC-013563 (16 TCs)<br>TC-013565 to TC-013569 (5 TCs)<br>TC-013571 to TC-013574 (4 TCs)<br>TC-013577 to TC-013593 (17 TCs)<br>TC-013595 to TC-013602 (8 TCs)<br>TC-013604 to TC-013607 (4 TCs)<br>TC-013610 to TC-013614 (5 TCs)<br>TC-013616 to TC-013783 (168 TCs)<br>TC-013785 to TC-013831 (47 TCs)<br>TC-013833 to TC-013884 (52 TCs)<br>TC-013886, TC-013889, TC-013890, TC-013896, TC-013897<br>TC-013899 to TC-013940 (42 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-09`, `D-11`

</td>
<td align="left" valign="top">

**The card type belongs to this card family; 020 Credit is not required.**<br><br>The validator expects Prompt Code card type 020 (Credit) on every request; Appendix E-2b lists the sent card type in the network's own card family (debit, EBT, fleet, proprietary, stored value, check, loyalty).<br><br>**Conclusion:** An Appendix E-2b financial card type of the fleet card family (080 is listed as '080 MasterCard® fleet Fleet'); not 020 Credit<br><br>**Specification check:**<br>
**compendium p.275** [AI review]: "080 MasterCard® fleet Fleet" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=275>)<br><br>
**Recorded reviews:** `0ecdb8c2` · `abd43ccc`; **REJECTED** 2; confidence `high` 2<br>**Detailed report:** [technical sheet, AI review](<MasterCard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 2](<MasterCard_Fleet_Defect_Demo_Sheet.md#d2>) · [technical sheet, Defect 7](<MasterCard_Fleet_Defect_Demo_Sheet.md#d7>) · [easy-read card 6](<MasterCard_Fleet_Defect_Sheet_Easy_Read.md#p6>) · [easy-read card 11](<MasterCard_Fleet_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013361** (BR4_TS1_TC18)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-013361.step1.purchase.json`, `TD-TC-013361.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 100 -> PromptCode -> CardType`<br><br>**Step 2: What the test data sends / setup.** `0080 (card type 080)` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-013361.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a MasterCard Fleet test and Appendix E-2b lists 080 as a financial Prompt Code card type of the fleet card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** An Appendix E-2b financial card type of the fleet card family (080 is listed as '080 MasterCard® fleet Fleet'); not 020 Credit

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r33"></a>33

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-013377 → TD-TC-013377.step1.purchase.json, TD-TC-013377.step2.totals.json (REJECTED `274d4bdb`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (31):**<br>TC-013415, TC-013451, TC-013491, TC-013524, TC-013558, TC-013591<br>TC-013626, TC-013643, TC-013644, TC-013659, TC-013660, TC-013675<br>TC-013676, TC-013688, TC-013689, TC-013701, TC-013702, TC-013714<br>TC-013715, TC-013727, TC-013728, TC-013740, TC-013741, TC-013745<br>TC-013749, TC-013753, TC-013756, TC-013759, TC-013762, TC-013765<br>TC-013768<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-11`

</td>
<td align="left" valign="top">

**The totals card label matches this card family; the CC bucket does not apply.**<br><br>The validator expects the CC bucket of a MasterCard Credit card on every Totals Request; Section 9.2 lists the category that the reviewed label names (AO, TE, DS, DB, FL, PR, CK, EF).<br><br>**Conclusion:** 'FL' (Section 9.2 category of this flow), as sent<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.69** (printed 9-7) [AI review]: "FL Fleet" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=69>)<br><br>
**Recorded reviews:** `274d4bdb`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<MasterCard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 7](<MasterCard_Fleet_Defect_Demo_Sheet.md#d7>) · [easy-read card 12](<MasterCard_Fleet_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013377** (BR4_TS1_TC34)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-013377.step1.purchase.json`, `TD-TC-013377.step2.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 105 -> CardLabel`<br><br>**Step 2: What the test data sends / setup.** `'FL'` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-013377.step1.purchase.json, TD-TC-013377.step2.totals.json. The totals request (line 20) uses the 'FL' category and fleet card transactions, which Section 9.2 groups under 'FL'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** 'FL' (Section 9.2 category of this flow), as sent

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r34"></a>34

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-013882 → TD-TC-013882.json (REJECTED `799dd121`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (26):**<br>TC-013362 → TD-TC-013362.step1.purchase.json, TD-TC-013362.step2.reversal.json<br>TC-013364 → TD-TC-013364.step1.purchase.json, TD-TC-013364.step2.timeout-reversal.json<br>TC-013399 → TD-TC-013399.step1.purchase.json, TD-TC-013399.step2.reversal.json<br>TC-013401 → TD-TC-013401.step1.purchase.json, TD-TC-013401.step2.timeout-reversal.json<br>TC-013436 → TD-TC-013436.step1.purchase.json, TD-TC-013436.step2.reversal.json<br>TC-013438 → TD-TC-013438.step1.purchase.json, TD-TC-013438.step2.timeout-reversal.json<br>TC-013476 → TD-TC-013476.step1.purchase.json, TD-TC-013476.step2.reversal.json<br>TC-013478 → TD-TC-013478.step1.purchase.json, TD-TC-013478.step2.timeout-reversal.json<br>TC-013509 → TD-TC-013509.step1.purchase.json, TD-TC-013509.step2.reversal.json<br>TC-013511 → TD-TC-013511.step1.purchase.json, TD-TC-013511.step2.timeout-reversal.json<br>TC-013543 → TD-TC-013543.step1.purchase.json, TD-TC-013543.step2.reversal.json<br>TC-013545 → TD-TC-013545.step1.purchase.json, TD-TC-013545.step2.timeout-reversal.json<br>TC-013578 → TD-TC-013578.step1.purchase.json, TD-TC-013578.step2.reversal.json<br>TC-013580 → TD-TC-013580.step1.purchase.json, TD-TC-013580.step2.timeout-reversal.json<br>TC-013611 → TD-TC-013611.step1.purchase.json, TD-TC-013611.step2.reversal.json<br>TC-013613 → TD-TC-013613.step1.purchase.json, TD-TC-013613.step2.timeout-reversal.json<br>TC-013635 → TD-TC-013635.step1.auth-only.json, TD-TC-013635.step2.completion.json<br>TC-013651 → TD-TC-013651.step1.auth-only.json, TD-TC-013651.step2.completion.json<br>TC-013669 → TD-TC-013669.step1.auth-only.json, TD-TC-013669.step2.completion.json<br>TC-013682 → TD-TC-013682.step1.auth-only.json, TD-TC-013682.step2.completion.json<br>TC-013695 → TD-TC-013695.step1.auth-only.json, TD-TC-013695.step2.completion.json<br>TC-013708 → TD-TC-013708.step1.auth-only.json, TD-TC-013708.step2.completion.json<br>TC-013721 → TD-TC-013721.step1.auth-only.json, TD-TC-013721.step2.completion.json<br>TC-013734 → TD-TC-013734.step1.auth-only.json, TD-TC-013734.step2.completion.json<br>TC-013883 → TD-TC-013883.json<br>TC-013898 → TD-TC-013898.json

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`C-07`

</td>
<td align="left" valign="top">

**The 'different terminal' is an environment value, not a test-data defect.**<br><br>The second terminal of a different-terminal test is generated; the recorded BA/dev decision classes it as an environment value assigned by BUYPASS. Where Segment 100 is deliberately omitted there is no terminal at all.<br><br>**Conclusion:** Do not infer a different generated terminal from an omitted segment<br><br>
**Recorded reviews:** `799dd121`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<MasterCard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 9](<MasterCard_Fleet_Defect_Demo_Sheet.md#d9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013882** (BR4_TS11_TC1)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Required field Terminal Identifier omitted → declined"*<br>**Goal:** Required field Terminal Identifier omitted<br>**File:** `TD-TC-013882.json`, status `ready`<br><br>**Step 1: What the TC carries.** `Segment 100 -> TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `Segment 100 omitted; no TerminalIdentifier` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened TD-TC-013882.json. The negative objective (Required field Terminal Identifier omitted) does not set a different terminal; the finding's empty value comes from that design, not from an unregistered terminal. The recorded C-07 filter also treats the generated terminal as an environment value, not a test-data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** Do not infer a different generated terminal from an omitted segment

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r35"></a>35

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-013883 → TD-TC-013883.json (REJECTED `735f1153`)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`C-03`

</td>
<td align="left" valign="top">

**The 'ready' status is not affected by the generated or deliberately malformed terminal.**<br><br>The status is questioned only because of the Terminal Identifier, which is either the generated environment value or the deliberate violation of the test.<br><br>**Conclusion:** No change: the terminal is an environment value or the deliberate violation of the test<br><br>
**Recorded reviews:** `735f1153`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<MasterCard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013883** (BR4_TS17_TC1)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return Terminal Identifier one byte over its documented maximum length (22) → declined"*<br>**Goal:** Terminal Identifier one byte over its documented maximum length (22)<br>**File:** `TD-TC-013883.json`, status `ready`<br><br>**Step 1: What the TC carries.** `Test case status vs Segment 100 -> TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `status ready; TerminalIdentifier AAAAAAAAAAAAAAAAAAAAAAA` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened the definition, TD-TC-013883.json and the sidecar. The negative objective is 'Terminal Identifier one byte over its documented maximum length (22)': the Terminal Identifier 'AAAAAAAAAAAAAAAAAAAAAAA' is the intentionally malformed value under test, not a generated valid terminal that needs registration, and the recorded C-03 filter applies.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** No change: the terminal is an environment value or the deliberate violation of the test

</td>
</tr>
</tbody>
</table>
