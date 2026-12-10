# Run Set 27-11-2026: Defect Sheet (BR39 Car Care Proprietary, ATL105 2026-4)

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

[`65_BR_dump_27_11\car_care_proprietary\test_cases\test_cases.jsonl`](<../../../../../../../Downloads/65_BR_dump_27_11/car_care_proprietary/test_cases/test_cases.jsonl>) (373 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

[`65_BR_dump_27_11\car_care_proprietary\test_data`](<../../../../../../../Downloads/65_BR_dump_27_11/car_care_proprietary/test_data>) (663 files)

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

`atl105-full-generated-db9aadc343` (business requirement **BR39**, Proprietary card family; generator run `20261127T140204857886Z`, state `CANDIDATE`, dimension mapping `candidate`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

[Car_Care_Proprietary_Defect_Demo_Sheet.md](<Car_Care_Proprietary_Defect_Demo_Sheet.md>) (technical sheet) · [Car_Care_Proprietary_Defect_Sheet_Easy_Read.md](<Car_Care_Proprietary_Defect_Sheet_Easy_Read.md>) (easy-read sheet)

</td>
</tr>
<tr>
<td align="left" valign="top">

Validation

</td>
<td align="left" valign="top">

`atl105_kb.py validate-run`, run key `car_care_proprietary:main:20261130-171749-884045`: BLOCKED 1 · FAIL 372; AI review: 31 recorded results (NEEDS_SME 16 · REJECTED 6 · COMPLIANT 5 · CONFIRMED 4); `finalize` citation problems: 0

</td>
</tr>
</tbody>
</table>

**How to read the example test data:** a test-data file is the request message sent to BUYPASS. It is built from **segments** (numbered blocks such as **Segment 100** Standard Message, **Segment 111** Variable Information and **Segment 130** EMV chip data). **Segment 111** holds small **tables**. Each table has a **Table ID** (`VariableInformationIndicator`), a **Length** (`VariableInformationLength`) and the **Data** (`VariableInformation`). The test data of this BR uses **Segment 100** Standard Message, **Segment 105** Totals, **Segment 111** Variable Information. The **Prompt Code** is the transaction type (Appendix G) plus the card type (Appendix E-2b); a **Totals Request** is **Segment 105** with one bucket per **Card Label**.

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

5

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

9-21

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

22-26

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

**Coverage of the main report:** every section of [Car_Care_Proprietary_Defect_Demo_Sheet.md](<Car_Care_Proprietary_Defect_Demo_Sheet.md>) and every card of [Car_Care_Proprietary_Defect_Sheet_Easy_Read.md](<Car_Care_Proprietary_Defect_Sheet_Easy_Read.md>) has a row here.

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

§ Purpose and scope: readiness of the 373 TCs (373 `pending_sme`)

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

§ Defect 1: Follow-on steps send the keyed card's expiry as MMYY instead of YYMM (`D-16`; 80 TCs)

</td>
<td align="left" valign="top">

10

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 2: Other negative tests that break a second rule besides the one under test (`D-09`; 103 TCs)

</td>
<td align="left" valign="top">

2, 4, 23-24

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 3: Totals Request does not match the transactions of the flow (`D-01`; 22 TCs)

</td>
<td align="left" valign="top">

1

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 4: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready (`I-01`; 372 TCs)

</td>
<td align="left" valign="top">

18

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 5: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) (`D-11`; 269 TCs)

</td>
<td align="left" valign="top">

3, 23-25

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 6: 'Different terminal' negative tests use a terminal BUYPASS does not know (`C-07`; 31 TCs)

</td>
<td align="left" valign="top">

26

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

§ Defect 8: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (`I-12`; 373 TCs)

</td>
<td align="left" valign="top">

20

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 9: Expiry format for stored credentials (entry mode 10) not stated (`S-01`; 68 TCs)

</td>
<td align="left" valign="top">

13

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 10: Totals Request device versions are generated placeholders (`I-05`; 50 TCs)

</td>
<td align="left" valign="top">

19

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 11: Totals: Authorization Only (AO) bucket after the flow (`S-02`; 8 TCs)

</td>
<td align="left" valign="top">

14

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 12: Expected Response Code not stated for a step, or several codes accepted (`C-04`; 136 TCs)

</td>
<td align="left" valign="top">

9

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 13: Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts (`S-06`; 6 TCs)

</td>
<td align="left" valign="top">

16

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 14: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (`Q-03`; 22 TCs)

</td>
<td align="left" valign="top">

5

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Not defects (shown so they are not raised again)

</td>
<td align="left" valign="top">

No defect row: 1 × Information, 3 × Intended violation of a negative test (correct), 1 × AI validator rule not applicable - value checked and correct in the sheet's examples; validator groups `INFO` 210 TC findings, `N-01` 68 TC findings, `V-01` 37 TC findings (N-01 = intended violation of a negative test, INFO = information, V-01 = rule not applicable)

</td>
</tr>
<tr>
<td align="left" valign="top">

§ AI review (Copilot): 31 recorded results

</td>
<td align="left" valign="top">

NEEDS_SME 16 (rows 9-17); REJECTED 6 (rows 23-26); COMPLIANT 5 (no defect; listed in the technical sheet); CONFIRMED 4 (rows 1-2, 20)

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

Easy-read card 3: Follow-on steps send the keyed card's expiry as MMYY instead of YYMM (`D-16`)

</td>
<td align="left" valign="top">

10

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 4: Prompt Code is not valid (Other negative tests that break a second rule besides the one under test) (`D-09`)

</td>
<td align="left" valign="top">

23

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 5: The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test) (`D-09`)

</td>
<td align="left" valign="top">

24

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 6: Table 005 value is not valid (Other negative tests that break a second rule besides the one under test) (`D-09`)

</td>
<td align="left" valign="top">

4

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 7: Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

23

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 8: The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

24

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 9: Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

25

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 10: Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

3

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 11: Expected Response Code not stated for a step, or several codes accepted (`C-04`)

</td>
<td align="left" valign="top">

9

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 12: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (`Q-03`)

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

**22 TCs**<br>TC-028362 → TD-TC-028362.step1.auth-only.json, TD-TC-028362.step2.completion.json, TD-TC-028362.step3.totals.json<br>TC-028363 → TD-TC-028363.step1.auth-only.json, TD-TC-028363.step2.totals.json<br>TC-028375 → TD-TC-028375.step1.auth-only.json, TD-TC-028375.step2.completion.json, TD-TC-028375.step3.totals.json<br>TC-028376 → TD-TC-028376.step1.auth-only.json, TD-TC-028376.step2.totals.json<br>TC-028388 → TD-TC-028388.step1.auth-only.json, TD-TC-028388.step2.completion.json, TD-TC-028388.step3.totals.json<br>TC-028389 → TD-TC-028389.step1.auth-only.json, TD-TC-028389.step2.totals.json<br>TC-028401 → TD-TC-028401.step1.auth-only.json, TD-TC-028401.step2.completion.json, TD-TC-028401.step3.totals.json<br>TC-028402 → TD-TC-028402.step1.auth-only.json, TD-TC-028402.step2.totals.json<br>TC-028414 → TD-TC-028414.step1.auth-only.json, TD-TC-028414.step2.completion.json, TD-TC-028414.step3.totals.json<br>TC-028415 → TD-TC-028415.step1.auth-only.json, TD-TC-028415.step2.totals.json<br>TC-028426 → TD-TC-028426.step1.auth-only.json, TD-TC-028426.step2.completion.json, TD-TC-028426.step3.totals.json<br>TC-028427 → TD-TC-028427.step1.auth-only.json, TD-TC-028427.step2.totals.json<br>TC-028435 → TD-TC-028435.step1.moto-auth-only.json, TD-TC-028435.step2.completion.json, TD-TC-028435.step3.totals.json<br>TC-028436 → TD-TC-028436.step1.moto-auth-only.json, TD-TC-028436.step2.totals.json<br>TC-028448 → TD-TC-028448.step1.moto-auth-only.json, TD-TC-028448.step2.completion.json, TD-TC-028448.step3.totals.json<br>TC-028449 → TD-TC-028449.step1.moto-auth-only.json, TD-TC-028449.step2.totals.json<br>TC-028458 → TD-TC-028458.step1.return.json, TD-TC-028458.step2.void-return.json, TD-TC-028458.step3.totals.json<br>TC-028467 → TD-TC-028467.step1.return.json, TD-TC-028467.step2.void-return.json, TD-TC-028467.step3.totals.json<br>TC-028476 → TD-TC-028476.step1.return.json, TD-TC-028476.step2.void-return.json, TD-TC-028476.step3.totals.json<br>TC-028485 → TD-TC-028485.step1.return.json, TD-TC-028485.step2.void-return.json, TD-TC-028485.step3.totals.json<br>TC-028494 → TD-TC-028494.step1.return.json, TD-TC-028494.step2.void-return.json, TD-TC-028494.step3.totals.json<br>TC-028502 → TD-TC-028502.step1.return.json, TD-TC-028502.step2.void-return.json, TD-TC-028502.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(The final totals do not add up the approved transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**The final totals do not add up the approved transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Why (AI review):** Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation.<br><br>**Review:** ❌ confirmed by the AI review on TC-028362 (result `73b18605`, high confidence); the other 21 listed TCs carry the same validator finding and were not reviewed one by one.<br><br>**Fix:** count 00001, amount 00001500, grand total 00001500 for this flow<br><br>**Specification check:**<br>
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
**Detailed report:** [easy-read card 2](<Car_Care_Proprietary_Defect_Sheet_Easy_Read.md#p2>) · [technical sheet, Defect 3](<Car_Care_Proprietary_Defect_Demo_Sheet.md#d3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028362** (BR39_TS9_TC10)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-028362.step1.auth-only.json`, `TD-TC-028362.step2.completion.json`, `TD-TC-028362.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-028362.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `3` + `050`<br>• **Account Number** = **`5568834866167989`**<br>• **Card Discretionary Block Data** = **`27101015304342657210`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-028362.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5568834866167989`**<br>• **Card Discretionary Block Data** = **`2710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`09K9KW`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-028362.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Card Label** = **`PR  `**<br>• **Card Type Total Count** = **`00001`** ✅ (matches the expected value)<br>• **Card Type Total Amount** = **`00000000`** ❌<br>• **Grand Total** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-028362.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/car_care_proprietary/test_data/TD-TC-028362.step3.totals.json#L5) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r2"></a>2

</td>
<td align="left" valign="top">

**1 TC**<br>TC-028564 → TD-TC-028564.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(A negative test also leaves out Table 030, a second violation)<br>`D-09`

</td>
<td align="left" valign="top">

**A negative test also leaves out Table 030, a second violation.**<br><br>This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions.<br><br>**Why (AI review):** Opened TD-TC-028564.json and its sidecar. The step is a credential-on-file transaction (entry mode 10) and sends no Table 030; the negative objective ('Required field Sequence Number sent empty') targets another rule, so the missing table is a second violation.<br><br>**Review:** ❌ confirmed by the AI review on TC-028564 (result `20c1b656`, high confidence).<br><br>**Fix:** Table 030 (10 characters) for the certified terminal<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.561** (printed Appendix I-19), Appendix I. Variable Information Data Layouts - POS Condition Code (Table 030): "Required for all EMV transactions, all internet based transactions (Ex: Mobile Commerce, ecommerce and In App), and all Credential on File transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=561)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)<br>
**ATL105 2026-3, PDF p.561** (printed Appendix I-19): definition of Table 030 POS Condition Code (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=561)<br>
**VARINFO-RULE-044** (compendium p.258) [AI review]: "EMV, internet (mCommerce, eCommerce, In-App) or COF txn → Table 030 present, 10 chars" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=258)<br>
**VARINFO-RULE-044** (compendium p.258): "EMV, internet (mCommerce, eCommerce, In-App) or COF txn → Table 030 present, 10 chars pI-19" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=258)<br>
**Compendium p.232**: Table 030 POS Condition Code, the table in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=232)<br><br>
**Detailed report:** [easy-read card 1](<Car_Care_Proprietary_Defect_Sheet_Easy_Read.md#p1>) · [technical sheet, Defect 2](<Car_Care_Proprietary_Defect_Demo_Sheet.md#d2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028564** (BR39_TS21_TC1)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Credential on File Merchandise Return Required field Sequence Number sent empty → declined"*<br>**Goal:** Required field Sequence Number sent empty<br>**File:** `TD-TC-028564.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `066`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `7` + `050`<br>• **Account Number** = **`5568110831054754`**<br>• **Card Discretionary Block Data** = **`0327`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ❌<br>• **Actual** = `tables sent: 005, 031` ❌<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-028564.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/car_care_proprietary/test_data/TD-TC-028564.json#L27) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r3"></a>3

</td>
<td align="left" valign="top">

**3 TCs**<br>TC-028171 → TD-TC-028171.json<br>TC-028571 → TD-TC-028571.json<br>TC-028577 → TD-TC-028577.json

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
**Detailed report:** [easy-read card 10](<Car_Care_Proprietary_Defect_Sheet_Easy_Read.md#p10>) · [technical sheet, Defect 5](<Car_Care_Proprietary_Defect_Demo_Sheet.md#d5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028171** (BR39_TS1_TC29)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-028171.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `S` + `050`<br>• **Account Number** = **`5532938168623319`**<br>• **Card Discretionary Block Data** = **`3002`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **empty** ⚠️<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What the checker reports.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-028171.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/car_care_proprietary/test_data/TD-TC-028171.json#L23) → Standard Message Data Segment (Segment 100) → `ApprovalNumber`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r4"></a>4

</td>
<td align="left" valign="top">

**1 TC**<br>TC-028566 → TD-TC-028566.json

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
**Detailed report:** [easy-read card 6](<Car_Care_Proprietary_Defect_Sheet_Easy_Read.md#p6>) · [technical sheet, Defect 2](<Car_Care_Proprietary_Defect_Demo_Sheet.md#d2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028566** (BR39_TS89_TC1)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary SAMPLE Petroleum POS Magnetic Stripe Merchandise Return Required field Prompt Code omitted → declined"*<br>**Goal:** Required field Prompt Code omitted<br>**File:** `TD-TC-028566.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `084`.**<br>• **Information Byte** = **`0`**<br>• **Account Number** = **`5568332911236321`**<br>• **Card Discretionary Block Data** = **`30091019273706283710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`KC47645707001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `026`.** ⚠️<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What the checker reports.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Check by hand:** step 1, [TD-TC-028566.json line 24](../../../../../../../Downloads/65_BR_dump_27_11/car_care_proprietary/test_data/TD-TC-028566.json#L24) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r5"></a>5

</td>
<td align="left" valign="top">

**22 TCs**<br>TC-028141 → TD-TC-028141.json<br>TC-028147 → TD-TC-028147.json<br>TC-028155 → TD-TC-028155.json<br>TC-028173 → TD-TC-028173.json<br>TC-028179 → TD-TC-028179.json<br>TC-028187 → TD-TC-028187.json<br>TC-028203 → TD-TC-028203.json<br>TC-028209 → TD-TC-028209.json<br>TC-028217 → TD-TC-028217.json<br>TC-028233 → TD-TC-028233.json<br>TC-028239 → TD-TC-028239.json<br>TC-028247 → TD-TC-028247.json<br>TC-028263 → TD-TC-028263.json<br>TC-028269 → TD-TC-028269.json<br>TC-028277 → TD-TC-028277.json<br>TC-028293 → TD-TC-028293.json<br>TC-028299 → TD-TC-028299.json<br>TC-028307 → TD-TC-028307.json<br>TC-028564 → TD-TC-028564.json<br>TC-028565 → TD-TC-028565.json<br>TC-028566 → TD-TC-028566.json<br>TC-028567 → TD-TC-028567.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 quote cited in the test case is not word for word on its page)<br>`Q-03`

</td>
<td align="left" valign="top">

**The ATL105 quote cited in the test case is not word for word on its page.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [easy-read card 12](<Car_Care_Proprietary_Defect_Sheet_Easy_Read.md#p12>) · [technical sheet, Defect 14](<Car_Care_Proprietary_Defect_Demo_Sheet.md#d14>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028141** (BR39_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-028141.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5560875636509370`**<br>• **Card Discretionary Block Data** = **`29101011149763033110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What the checker reports.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](../../../../../../../Downloads/65_BR_dump_27_11/car_care_proprietary/test_cases/test_cases.jsonl#L2)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r6"></a>6

</td>
<td align="left" valign="top">

**No TC exists** for these codes<br>Source: `car_care_proprietary\test_cases\coverage_report.json` →<br>• `dimension_codes.transaction_type.missing` = `4`, `5`<br>• `dimension_codes.card_type.missing` = `051`, `052`, `055`, `056`, `057`, `058`, `061`, `064`, `072`, `075`, `077`, `084`, `085`, `090`<br>• `dimension_codes.entry_mode.missing` = `80`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(spec values never tested)

</td>
<td align="left" valign="top">

**Transaction types `4`, `5` and card types `051`, `052`, `055`, `056`, `057`, `058`, `061`, `064`, `072`, `075`, `077`, `084`, `085`, `090` and POS entry mode `80` are expected but never used by a positive test case.**<br><br>The generator's own coverage report lists, per dimension, the codes it **expects** for this BR and the codes that appear **in a positive** test:<br>• **Transaction types** (Appendix G, compendium p.276): expects 8, positive tests use 6; missing: **`4`** = *Customer-activated Purchase/Capture Customer-activated purchase completion*; **`5`** = *Customer-activated Authorization Only Customer-activated authorization only (no draft capture)*<br>• **Card types** (Appendix E-2b, compendium p.274): expects 15, positive tests use 1; missing: **`051`** = *Shell Proprietary*; **`052`** = *ExxonMobil Proprietary Proprietary*; **`055`** = *Valero UCC Proprietary*; **`056`** = *Generic proprietary Proprietary*; **`057`** = *Sohio/Gulf Proprietary*; **`058`** = *Cenex Proprietary*; **`061`** = *Car Care One Proprietary*; **`064`** = *Tesoro Petroleum Corporation Proprietary*; **`072`** = *Tesoro UCC Proprietary*; **`075`** = *Citgo fleet Proprietary*; **`077`** = *Unocal Proprietary*; **`084`** = *Sinclair® Proprietary*; **`085`** = *Sunoco Proprietary*; **`090`** = *Conoco Proprietary*<br>• **POS entry modes** (Appendix J, compendium p.280): expects 8, positive tests use 7; missing: **`80`** = *Chip card capable – unaltered track data read (contact EMV fallback to swiped)*<br><br>**Effect:** if the host mishandles these values, no positive test of this BR would catch it.<br><br>**Fix:** add at least one happy-path TC per missing code, or record an SME decision that the code is out of scope for this BR.

</td>
<td align="left" valign="top">

**Reference test case:** **TC-028140** (BR39_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Why this one:** it is the BR's first happy path; a test for a missing code would be this message with only that code changed.<br>**File:** `TD-TC-028140.step1.purchase.json`, `TD-TC-028140.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-028140.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5563573349877997`**<br>• **Card Discretionary Block Data** = **`28081017329533848810`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`033`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br><br>**Step 2 file: `TD-TC-028140.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5563573349877997`**<br>• **Card Discretionary Block Data** = **`2808`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`2BL63T`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br><br>**What is missing.** no positive TC uses transaction types `4`, `5` (coverage report `in_a_positive` = `0`, `3`, `6`, `7`, `A`, `B`); no positive TC uses card types `051`, `052`, `055`, `056`, `057`, `058`, `061`, `064`, `072`, `075`, `077`, `084`, `085`, `090` (coverage report `in_a_positive` = `050`); no positive TC uses POS entry modes `80` (coverage report `in_a_positive` = `01`, `02`, `10`, `79`, `82`, `90`, `91`) ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r7"></a>7

</td>
<td align="left" valign="top">

**40 scenarios with no test cases** (no TD files exist)<br>• 20 × `@SUPERMARKET-ATTENDED`<br>• 20 × `@UTILITIES-ATTENDED`<br>Source: `car_care_proprietary\test_cases\coverage_report.json` → `scenarios.without_test_cases`; `skips_by_reason`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(scenarios deferred / skipped)

</td>
<td align="left" valign="top">

**40 of the 98 planned scenarios (41%) produced no test cases.**<br><br>A **scenario** is a combination of card program, transaction, entry mode and merchant context. The generator planned **98** for this BR and built test cases for **58**.<br><br>**Why the others are missing:**<br>• **20 scenarios**: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **20 scenarios**: *"deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br><br>**Effect:** whole merchant contexts are untested until the SME decides.<br><br>**Fix:** get the SME decision on the deferred contexts, then regenerate.

</td>
<td align="left" valign="top">

**Example scenario (no test data):** **`TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED`**<br><br>**Step 1: Is there a TC?** No. The coverage report lists it under `scenarios.without_test_cases`, so no `TD-TC-…json` file exists.<br><br>**Step 2: Why not?** The coverage report gives the reason: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*.<br><br>**Step 3: Action.** The SME decides on the context → the generator regenerates → TCs and TDs are created.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r8"></a>8

</td>
<td align="left" valign="top">

**All 373 TCs** (rules are only checked inside other tests)<br>Source: `car_care_proprietary\test_cases\coverage_report.json` → `rules`:<br>• `linked_request_rules` = **179**<br>• `tested_by_own_test_case` = **0**<br>• `referenced_on_happy_paths` = **179**<br>• `response_check_rules` = **8**

</td>
<td align="left" valign="top">

**Coverage gap**<br>(no dedicated test per spec rule)

</td>
<td align="left" valign="top">

**None of the 179 request rules has its own dedicated test case.**<br><br>The generator linked **179** spec rules to the request messages of this BR. `referenced_on_happy_paths` = 179: they are checked as side conditions inside happy-path tests, and `tested_by_own_test_case` = **0**. This BR has 104 negative / boundary TCs (`negative_share` = 0.279).<br><br>**Effect:** a happy path proves that a correct message is accepted; it does not prove that a wrong one is rejected.<br><br>**Fix:** treat the rule coverage as indirect only, and add focused negative TCs for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry), each breaking **one** rule.

</td>
<td align="left" valign="top">

**Example test case:** **TC-028140** (BR39_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**File:** `TD-TC-028140.step1.purchase.json`, `TD-TC-028140.step2.reversal.json`<br><br>**Step 1: What the TC carries.** **13 `rule_checks`**, for example:<br>• **`LEG-TXN-TYPE`**: Prompt Code positions 1-1 must be in `0` (*Appendix G Transaction Type of the leg (element 78 p.400-401)*); sent `0` ✅<br>• **`LEG-CARD-TYPE`**: Prompt Code positions 2-4 must be in `050` (*Appendix E card type (element 78 p.400-401)*); sent `050` ✅<br>• **`LEG-ENTRY-MODE`**: Table 005 positions 1-2 must be in `90` (*Appendix J PAN Entry Mode (Table 005 positions 1-2, p.638; follow-on 90 → 02)*); sent `90` ✅<br><br>**Step 2: What this proves.** Only that a **correct** value is accepted.<br><br>**Step 3: What is missing.** The coverage report counts `tested_by_own_test_case` = 0: no TC was built to break one of these rules on its own and expect the decline.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r9"></a>9

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-028140 → TD-TC-028140.step1.purchase.json, TD-TC-028140.step2.reversal.json (NEEDS_SME `2a99c19e`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (135):**<br>TC-028159 to TC-028161 (3 TCs)<br>TC-028163 to TC-028166 (4 TCs)<br>TC-028171<br>TC-028191 to TC-028193 (3 TCs)<br>TC-028195 to TC-028198 (4 TCs)<br>TC-028221 to TC-028223 (3 TCs)<br>TC-028225 to TC-028228 (4 TCs)<br>TC-028251 to TC-028253 (3 TCs)<br>TC-028255 to TC-028258 (4 TCs)<br>TC-028279 to TC-028281 (3 TCs)<br>TC-028283 to TC-028286 (4 TCs)<br>TC-028311 to TC-028313 (3 TCs)<br>TC-028315 to TC-028318 (4 TCs)<br>TC-028323<br>TC-028330 to TC-028335 (6 TCs)<br>TC-028345 to TC-028350 (6 TCs)<br>TC-028358, TC-028359, TC-028371, TC-028372, TC-028384, TC-028385<br>TC-028397, TC-028398, TC-028410, TC-028411, TC-028422, TC-028423<br>TC-028452 to TC-028459 (8 TCs)<br>TC-028462 to TC-028468 (7 TCs)<br>TC-028471 to TC-028477 (7 TCs)<br>TC-028480 to TC-028486 (7 TCs)<br>TC-028489 to TC-028495 (7 TCs)<br>TC-028497 to TC-028503 (7 TCs)<br>TC-028506, TC-028507, TC-028510, TC-028511, TC-028514, TC-028515<br>TC-028518, TC-028519, TC-028522, TC-028523, TC-028525, TC-028526<br>TC-028535, TC-028538, TC-028541, TC-028544, TC-028547<br>TC-028559 to TC-028563 (5 TCs)<br>TC-028571, TC-028577<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`C-04`

</td>
<td align="left" valign="top">

**The test case accepts several response codes or leaves the expected code open.**<br><br>The definition accepts more than one Response Code (or none) for a step. Without a verified single code the test cannot fail for the right reason; the code must come from BUYPASS or a reference run.<br><br>**Action:** An operation-specific Response Code oracle<br><br>
**Recorded reviews:** `2a99c19e`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Car_Care_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 12](<Car_Care_Proprietary_Defect_Demo_Sheet.md#d12>) · [easy-read card 11](<Car_Care_Proprietary_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028140** (BR39_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-028140.step1.purchase.json`, `TD-TC-028140.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Expected Response Code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-028140.step1.purchase.json, TD-TC-028140.step2.reversal.json. ⚠️<br><br>**Step 4: Action.** An operation-specific Response Code oracle

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r10"></a>10

</td>
<td align="left" valign="top">

**1 reviewed TC** (2 results)<br>TC-028213 → TD-TC-028213.step1.purchase.json, TD-TC-028213.step2.reversal.json (NEEDS_SME `528dc224`, NEEDS_SME `2b998f1f`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (79):**<br>TC-028214 to TC-028216 (3 TCs)<br>TC-028221 to TC-028228 (8 TCs)<br>TC-028243 to TC-028246 (4 TCs)<br>TC-028251 to TC-028258 (8 TCs)<br>TC-028273 to TC-028276 (4 TCs)<br>TC-028279 to TC-028286 (8 TCs)<br>TC-028323<br>TC-028325 to TC-028328 (4 TCs)<br>TC-028330 to TC-028335 (6 TCs)<br>TC-028340 to TC-028343 (4 TCs)<br>TC-028345 to TC-028350 (6 TCs)<br>TC-028384, TC-028385, TC-028397, TC-028398, TC-028410, TC-028411<br>TC-028472 to TC-028476 (5 TCs)<br>TC-028481 to TC-028485 (5 TCs)<br>TC-028490 to TC-028494 (5 TCs)<br>TC-028541, TC-028544<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`D-16`

</td>
<td align="left" valign="top">

**The follow-on expiry format is stated only for credit, debit and stored value cards.**<br><br>The follow-on step repeats the keyed MMYY expiry, which read as YYMM is not a valid month. ATL105 states the YYMM follow-on format for credit, debit and stored value processing, but not for these card families; the statement is not generalized.<br><br>**Action:** BUYPASS-confirmed follow-on card data format for Car Care Proprietary (if YYMM as for credit, debit and stored value: 2703)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15) [AI review]: "followed by the 4 digit Expiration Date (Storage format – YYMM)" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br><br>
**Recorded reviews:** `528dc224` · `2b998f1f`; **NEEDS_SME** 2; confidence `medium` 2<br>**Detailed report:** [technical sheet, AI review](<Car_Care_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 1](<Car_Care_Proprietary_Defect_Demo_Sheet.md#d1>) · [easy-read card 3](<Car_Care_Proprietary_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028213** (BR39_TS3_TC10)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-028213.step1.purchase.json`, `TD-TC-028213.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 -> CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0327 (step 1 keyed MMYY 0327; Table 005=011)` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-028213.step1.purchase.json and TD-TC-028213.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0327) and repeats 0327, which read in the storage format YYMM is month 27 - not a valid month. ATL105 states the YYMM follow-on storage format for credit, debit and stored value processing, but not for proprietary card processing; that statement is not generalized to Car Care Proprietary. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed follow-on card data format for Car Care Proprietary (if YYMM as for credit, debit and stored value: 2703)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r11"></a>11

</td>
<td align="left" valign="top">

**1 reviewed TC** (7 results)<br>TC-028263 → TD-TC-028263.json (NEEDS_SME `6d993d78`, NEEDS_SME `b0ec81c5`, NEEDS_SME `4f0f1381`, NEEDS_SME `1fab963b`, NEEDS_SME `f8b43627`, NEEDS_SME `f236fdb7`, NEEDS_SME `607e4359`)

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
**Recorded reviews:** `6d993d78` · `b0ec81c5` · `4f0f1381` · `1fab963b` · `f8b43627` · `f236fdb7` · `607e4359`; **NEEDS_SME** 7; confidence `medium` 7<br>**Detailed report:** [technical sheet, AI review](<Car_Care_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028263** (BR39_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-028263.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/18; response K-034`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; gating sub-table 18 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-028263.json and its sidecar. The request lacks Table 049 sub-table 18, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Check a returned Table 034 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r12"></a>12

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-028158 → TD-TC-028158.json (NEEDS_SME `7021d634`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The Incremental Authorization transaction number is still a client / simulator value.**<br><br>Table 082 carries an awaited client value. A single original request with a provisional value cannot show that the number is unique per terminal or that it is repeated on every follow-on of the series.<br><br>**Action:** Unique TTN per open original IA; retained across its series<br><br>**Specification check:**<br>
**VARINFO-RULE-196** (compendium p.263) [AI review]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=263>)<br><br>
**Recorded reviews:** `7021d634`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Car_Care_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028158** (BR39_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-028158.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 -> Table 082`<br><br>**Step 2: What the test data sends / setup.** `1023; awaiting_client_value` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-028158.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. ⚠️<br><br>**Step 4: Action.** Unique TTN per open original IA; retained across its series

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r13"></a>13

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-028263 → TD-TC-028263.json (NEEDS_SME `70e0ea7e`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (67):**<br>TC-028264 to TC-028267 (4 TCs)<br>TC-028269 to TC-028289 (21 TCs)<br>TC-028292<br>TC-028339 to TC-028351 (13 TCs)<br>TC-028406 to TC-028416 (11 TCs)<br>TC-028444 to TC-028450 (7 TCs)<br>TC-028489 to TC-028495 (7 TCs)<br>TC-028522, TC-028523, TC-028564<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-01`

</td>
<td align="left" valign="top">

**The expiry format for stored credentials (entry mode 10) is not stated in ATL105.**<br><br>The requests use stored-credential entry mode 10. The only expiry-format rule read (MMYY) is for manually keyed cards and cannot decide the stored-credential layout.<br><br>**Action:** Clarify the expiry format for stored credentials<br><br>**Specification check:**<br>
**ELEM-A-RULE-036** (compendium p.80) [AI review]: "Manually keyed card → expiration date MMYY in No. 12" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=80>)<br><br>
**Recorded reviews:** `70e0ea7e`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Car_Care_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 9](<Car_Care_Proprietary_Defect_Demo_Sheet.md#d9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028263** (BR39_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-028263.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 -> CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `1127` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-028263.json. The opened request uses stored-credential entry mode 10, not manual entry. The cited MMYY rule is conditional on manually keyed cards and cannot decide the stored-credential layout. ⚠️<br><br>**Step 4: Action.** Clarify the expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r14"></a>14

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-028362 → TD-TC-028362.step1.auth-only.json, TD-TC-028362.step2.completion.json, TD-TC-028362.step3.totals.json (NEEDS_SME `d0601857`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (7):**<br>TC-028375 → TD-TC-028375.step1.auth-only.json, TD-TC-028375.step2.completion.json, TD-TC-028375.step3.totals.json<br>TC-028388 → TD-TC-028388.step1.auth-only.json, TD-TC-028388.step2.completion.json, TD-TC-028388.step3.totals.json<br>TC-028401 → TD-TC-028401.step1.auth-only.json, TD-TC-028401.step2.completion.json, TD-TC-028401.step3.totals.json<br>TC-028414 → TD-TC-028414.step1.auth-only.json, TD-TC-028414.step2.completion.json, TD-TC-028414.step3.totals.json<br>TC-028426 → TD-TC-028426.step1.auth-only.json, TD-TC-028426.step2.completion.json, TD-TC-028426.step3.totals.json<br>TC-028435 → TD-TC-028435.step1.moto-auth-only.json, TD-TC-028435.step2.completion.json, TD-TC-028435.step3.totals.json<br>TC-028448 → TD-TC-028448.step1.moto-auth-only.json, TD-TC-028448.step2.completion.json, TD-TC-028448.step3.totals.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-02`

</td>
<td align="left" valign="top">

**The AO bucket after an Authorization Only flow is not settled.**<br><br>The grand total excludes the AO category, but the rules read do not settle a separate AO bucket after the flow; the arithmetic finding of the same flow is reviewed separately.<br><br>**Action:** Clarify the AO bucket treatment after the flow<br><br>**Specification check:**<br>
**CODE-RULE-053** (compendium p.292) [AI review]: "Grand total excludes AO, SV1, SV3, SV4, HD" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=292>)<br><br>
**Recorded reviews:** `d0601857`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Car_Care_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 11](<Car_Care_Proprietary_Defect_Demo_Sheet.md#d11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028362** (BR39_TS9_TC10)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-028362.step1.auth-only.json`, `TD-TC-028362.step2.completion.json`, `TD-TC-028362.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 -> AO bucket`<br><br>**Step 2: What the test data sends / setup.** `PR  ` ⚠️<br><br>**Step 3: Conclusion.** Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-028362.step1.auth-only.json, TD-TC-028362.step2.completion.json, TD-TC-028362.step3.totals.json. ⚠️<br><br>**Step 4: Action.** Clarify the AO bucket treatment after the flow

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r15"></a>15

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-028432 → TD-TC-028432.step1.moto-auth-only.json, TD-TC-028432.step2.completion.json (NEEDS_SME `b45a43bb`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (9):**<br>TC-028433 → TD-TC-028433.step1.moto-auth-only.json, TD-TC-028433.step2.completion.json<br>TC-028434 → TD-TC-028434.step1.moto-auth-only.json, TD-TC-028434.step2.completion.json<br>TC-028435 → TD-TC-028435.step1.moto-auth-only.json, TD-TC-028435.step2.completion.json, TD-TC-028435.step3.totals.json<br>TC-028438 → TD-TC-028438.step1.moto-auth-only.json, TD-TC-028438.step2.completion.json<br>TC-028445 → TD-TC-028445.step1.moto-auth-only.json, TD-TC-028445.step2.completion.json<br>TC-028446 → TD-TC-028446.step1.moto-auth-only.json, TD-TC-028446.step2.completion.json<br>TC-028447 → TD-TC-028447.step1.moto-auth-only.json, TD-TC-028447.step2.completion.json<br>TC-028448 → TD-TC-028448.step1.moto-auth-only.json, TD-TC-028448.step2.completion.json, TD-TC-028448.step3.totals.json<br>TC-028450 → TD-TC-028450.step1.moto-auth-only.json, TD-TC-028450.step2.completion.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-05`

</td>
<td align="left" valign="top">

**The Mail/Phone completion transaction type needs BUYPASS confirmation.**<br><br>The completion of a Mail/Phone Authorization Only is sent with Transaction Type 6; no rule read decides the completion code, so no other code is substituted.<br><br>**Action:** BUYPASS-confirmed Mail/Phone completion Transaction Type<br><br>
**Recorded reviews:** `b45a43bb`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Car_Care_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 7](<Car_Care_Proprietary_Defect_Demo_Sheet.md#d7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028432** (BR39_TS15_TC2)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Authorization Only → Mail/Phone Purchase with Sequence Number not matching the original → declined<br>**File:** `TD-TC-028432.step1.moto-auth-only.json`, `TD-TC-028432.step2.completion.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 -> PromptCode`<br><br>**Step 2: What the test data sends / setup.** `6050` ⚠️<br><br>**Step 3: Conclusion.** Opened both Mail/Phone requests and sidecars. The completion step sends Transaction Type 6; the worklist names the completion-code choice as unresolved and no compendium rule read here decides it, so no other code is substituted. Files opened: TD-TC-028432.step1.moto-auth-only.json, TD-TC-028432.step2.completion.json. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed Mail/Phone completion Transaction Type

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r16"></a>16

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-028459 → TD-TC-028459.step1.return.json, TD-TC-028459.step2.totals.json (NEEDS_SME `d0d2234e`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (5):**<br>TC-028468 → TD-TC-028468.step1.return.json, TD-TC-028468.step2.totals.json<br>TC-028477 → TD-TC-028477.step1.return.json, TD-TC-028477.step2.totals.json<br>TC-028486 → TD-TC-028486.step1.return.json, TD-TC-028486.step2.totals.json<br>TC-028495 → TD-TC-028495.step1.return.json, TD-TC-028495.step2.totals.json<br>TC-028503 → TD-TC-028503.step1.return.json, TD-TC-028503.step2.totals.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-06`

</td>
<td align="left" valign="top">

**ATL105 does not define the sign of a negative totals amount after a return.**<br><br>A Merchandise Return reduces the dollar total; no signed representation of a negative amount is defined and the sidecars await the device totals.<br><br>**Action:** BUYPASS-confirmed encoding of a negative amount after the return<br><br>**Specification check:**<br>
**CODE-RULE-052** (compendium p.292) [AI review]: "Merchandise Return +count/−amount" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=292>)<br><br>
**Recorded reviews:** `d0d2234e`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Car_Care_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 13](<Car_Care_Proprietary_Defect_Demo_Sheet.md#d13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028459** (BR39_TS17_TC8)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-028459.step1.return.json`, `TD-TC-028459.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 -> totals`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-028459.step1.return.json, TD-TC-028459.step2.totals.json. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed encoding of a negative amount after the return

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r17"></a>17

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-028151 → TD-TC-028151.step1.purchase.json, TD-TC-028151.step2.reversal.json (NEEDS_SME `527d3e1c`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`C-05`

</td>
<td align="left" valign="top">

**The requests use another brand's card type.**<br><br>The network's requests use the Appendix E-2b card type of a different program (for example Valero 050 for every proprietary network, BUYPASS fleet 001 for most fleet networks, Certegy 041 for both check networks, Phone 078 for gift cards). ATL105 does not map authorizers to card types, so BUYPASS must confirm the card type of each network.<br><br>**Action:** The Appendix E-2b card type BUYPASS uses for Car Care Proprietary (Appendix E-2b also lists 061 Car Care One)<br><br>**Specification check:**<br>
**compendium p.274** [AI review]: "050 Valero Energy Corporation Proprietary" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=274>)<br><br>
**Recorded reviews:** `527d3e1c`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Car_Care_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028151** (BR39_TS1_TC11)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-028151.step1.purchase.json`, `TD-TC-028151.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 -> PromptCode -> CardType`<br><br>**Step 2: What the test data sends / setup.** `0050 (050 Valero Energy Corporation Proprietary); card type 050 in 611 of 611 test data files with a financial Prompt Code` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-028151.step1.purchase.json and counted the card types of the network's test data. This is the Car Care Proprietary business requirement (Appendix C authorizer 39 Car Care Proprietary), but its requests use the card type that Appendix E-2b assigns to '050 Valero Energy Corporation Proprietary'. ATL105 does not map authorizers to card types, so the card type to use must be confirmed by BUYPASS; the validator's 'not 020' expectation is not the answer (reviewed separately). ⚠️<br><br>**Step 4: Action.** The Appendix E-2b card type BUYPASS uses for Car Care Proprietary (Appendix E-2b also lists 061 Car Care One)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r18"></a>18

</td>
<td align="left" valign="top">

**372 TCs** (validator rule `TERMINAL_PLACEHOLDER`)<br>TC-028140 to TC-028145 (6 TCs)<br>TC-028147 to TC-028155 (9 TCs)<br>TC-028157 to TC-028169 (13 TCs)<br>TC-028171 to TC-028177 (7 TCs)<br>TC-028179 to TC-028187 (9 TCs)<br>TC-028189 to TC-028201 (13 TCs)<br>TC-028203 to TC-028207 (5 TCs)<br>TC-028209 to TC-028217 (9 TCs)<br>TC-028219 to TC-028231 (13 TCs)<br>TC-028233 to TC-028237 (5 TCs)<br>TC-028239 to TC-028247 (9 TCs)<br>TC-028249 to TC-028261 (13 TCs)<br>TC-028263 to TC-028267 (5 TCs)<br>TC-028269 to TC-028289 (21 TCs)<br>TC-028292 to TC-028297 (6 TCs)<br>TC-028299 to TC-028307 (9 TCs)<br>TC-028309 to TC-028321 (13 TCs)<br>TC-028323 to TC-028336 (14 TCs)<br>TC-028339 to TC-028351 (13 TCs)<br>TC-028353 to TC-028363 (11 TCs)<br>TC-028365<br>TC-028367 to TC-028376 (10 TCs)<br>TC-028378<br>TC-028380 to TC-028389 (10 TCs)<br>TC-028391<br>TC-028393 to TC-028402 (10 TCs)<br>TC-028404<br>TC-028406 to TC-028416 (11 TCs)<br>TC-028418 to TC-028427 (10 TCs)<br>TC-028429<br>TC-028431 to TC-028436 (6 TCs)<br>TC-028438<br>TC-028440 to TC-028450 (11 TCs)<br>TC-028452 to TC-028459 (8 TCs)<br>TC-028462 to TC-028468 (7 TCs)<br>TC-028471 to TC-028477 (7 TCs)<br>TC-028480 to TC-028486 (7 TCs)<br>TC-028489 to TC-028495 (7 TCs)<br>TC-028497 to TC-028503 (7 TCs)<br>TC-028506, TC-028507, TC-028510, TC-028511, TC-028514, TC-028515<br>TC-028518, TC-028519, TC-028522, TC-028523, TC-028525, TC-028526<br>TC-028529 to TC-028535 (7 TCs)<br>TC-028537, TC-028538, TC-028540, TC-028541, TC-028543, TC-028544<br>TC-028546, TC-028547, TC-028549, TC-028551, TC-028553, TC-028555<br>TC-028557<br>TC-028559 to TC-028564 (6 TCs)<br>TC-028566, TC-028567<br>TC-028570 to TC-028581 (12 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Terminal Identifier is a generated placeholder)<br>`I-01`

</td>
<td align="left" valign="top">

**The Terminal Identifier is a generated placeholder, yet the test cases are marked ready.**<br><br>**What the validator reports:**<br>• The Terminal Identifier is a placeholder: The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.<br><br>**BA explanation:** *"Every request uses a made-up terminal. BUYPASS only accepts terminals it has set up, so these tests cannot run until the real Terminal ID is supplied - and they should not be 'ready' until then."*<br><br>**Expected:** Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.<br><br>**How to check:** merchant_provenance = placeholder; flags MERCHANT_PLACEHOLDER.<br><br>**Action:**<br>• Client / BUYPASS supply the real Terminal Identifier of the merchant's terminal; every step uses it and the Segment 100 length is recalculated.<br>• A test case with a placeholder terminal has a status other than 'ready'.<br>• A regression check flags 'ready' test cases whose merchant is a placeholder.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "The Terminal Identifier must be assigned by and set up at BUYPASS." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code)." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br><br>
**Detailed report:** [technical sheet, Defect 4](<Car_Care_Proprietary_Defect_Demo_Sheet.md#d4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028140** (BR39_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-028140.step1.purchase.json`, `TD-TC-028140.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-028140.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5563573349877997`**<br>• **Card Discretionary Block Data** = **`28081017329533848810`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`** ⚠️<br>• **Variable Information Data Segment (Segment 111)**, Length **`033`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br><br>**Step 2 file: `TD-TC-028140.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5563573349877997`**<br>• **Card Discretionary Block Data** = **`2808`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`2BL63T`**<br>• **Terminal Identifier** = **`JX41894821001`** ⚠️<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br><br>**What is awaited.** The Terminal Identifier is a placeholder ⚠️<br>• **Where** = `Standard Message Data Segment -> TerminalIdentifier (every step)`<br>• **Actual** = `JX41894821001` ⚠️<br>• **Expected** = Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location.<br><br>**Why:** The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r19"></a>19

</td>
<td align="left" valign="top">

**50 TCs** (validator rule `TOTALS_VERSION_PLACEHOLDER`)<br>TC-028166, TC-028167, TC-028198, TC-028199, TC-028228, TC-028229<br>TC-028258, TC-028259, TC-028286, TC-028287, TC-028318, TC-028319<br>TC-028335, TC-028336, TC-028350, TC-028351, TC-028362, TC-028363<br>TC-028375, TC-028376, TC-028388, TC-028389, TC-028401, TC-028402<br>TC-028414, TC-028415, TC-028426, TC-028427, TC-028435, TC-028436<br>TC-028448, TC-028449, TC-028458, TC-028459, TC-028467, TC-028468<br>TC-028476, TC-028477, TC-028485, TC-028486, TC-028494, TC-028495<br>TC-028502, TC-028503, TC-028507, TC-028511, TC-028515, TC-028519<br>TC-028523, TC-028526<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Totals Request device versions are generated placeholders)<br>`I-05`

</td>
<td align="left" valign="top">

**Totals Request device versions are generated placeholders.**<br><br>**What the validator reports:**<br>• The device version fields of the Totals Request are generated values: ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.<br><br>**Expected:** Use the versions of the certified device that runs the test.<br><br>**How to check:** Hardware/Software/Firmware Version hold random strings.<br><br>**Action:**<br>• Client to supply the versions of the certified device.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.379** (printed 13-46), Element 43 Hardware Version (Chapter 13): "Fixed length of four or eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=379>)<br>
**ATL105 2026-3, PDF p.407** (printed 13-74), Element 96 Software Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=407>)<br>
**ATL105 2026-3, PDF p.377** (printed 13-44), Element 39 Firmware Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=377>)<br><br>
**Detailed report:** [technical sheet, Defect 10](<Car_Care_Proprietary_Defect_Demo_Sheet.md#d10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028166** (BR39_TS1_TC25)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-028166.step1.purchase.json`, `TD-TC-028166.step2.reversal.json`, `TD-TC-028166.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-028166.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5533310990914606`**<br>• **Card Discretionary Block Data** = **`28011018344405418210`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-028166.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5533310990914606`**<br>• **Card Discretionary Block Data** = **`2801`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`0UEX99`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-028166.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`084`** ⚠️<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br><br>**What is awaited.** The device version fields of the Totals Request are generated values ⚠️<br>• **Where** = `TD-TC-028166.step3.totals.json -> Totals Data Segment`<br>• **Actual** = `JHUTTHHU, HCXPA9Z4, FIJ9O3GZ` ⚠️<br>• **Expected** = Use the versions of the certified device that runs the test.<br><br>**Why:** ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r20"></a>20

</td>
<td align="left" valign="top">

**373 TCs** (validator rule `KB_DECLARED_STAND_IN`)<br>Reviewed by the AI: TC-028140 (CONFIRMED `90f463f1`), TC-028151 (CONFIRMED `9e4f3ccd`)<br>TC-028140 to TC-028145 (6 TCs)<br>TC-028147 to TC-028155 (9 TCs)<br>TC-028157 to TC-028169 (13 TCs)<br>TC-028171 to TC-028177 (7 TCs)<br>TC-028179 to TC-028187 (9 TCs)<br>TC-028189 to TC-028201 (13 TCs)<br>TC-028203 to TC-028207 (5 TCs)<br>TC-028209 to TC-028217 (9 TCs)<br>TC-028219 to TC-028231 (13 TCs)<br>TC-028233 to TC-028237 (5 TCs)<br>TC-028239 to TC-028247 (9 TCs)<br>TC-028249 to TC-028261 (13 TCs)<br>TC-028263 to TC-028267 (5 TCs)<br>TC-028269 to TC-028289 (21 TCs)<br>TC-028292 to TC-028297 (6 TCs)<br>TC-028299 to TC-028307 (9 TCs)<br>TC-028309 to TC-028321 (13 TCs)<br>TC-028323 to TC-028336 (14 TCs)<br>TC-028339 to TC-028351 (13 TCs)<br>TC-028353 to TC-028363 (11 TCs)<br>TC-028365<br>TC-028367 to TC-028376 (10 TCs)<br>TC-028378<br>TC-028380 to TC-028389 (10 TCs)<br>TC-028391<br>TC-028393 to TC-028402 (10 TCs)<br>TC-028404<br>TC-028406 to TC-028416 (11 TCs)<br>TC-028418 to TC-028427 (10 TCs)<br>TC-028429<br>TC-028431 to TC-028436 (6 TCs)<br>TC-028438<br>TC-028440 to TC-028450 (11 TCs)<br>TC-028452 to TC-028459 (8 TCs)<br>TC-028462 to TC-028468 (7 TCs)<br>TC-028471 to TC-028477 (7 TCs)<br>TC-028480 to TC-028486 (7 TCs)<br>TC-028489 to TC-028495 (7 TCs)<br>TC-028497 to TC-028503 (7 TCs)<br>TC-028506, TC-028507, TC-028510, TC-028511, TC-028514, TC-028515<br>TC-028518, TC-028519, TC-028522, TC-028523, TC-028525, TC-028526<br>TC-028529 to TC-028535 (7 TCs)<br>TC-028537, TC-028538, TC-028540, TC-028541, TC-028543, TC-028544<br>TC-028546, TC-028547, TC-028549, TC-028551, TC-028553, TC-028555<br>TC-028557<br>TC-028559 to TC-028567 (9 TCs)<br>TC-028570 to TC-028581 (12 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value))<br>`I-12`

</td>
<td align="left" valign="top">

**Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value).**<br><br>**What the validator reports:**<br>• Declared stand-in (awaiting_client_value): Account Number: Declared stand-in: test_data_meta/TD-TC-028140.step1.purchase.meta.json lists AccountNumber = '5563573349877997' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5563573349877997'.<br><br>**Why it matters:** Declared stand-in: test_data_meta/TD-TC-028213.step1.purchase.meta.json lists AccountNumber = '5560854063156369' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560854063156369'.<br><br>**Expected:** Client to supply the value; recalculate the segment length when it is filled in.<br><br>**How to check:** Open the step's test_data_meta/&lt;file&gt;.meta.json: valueSubstitutions lists the field with kind awaiting_client_value; the test case lists it in awaiting_inputs.<br><br>**Action:**<br>• Client to supply the value; recalculate the segment length when it is filled in.<br><br>**AI review:** **CONFIRMED** for TC-028140 (`90f463f1`): Opened TD-TC-028140.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.; **CONFIRMED** for TC-028151 (`9e4f3ccd`): Opened TD-TC-028151.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.<br><br>
**Detailed report:** [technical sheet, Defect 8](<Car_Care_Proprietary_Defect_Demo_Sheet.md#d8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028140** (BR39_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-028140.step1.purchase.json`, `TD-TC-028140.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-028140.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5563573349877997`** ⚠️<br>• **Card Discretionary Block Data** = **`28081017329533848810`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`033`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br><br>**Step 2 file: `TD-TC-028140.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5563573349877997`**<br>• **Card Discretionary Block Data** = **`2808`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`2BL63T`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br><br>**What is awaited.** Declared stand-in (awaiting_client_value): Account Number ⚠️<br>• **Where** = `TD-TC-028140.step1.purchase.json -> Standard Message Data Segment -> AccountNumber`<br>• **Actual** = `5563573349877997` ⚠️<br>• **Expected** = Client to supply the value; recalculate the segment length when it is filled in.<br><br>**Why:** Declared stand-in: test_data_meta/TD-TC-028140.step1.purchase.meta.json lists AccountNumber = '5563573349877997' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5563573349877997'.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r21"></a>21

</td>
<td align="left" valign="top">

**All 373 TCs** by status (`status` field in `test_cases.jsonl`):<br>• **`pending_sme`**: **373**<br><br>Scenario mapping (`requirements_scenarios\business_scenarios.json`): `unconfirmed` 98; open SME questions: 44<br><br>Validator result: BLOCKED 1 · FAIL 372

</td>
<td align="left" valign="top">

**Execution readiness blocker**

</td>
<td align="left" valign="top">

**None of the 373 test cases is marked ready to run; every test case waits for an SME decision on the scenario mapping.**<br><br>The generator gives every TC a **status**:<br>• **`pending_sme`** (373): the TC's scenario is not confirmed (`scenario_status` = `unconfirmed` on 373 TCs, `requires_sme` = true on 373). The generator's mapping of this BR's dimension pairs waits for an SME answer: `open_pair_questions.json` lists **44** questions (`txn_category-entry_mode` 26, `network-txn_category` 6, `program-txn_category` 6, `program-entry_mode` 6).<br><br>**Client inputs named in the TCs** (`awaiting_inputs`, TCs that name them):<br>• Segment 100 Account Number - awaiting a client-supplied value: 373<br>• Segment 100 Card Discretionary Block Data - data read from the card (p.371) of the client's test card, together with its Account Number: 373<br>• Terminal Identifier registered with BUYPASS (the merchant is a placeholder): 333<br>• Segment 123 SME decision: SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized' (MasterCard Token / DSRP / Visa TAVV), making Segment 123 re…: 54<br>• Segment 111 Variable Information Length [3] - Table 006 length follows its awaited data: 46<br>• Segment 111 Variable Information [3] - Table 006: Table 006 Currency Code Information data from the client's test data (the layout gives no single spec value) - p.555…: 46<br><br>**Effect:** the run set is generated and validated, but almost none of it can be executed yet.<br><br>**Action:** the SME answers the open mapping questions (unblocks the `pending_sme` TCs), the client supplies the awaited values (rows 18-20), and the generator rechecks the blocked TCs.

</td>
<td align="left" valign="top">

**Test case:** **TC-028140** (BR39_TS1_TC1), the BR's first happy path<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-028140.step1.purchase.json`, `TD-TC-028140.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-028140.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5563573349877997`**<br>• **Card Discretionary Block Data** = **`28081017329533848810`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`033`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br><br>**Step 2 file: `TD-TC-028140.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5563573349877997`**<br>• **Card Discretionary Block Data** = **`2808`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`2BL63T`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br><br>**Why it cannot run yet.**<br>• `status` = `pending_sme`; `scenario_status` = `unconfirmed`; `requires_sme` = `true` ⚠️<br>• Open SME questions for scenario `BR39_TS1`: `Q-network-txn_category-CAR_CARE-AT-PROPRIETARY-PURCHASE` (pair `network-txn_category`: *Car Care (Proprietary)* × *Purchase/Capture*); `Q-program-txn_category-PROPRIETARY-PURCHASE` (pair `program-txn_category`: *Proprietary* × *Purchase/Capture*) and 1 more ⚠️<br>• Awaiting: *"Terminal Identifier of merchant M01 registered with the host (merchants.json terminal_id); JX41894821001 is a same-layout generated value"* ⚠️<br>• Awaiting: *"step 1: 100 Account Number - awaiting a client-supplied value"* ⚠️<br>• Awaiting: *"step 1: 100 Card Discretionary Block Data - data read from the card (p.371) of the client's test card, together with its Account Number"* ⚠️<br>• Awaiting: *"step 2: 100 Account Number - awaiting a client-supplied value"* ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r22"></a>22

</td>
<td align="left" valign="top">

**371 TCs** affected; **760 findings** (no test-data change for the rejected examples)<br>Validator rule → findings / TCs:<br>• `FIELD_78` (D-09/D-11) → 601 / 371<br>• `FIELD_105_13` (D-11) → 42 / 42<br>• `COF_INDICATORS_MISSING` (D-09/D-11) → 117 / 68

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(rules written for MasterCard Credit)

</td>
<td align="left" valign="top">

**The validator applies MasterCard Credit rules to this proprietary BR, so these findings do not fit the card family under test.**<br><br>Validator result of this BR: FAIL 372 of 373 TCs (MasterCard Credit itself: FAIL 34 of 839). The rules concerned:<br>• **`FIELD_78`** expects Prompt Code card type 020 (Credit) on every request (row 23)<br>• **`FIELD_105_13`** expects the CC (MasterCard / Visa) bucket on every Totals Request (row 25)<br>• **`COF_INDICATORS_MISSING`** expects the MasterCard MIT/CIT table (Table 056 sub-table 09) on credential-on-file requests (row 24)<br><br>**Review:** the AI review rejected the reviewed example of each rule (rows named above). The other findings of the same rules were not reviewed one by one; they stay listed in the easy-read sheet. This is a validator limitation, not proof that every listed request is correct.<br><br>**Action (framework owners):** make these rules network-aware before the next run. **Don't raise them as test-data defects** without checking the card family's own rules.

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** network-specific validation<br><br>**Step 1: Which rules?** The 3 validator rules in column 2. ⚠️<br><br>**Step 2: What was checked.** One reviewed example per rule, rejected with the evidence in its own row.<br><br>**Step 3: What is missing.** The other findings of those rules were not reviewed one by one.<br><br>**Step 4: Action.** Read the rows named in the description, then check the remaining TCs of a rule only if the rule is made network-aware.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r23"></a>23

</td>
<td align="left" valign="top">

**2 reviewed TCs**<br>TC-028151 → TD-TC-028151.step1.purchase.json, TD-TC-028151.step2.reversal.json (REJECTED `5fcf28d2`)<br>TC-028140 → TD-TC-028140.step1.purchase.json, TD-TC-028140.step2.reversal.json (REJECTED `12388fa7`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (369):**<br>TC-028141 to TC-028145 (5 TCs)<br>TC-028147 to TC-028150 (4 TCs)<br>TC-028152 to TC-028155 (4 TCs)<br>TC-028157 to TC-028169 (13 TCs)<br>TC-028171 to TC-028177 (7 TCs)<br>TC-028179 to TC-028187 (9 TCs)<br>TC-028189 to TC-028201 (13 TCs)<br>TC-028203 to TC-028207 (5 TCs)<br>TC-028209 to TC-028217 (9 TCs)<br>TC-028219 to TC-028231 (13 TCs)<br>TC-028233 to TC-028237 (5 TCs)<br>TC-028239 to TC-028247 (9 TCs)<br>TC-028249 to TC-028261 (13 TCs)<br>TC-028263 to TC-028267 (5 TCs)<br>TC-028269 to TC-028289 (21 TCs)<br>TC-028292 to TC-028297 (6 TCs)<br>TC-028299 to TC-028307 (9 TCs)<br>TC-028309 to TC-028321 (13 TCs)<br>TC-028323 to TC-028336 (14 TCs)<br>TC-028339 to TC-028351 (13 TCs)<br>TC-028353 to TC-028363 (11 TCs)<br>TC-028365<br>TC-028367 to TC-028376 (10 TCs)<br>TC-028378<br>TC-028380 to TC-028389 (10 TCs)<br>TC-028391<br>TC-028393 to TC-028402 (10 TCs)<br>TC-028404<br>TC-028406 to TC-028416 (11 TCs)<br>TC-028418 to TC-028427 (10 TCs)<br>TC-028429<br>TC-028431 to TC-028436 (6 TCs)<br>TC-028438<br>TC-028440 to TC-028450 (11 TCs)<br>TC-028452 to TC-028459 (8 TCs)<br>TC-028462 to TC-028468 (7 TCs)<br>TC-028471 to TC-028477 (7 TCs)<br>TC-028480 to TC-028486 (7 TCs)<br>TC-028489 to TC-028495 (7 TCs)<br>TC-028497 to TC-028503 (7 TCs)<br>TC-028506, TC-028507, TC-028510, TC-028511, TC-028514, TC-028515<br>TC-028518, TC-028519, TC-028522, TC-028523, TC-028525, TC-028526<br>TC-028529 to TC-028535 (7 TCs)<br>TC-028537, TC-028538, TC-028540, TC-028541, TC-028543, TC-028544<br>TC-028546, TC-028547, TC-028549, TC-028551, TC-028553, TC-028555<br>TC-028557<br>TC-028559 to TC-028565 (7 TCs)<br>TC-028570 to TC-028581 (12 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-09`, `D-11`

</td>
<td align="left" valign="top">

**The card type belongs to this card family; 020 Credit is not required.**<br><br>The validator expects Prompt Code card type 020 (Credit) on every request; Appendix E-2b lists the sent card type in the network's own card family (debit, EBT, fleet, proprietary, stored value, check, loyalty).<br><br>**Conclusion:** An Appendix E-2b financial card type of the proprietary card family (050 is listed as '050 Valero Energy Corporation Proprietary'); not 020 Credit<br><br>**Specification check:**<br>
**compendium p.274** [AI review]: "050 Valero Energy Corporation Proprietary" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=274>)<br><br>
**Recorded reviews:** `5fcf28d2` · `12388fa7`; **REJECTED** 2; confidence `high` 2<br>**Detailed report:** [technical sheet, AI review](<Car_Care_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 2](<Car_Care_Proprietary_Defect_Demo_Sheet.md#d2>) · [technical sheet, Defect 5](<Car_Care_Proprietary_Defect_Demo_Sheet.md#d5>) · [easy-read card 4](<Car_Care_Proprietary_Defect_Sheet_Easy_Read.md#p4>) · [easy-read card 7](<Car_Care_Proprietary_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028151** (BR39_TS1_TC11)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-028151.step1.purchase.json`, `TD-TC-028151.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 -> PromptCode -> CardType`<br><br>**Step 2: What the test data sends / setup.** `0050 (card type 050)` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-028151.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a Car Care Proprietary test and Appendix E-2b lists 050 as a financial Prompt Code card type of the proprietary card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** An Appendix E-2b financial card type of the proprietary card family (050 is listed as '050 Valero Energy Corporation Proprietary'); not 020 Credit

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r24"></a>24

</td>
<td align="left" valign="top">

**2 reviewed TCs**<br>TC-028273 → TD-TC-028273.step1.purchase.json, TD-TC-028273.step2.reversal.json (REJECTED `68a87b76`)<br>TC-028263 → TD-TC-028263.json (REJECTED `50759675`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (66):**<br>TC-028264 to TC-028267 (4 TCs)<br>TC-028269 to TC-028272 (4 TCs)<br>TC-028274 to TC-028289 (16 TCs)<br>TC-028292<br>TC-028339 to TC-028351 (13 TCs)<br>TC-028406 to TC-028416 (11 TCs)<br>TC-028444 to TC-028450 (7 TCs)<br>TC-028489 to TC-028495 (7 TCs)<br>TC-028522, TC-028523, TC-028564<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-09`, `D-11`

</td>
<td align="left" valign="top">

**The MasterCard MIT/CIT table is not required for this card brand.**<br><br>The credential-on-file requests already send Table 032/08 and Table 049/02; the only missing item the validator names is Table 056 sub-table 09, which ATL105 describes for the MasterCard card type.<br><br>**Conclusion:** No Table 056 sub-table 09 for a Car Care Proprietary card; the COF indicators 032/08 and 049/02 are sent<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.142** (printed 10-65) [AI review]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=142>)<br><br>
**Recorded reviews:** `68a87b76` · `50759675`; **REJECTED** 2; confidence `high` 2<br>**Detailed report:** [technical sheet, AI review](<Car_Care_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 5](<Car_Care_Proprietary_Defect_Demo_Sheet.md#d5>) · [technical sheet, Defect 2](<Car_Care_Proprietary_Defect_Demo_Sheet.md#d2>) · [easy-read card 5](<Car_Care_Proprietary_Defect_Sheet_Easy_Read.md#p5>) · [easy-read card 8](<Car_Care_Proprietary_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028273** (BR39_TS5_TC10)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-028273.step1.purchase.json`, `TD-TC-028273.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 1 Segment 111 -> Table 056 sub-table 09`<br><br>**Step 2: What the test data sends / setup.** `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-028273.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a Car Care Proprietary test.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** No Table 056 sub-table 09 for a Car Care Proprietary card; the COF indicators 032/08 and 049/02 are sent

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r25"></a>25

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-028167 → TD-TC-028167.step1.purchase.json, TD-TC-028167.step2.totals.json (REJECTED `2255dade`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (41):**<br>TC-028199, TC-028229, TC-028259, TC-028287, TC-028319, TC-028336<br>TC-028351, TC-028362, TC-028363, TC-028375, TC-028376, TC-028388<br>TC-028389, TC-028401, TC-028402, TC-028414, TC-028415, TC-028426<br>TC-028427, TC-028435, TC-028436, TC-028448, TC-028449, TC-028458<br>TC-028459, TC-028467, TC-028468, TC-028476, TC-028477, TC-028485<br>TC-028486, TC-028494, TC-028495, TC-028502, TC-028503, TC-028507<br>TC-028511, TC-028515, TC-028519, TC-028523, TC-028526<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-11`

</td>
<td align="left" valign="top">

**The totals card label matches this card family; the CC bucket does not apply.**<br><br>The validator expects the CC bucket of a MasterCard Credit card on every Totals Request; Section 9.2 lists the category that the reviewed label names (AO, TE, DS, DB, FL, PR, CK, EF).<br><br>**Conclusion:** 'PR' (Section 9.2 category of this flow), as sent<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.69** (printed 9-7) [AI review]: "PR Proprietary" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=69>)<br><br>
**Recorded reviews:** `2255dade`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<Car_Care_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 5](<Car_Care_Proprietary_Defect_Demo_Sheet.md#d5>) · [easy-read card 9](<Car_Care_Proprietary_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028167** (BR39_TS1_TC26)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-028167.step1.purchase.json`, `TD-TC-028167.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 105 -> CardLabel`<br><br>**Step 2: What the test data sends / setup.** `'PR'` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-028167.step1.purchase.json, TD-TC-028167.step2.totals.json. The totals request (line 20) uses the 'PR' category and proprietary card transactions, which Section 9.2 groups under 'PR'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** 'PR' (Section 9.2 category of this flow), as sent

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r26"></a>26

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-028152 → TD-TC-028152.step1.purchase.json, TD-TC-028152.step2.reversal.json (REJECTED `be06f6e8`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (30):**<br>TC-028154 → TD-TC-028154.step1.purchase.json, TD-TC-028154.step2.timeout-reversal.json<br>TC-028184 → TD-TC-028184.step1.purchase.json, TD-TC-028184.step2.reversal.json<br>TC-028186 → TD-TC-028186.step1.purchase.json, TD-TC-028186.step2.timeout-reversal.json<br>TC-028214 → TD-TC-028214.step1.purchase.json, TD-TC-028214.step2.reversal.json<br>TC-028216 → TD-TC-028216.step1.purchase.json, TD-TC-028216.step2.timeout-reversal.json<br>TC-028244 → TD-TC-028244.step1.purchase.json, TD-TC-028244.step2.reversal.json<br>TC-028246 → TD-TC-028246.step1.purchase.json, TD-TC-028246.step2.timeout-reversal.json<br>TC-028274 → TD-TC-028274.step1.purchase.json, TD-TC-028274.step2.reversal.json<br>TC-028276 → TD-TC-028276.step1.purchase.json, TD-TC-028276.step2.timeout-reversal.json<br>TC-028304 → TD-TC-028304.step1.purchase.json, TD-TC-028304.step2.reversal.json<br>TC-028306 → TD-TC-028306.step1.purchase.json, TD-TC-028306.step2.timeout-reversal.json<br>TC-028326 → TD-TC-028326.step1.moto-purchase.json, TD-TC-028326.step2.moto-reversal.json<br>TC-028328 → TD-TC-028328.step1.moto-purchase.json, TD-TC-028328.step2.timeout-reversal.json<br>TC-028341 → TD-TC-028341.step1.moto-purchase.json, TD-TC-028341.step2.moto-reversal.json<br>TC-028343 → TD-TC-028343.step1.moto-purchase.json, TD-TC-028343.step2.timeout-reversal.json<br>TC-028356 → TD-TC-028356.step1.auth-only.json, TD-TC-028356.step2.completion.json<br>TC-028369 → TD-TC-028369.step1.auth-only.json, TD-TC-028369.step2.completion.json<br>TC-028382 → TD-TC-028382.step1.auth-only.json, TD-TC-028382.step2.completion.json<br>TC-028395 → TD-TC-028395.step1.auth-only.json, TD-TC-028395.step2.completion.json<br>TC-028408 → TD-TC-028408.step1.auth-only.json, TD-TC-028408.step2.completion.json<br>TC-028420 → TD-TC-028420.step1.auth-only.json, TD-TC-028420.step2.completion.json<br>TC-028433 → TD-TC-028433.step1.moto-auth-only.json, TD-TC-028433.step2.completion.json<br>TC-028446 → TD-TC-028446.step1.moto-auth-only.json, TD-TC-028446.step2.completion.json<br>TC-028455 → TD-TC-028455.step1.return.json, TD-TC-028455.step2.void-return.json<br>TC-028464 → TD-TC-028464.step1.return.json, TD-TC-028464.step2.void-return.json<br>TC-028473 → TD-TC-028473.step1.return.json, TD-TC-028473.step2.void-return.json<br>TC-028482 → TD-TC-028482.step1.return.json, TD-TC-028482.step2.void-return.json<br>TC-028491 → TD-TC-028491.step1.return.json, TD-TC-028491.step2.void-return.json<br>TC-028499 → TD-TC-028499.step1.return.json, TD-TC-028499.step2.void-return.json<br>TC-028565 → TD-TC-028565.json

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`C-07`

</td>
<td align="left" valign="top">

**The 'different terminal' is an environment value, not a test-data defect.**<br><br>The second terminal of a different-terminal test is generated; the recorded BA/dev decision classes it as an environment value assigned by BUYPASS. Where Segment 100 is deliberately omitted there is no terminal at all.<br><br>**Conclusion:** A second terminal assigned and set up by BUYPASS for execution<br><br>
**Recorded reviews:** `be06f6e8`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<Car_Care_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 6](<Car_Care_Proprietary_Defect_Demo_Sheet.md#d6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028152** (BR39_TS1_TC12)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-028152.step1.purchase.json`, `TD-TC-028152.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 -> TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1 JX41894821001)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened TD-TC-028152.step1.purchase.json, TD-TC-028152.step2.reversal.json and their sidecars. The different-terminal step deliberately uses a second generated Terminal Identifier (JX41894821002); the recorded BA/dev decision for C-07 classes this generated terminal as an environment value that BUYPASS assigns at execution, not a test-data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** A second terminal assigned and set up by BUYPASS for execution

</td>
</tr>
</tbody>
</table>
