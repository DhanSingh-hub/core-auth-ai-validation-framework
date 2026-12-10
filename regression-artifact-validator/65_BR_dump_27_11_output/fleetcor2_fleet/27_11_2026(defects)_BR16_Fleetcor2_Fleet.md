# Run Set 27-11-2026: Defect Sheet (BR16 Fleetcor2 Fleet, ATL105 2026-4)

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

[`65_BR_dump_27_11\fleetcor2_fleet\test_cases\test_cases.jsonl`](<../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl>) (378 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

[`65_BR_dump_27_11\fleetcor2_fleet\test_data`](<../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_data>) (619 files)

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

`atl105-full-generated-d9490f426b` (business requirement **BR16**, Fleet card family; generator run `20261127T140204857886Z`, state `CANDIDATE`, dimension mapping `candidate`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

[Fleetcor2_Fleet_Defect_Demo_Sheet.md](<Fleetcor2_Fleet_Defect_Demo_Sheet.md>) (technical sheet) · [Fleetcor2_Fleet_Defect_Sheet_Easy_Read.md](<Fleetcor2_Fleet_Defect_Sheet_Easy_Read.md>) (easy-read sheet)

</td>
</tr>
<tr>
<td align="left" valign="top">

Validation

</td>
<td align="left" valign="top">

`atl105_kb.py validate-run`, run key `fleetcor2_fleet:main:20261130-172401-a20747`: BLOCKED 2 · FAIL 376; AI review: 22 recorded results (NEEDS_SME 10 · REJECTED 6 · CONFIRMED 4 · COMPLIANT 2); `finalize` citation problems: 0

</td>
</tr>
</tbody>
</table>

**How to read the example test data:** a test-data file is the request message sent to BUYPASS. It is built from **segments** (numbered blocks such as **Segment 100** Standard Message, **Segment 111** Variable Information and **Segment 130** EMV chip data). **Segment 111** holds small **tables**. Each table has a **Table ID** (`VariableInformationIndicator`), a **Length** (`VariableInformationLength`) and the **Data** (`VariableInformation`). The test data of this BR uses **Segment 100** Standard Message, **Segment 101** Fleet, **Segment 102** Product Code, **Segment 105** Totals, **Segment 111** Variable Information. The **Prompt Code** is the transaction type (Appendix G) plus the card type (Appendix E-2b); a **Totals Request** is **Segment 105** with one bucket per **Card Label**.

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

**Coverage of the main report:** every section of [Fleetcor2_Fleet_Defect_Demo_Sheet.md](<Fleetcor2_Fleet_Defect_Demo_Sheet.md>) and every card of [Fleetcor2_Fleet_Defect_Sheet_Easy_Read.md](<Fleetcor2_Fleet_Defect_Sheet_Easy_Read.md>) has a row here.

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

§ Purpose and scope: readiness of the 378 TCs (378 `pending_sme`)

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

§ Defect 1: Follow-on steps send the keyed card's expiry as MMYY instead of YYMM (`D-16`; 59 TCs)

</td>
<td align="left" valign="top">

10

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 2: Other negative tests that break a second rule besides the one under test (`D-09`; 116 TCs)

</td>
<td align="left" valign="top">

2, 4, 23-24

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 3: Totals Request does not match the transactions of the flow (`D-01`; 18 TCs)

</td>
<td align="left" valign="top">

1

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 4: Negative tests whose premise is not in ATL105 - the expected decline is not justified (`C-02`; 3 TCs)

</td>
<td align="left" valign="top">

11

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 5: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready (`I-01`; 377 TCs)

</td>
<td align="left" valign="top">

18

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 6: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) (`D-11`; 260 TCs)

</td>
<td align="left" valign="top">

3, 23-25

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 7: 'Different terminal' negative tests use a terminal BUYPASS does not know (`C-07`; 26 TCs)

</td>
<td align="left" valign="top">

26

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 8: Expiry format for stored credentials (entry mode 10) not stated (`S-01`; 50 TCs)

</td>
<td align="left" valign="top">

14

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 9: Totals Request device versions are generated placeholders (`I-05`; 36 TCs)

</td>
<td align="left" valign="top">

19

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 10: Totals: Authorization Only (AO) bucket after the flow (`S-02`; 6 TCs)

</td>
<td align="left" valign="top">

15

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 11: Expected Response Code not stated for a step, or several codes accepted (`C-04`; 114 TCs)

</td>
<td align="left" valign="top">

9

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 12: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (`I-12`; 36 TCs)

</td>
<td align="left" valign="top">

20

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

§ Defect 14: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (`Q-03`; 35 TCs)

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

No defect row: 1 × Information, 4 × Intended violation of a negative test (correct) in the sheet's examples; validator groups `INFO` 180 TC findings, `N-01` 64 TC findings, `V-01` 27 TC findings (N-01 = intended violation of a negative test, INFO = information, V-01 = rule not applicable)

</td>
</tr>
<tr>
<td align="left" valign="top">

§ AI review (Copilot): 22 recorded results

</td>
<td align="left" valign="top">

NEEDS_SME 10 (rows 9-17); REJECTED 6 (rows 23-26); CONFIRMED 4 (rows 1-2, 20); COMPLIANT 2 (no defect; listed in the technical sheet)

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

Easy-read card 7: Negative tests whose premise is not in ATL105 - the expected decline is not justified (`C-02`)

</td>
<td align="left" valign="top">

11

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

Easy-read card 9: The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

24

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 10: Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

25

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 11: Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

3

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 12: Expected Response Code not stated for a step, or several codes accepted (`C-04`)

</td>
<td align="left" valign="top">

9

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 13: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (`Q-03`)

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

**18 TCs**<br>TC-017977 → TD-TC-017977.step1.auth-only.json, TD-TC-017977.step2.completion.json, TD-TC-017977.step3.totals.json<br>TC-017978 → TD-TC-017978.step1.auth-only.json, TD-TC-017978.step2.totals.json<br>TC-017990 → TD-TC-017990.step1.auth-only.json, TD-TC-017990.step2.completion.json, TD-TC-017990.step3.totals.json<br>TC-017991 → TD-TC-017991.step1.auth-only.json, TD-TC-017991.step2.totals.json<br>TC-018003 → TD-TC-018003.step1.auth-only.json, TD-TC-018003.step2.completion.json, TD-TC-018003.step3.totals.json<br>TC-018004 → TD-TC-018004.step1.auth-only.json, TD-TC-018004.step2.totals.json<br>TC-018016 → TD-TC-018016.step1.auth-only.json, TD-TC-018016.step2.completion.json, TD-TC-018016.step3.totals.json<br>TC-018017 → TD-TC-018017.step1.auth-only.json, TD-TC-018017.step2.totals.json<br>TC-018029 → TD-TC-018029.step1.auth-only.json, TD-TC-018029.step2.completion.json, TD-TC-018029.step3.totals.json<br>TC-018030 → TD-TC-018030.step1.auth-only.json, TD-TC-018030.step2.totals.json<br>TC-018041 → TD-TC-018041.step1.auth-only.json, TD-TC-018041.step2.completion.json, TD-TC-018041.step3.totals.json<br>TC-018042 → TD-TC-018042.step1.auth-only.json, TD-TC-018042.step2.totals.json<br>TC-018052 → TD-TC-018052.step1.return.json, TD-TC-018052.step2.void-return.json, TD-TC-018052.step3.totals.json<br>TC-018061 → TD-TC-018061.step1.return.json, TD-TC-018061.step2.void-return.json, TD-TC-018061.step3.totals.json<br>TC-018070 → TD-TC-018070.step1.return.json, TD-TC-018070.step2.void-return.json, TD-TC-018070.step3.totals.json<br>TC-018079 → TD-TC-018079.step1.return.json, TD-TC-018079.step2.void-return.json, TD-TC-018079.step3.totals.json<br>TC-018088 → TD-TC-018088.step1.return.json, TD-TC-018088.step2.void-return.json, TD-TC-018088.step3.totals.json<br>TC-018096 → TD-TC-018096.step1.return.json, TD-TC-018096.step2.void-return.json, TD-TC-018096.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(The final totals do not add up the approved transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**The final totals do not add up the approved transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Why (AI review):** Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation.<br><br>**Review:** ❌ confirmed by the AI review on TC-017977 (result `745100aa`, high confidence); the other 17 listed TCs carry the same validator finding and were not reviewed one by one.<br><br>**Fix:** count 00001, amount 00001500, grand total 00001500 for this flow<br><br>**Specification check:**<br>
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
**Detailed report:** [easy-read card 2](<Fleetcor2_Fleet_Defect_Sheet_Easy_Read.md#p2>) · [technical sheet, Defect 3](<Fleetcor2_Fleet_Defect_Demo_Sheet.md#d3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017977** (BR16_TS7_TC11)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-017977.step1.auth-only.json`, `TD-TC-017977.step2.completion.json`, `TD-TC-017977.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-017977.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `3` + `001`<br>• **Account Number** = **`5568308352703441`**<br>• **Card Discretionary Block Data** = **`31041014308309363312`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-017977.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5568308352703441`**<br>• **Card Discretionary Block Data** = **`3104`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`OHYYLY`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-017977.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Card Label** = **`FL  `**<br>• **Card Type Total Count** = **`00001`** ✅ (matches the expected value)<br>• **Card Type Total Amount** = **`00000000`** ❌<br>• **Grand Total** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-017977.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_data/TD-TC-017977.step3.totals.json#L5) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r2"></a>2

</td>
<td align="left" valign="top">

**1 TC**<br>TC-018158 → TD-TC-018158.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(A negative test also leaves out Table 030, a second violation)<br>`D-09`

</td>
<td align="left" valign="top">

**A negative test also leaves out Table 030, a second violation.**<br><br>This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions.<br><br>**Why (AI review):** Opened TD-TC-018158.json and its sidecar. The step is a credential-on-file transaction (entry mode 10) and sends no Table 030; the negative objective ('Enhanced Fleet Request (segment 145) omitted where p.561 requires it') targets another rule, so the missing table is a second violation.<br><br>**Review:** ❌ confirmed by the AI review on TC-018158 (result `14960717`, high confidence).<br><br>**Fix:** Table 030 (10 characters) for the certified terminal<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.561** (printed Appendix I-19), Appendix I. Variable Information Data Layouts - POS Condition Code (Table 030): "Required for all EMV transactions, all internet based transactions (Ex: Mobile Commerce, ecommerce and In App), and all Credential on File transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=561)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)<br>
**ATL105 2026-3, PDF p.561** (printed Appendix I-19): definition of Table 030 POS Condition Code (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=561)<br>
**VARINFO-RULE-044** (compendium p.258) [AI review]: "EMV, internet (mCommerce, eCommerce, In-App) or COF txn → Table 030 present, 10 chars" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=258)<br>
**VARINFO-RULE-044** (compendium p.258): "EMV, internet (mCommerce, eCommerce, In-App) or COF txn → Table 030 present, 10 chars pI-19" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=258)<br>
**Compendium p.232**: Table 030 POS Condition Code, the table in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=232)<br><br>
**Detailed report:** [easy-read card 1](<Fleetcor2_Fleet_Defect_Sheet_Easy_Read.md#p1>) · [technical sheet, Defect 2](<Fleetcor2_Fleet_Defect_Demo_Sheet.md#d2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018158** (BR16_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined"*<br>**Goal:** Enhanced Fleet Request (segment 145) omitted where p.561 requires it<br>**File:** `TD-TC-018158.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5533007307768614`**<br>• **Card Discretionary Block Data** = **`1227`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 101 (Fleet), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Segment 102 (Product Code), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Segment 111 (Variable Information), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ❌<br>• **Actual** = `tables sent: 005, 031` ❌<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-018158.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_data/TD-TC-018158.json#L58) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r3"></a>3

</td>
<td align="left" valign="top">

**3 TCs**<br>TC-017800 → TD-TC-017800.json<br>TC-018162 → TD-TC-018162.json<br>TC-018171 → TD-TC-018171.json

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
**Detailed report:** [easy-read card 11](<Fleetcor2_Fleet_Defect_Sheet_Easy_Read.md#p11>) · [technical sheet, Defect 6](<Fleetcor2_Fleet_Defect_Demo_Sheet.md#d6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017800** (BR16_TS1_TC35)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-017800.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `S` + `001`<br>• **Account Number** = **`5533174473651832`**<br>• **Card Discretionary Block Data** = **`2904`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **empty** ⚠️<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 101 (Fleet), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Segment 102 (Product Code), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Segment 111 (Variable Information), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What the checker reports.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-017800.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_data/TD-TC-017800.json#L23) → Standard Message Data Segment (Segment 100) → `ApprovalNumber`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r4"></a>4

</td>
<td align="left" valign="top">

**2 TCs**<br>TC-018148 → TD-TC-018148.json<br>TC-018154 → TD-TC-018154.json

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
**Detailed report:** [easy-read card 6](<Fleetcor2_Fleet_Defect_Sheet_Easy_Read.md#p6>) · [technical sheet, Defect 2](<Fleetcor2_Fleet_Defect_Demo_Sheet.md#d2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018148** (BR16_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Partial Approval Indicator one byte over its documented maximum length (1) → declined"*<br>**Goal:** Partial Approval Indicator one byte over its documented maximum length (1)<br>**File:** `TD-TC-018148.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `089`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `3` + `001`<br>• **Account Number** = **`5533685368752864`**<br>• **Card Discretionary Block Data** = **`28111019265294661612`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 101 (Fleet), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Segment 102 (Product Code), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Segment 111 (Variable Information), Length `026`.** ⚠️<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What the checker reports.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Check by hand:** step 1, [TD-TC-018148.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_data/TD-TC-018148.json#L58) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r5"></a>5

</td>
<td align="left" valign="top">

**35 TCs**<br>TC-017764, TC-017771, TC-017780, TC-017803, TC-017810, TC-017819<br>TC-017836, TC-017843, TC-017852, TC-017869, TC-017876, TC-017885<br>TC-017902, TC-017909, TC-017918, TC-017935, TC-017942, TC-017951<br>TC-018142 to TC-018158 (17 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 quote cited in the test case is not word for word on its page)<br>`Q-03`

</td>
<td align="left" valign="top">

**The ATL105 quote cited in the test case is not word for word on its page.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [easy-read card 13](<Fleetcor2_Fleet_Defect_Sheet_Easy_Read.md#p13>) · [technical sheet, Defect 14](<Fleetcor2_Fleet_Defect_Demo_Sheet.md#d14>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017764** (BR16_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-017764.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560924122873021`**<br>• **Card Discretionary Block Data** = **`30071014091158853112`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 101 (Fleet), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Segment 102 (Product Code), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Segment 111 (Variable Information), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What the checker reports.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L2)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r6"></a>6

</td>
<td align="left" valign="top">

**No TC exists** for these codes<br>Source: `fleetcor2_fleet\test_cases\coverage_report.json` →<br>• `dimension_codes.transaction_type.missing` = `4`, `5`<br>• `dimension_codes.card_type.missing` = `053`, `059`, `060`, `070`, `071`, `080`, `081`, `083`<br>• `dimension_codes.entry_mode.missing` = `80`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(spec values never tested)

</td>
<td align="left" valign="top">

**Transaction types `4`, `5` and card types `053`, `059`, `060`, `070`, `071`, `080`, `081`, `083` and POS entry mode `80` are expected but never used by a positive test case.**<br><br>The generator's own coverage report lists, per dimension, the codes it **expects** for this BR and the codes that appear **in a positive** test:<br>• **Transaction types** (Appendix G, compendium p.276): expects 5, positive tests use 3; missing: **`4`** = *Customer-activated Purchase/Capture Customer-activated purchase completion*; **`5`** = *Customer-activated Authorization Only Customer-activated authorization only (no draft capture)*<br>• **Card types** (Appendix E-2b, compendium p.274): expects 9, positive tests use 1; missing: **`053`** = *ExxonMobil Fleet Fleet*; **`059`** = *Wright Express Fleet*; **`060`** = *Voyager℠ Fleet*; **`070`** = *Valero Fleet Fleet*; **`071`** = *Fleet One Fleet*; **`080`** = *MasterCard® fleet Fleet*; **`081`** = *Fuelman/Gascard Fleet*; **`083`** = *Cardlock Fuel System, Inc. fleet Fleet (only in this table, not in Table Load table)*<br>• **POS entry modes** (Appendix J, compendium p.280): expects 8, positive tests use 7; missing: **`80`** = *Chip card capable – unaltered track data read (contact EMV fallback to swiped)*<br><br>**Effect:** if the host mishandles these values, no positive test of this BR would catch it.<br><br>**Fix:** add at least one happy-path TC per missing code, or record an SME decision that the code is out of scope for this BR.

</td>
<td align="left" valign="top">

**Reference test case:** **TC-017763** (BR16_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Why this one:** it is the BR's first happy path; a test for a missing code would be this message with only that code changed.<br>**File:** `TD-TC-017763.step1.purchase.json`, `TD-TC-017763.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-017763.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560938169301878`**<br>• **Card Discretionary Block Data** = **`30071017813350643712`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`033`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br><br>**Step 2 file: `TD-TC-017763.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5560938169301878`**<br>• **Card Discretionary Block Data** = **`3007`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`2ILX2T`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br><br>**What is missing.** no positive TC uses transaction types `4`, `5` (coverage report `in_a_positive` = `0`, `3`, `7`); no positive TC uses card types `053`, `059`, `060`, `070`, `071`, `080`, `081`, `083` (coverage report `in_a_positive` = `001`); no positive TC uses POS entry modes `80` (coverage report `in_a_positive` = `01`, `02`, `10`, `79`, `82`, `90`, `91`) ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r7"></a>7

</td>
<td align="left" valign="top">

**45 scenarios with no test cases** (no TD files exist)<br>• 15 × `@SUPERMARKET-ATTENDED`<br>• 15 × `@MAIL_ORDER-ATTENDED`<br>• 15 × `@UTILITIES-ATTENDED`<br>Source: `fleetcor2_fleet\test_cases\coverage_report.json` → `scenarios.without_test_cases`; `skips_by_reason`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(scenarios deferred / skipped)

</td>
<td align="left" valign="top">

**45 of the 93 planned scenarios (48%) produced no test cases.**<br><br>A **scenario** is a combination of card program, transaction, entry mode and merchant context. The generator planned **93** for this BR and built test cases for **48**.<br><br>**Why the others are missing:**<br>• **15 scenarios**: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **15 scenarios**: *"deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **15 scenarios**: *"deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br><br>**Effect:** whole merchant contexts are untested until the SME decides.<br><br>**Fix:** get the SME decision on the deferred contexts, then regenerate.

</td>
<td align="left" valign="top">

**Example scenario (no test data):** **`TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED`**<br><br>**Step 1: Is there a TC?** No. The coverage report lists it under `scenarios.without_test_cases`, so no `TD-TC-…json` file exists.<br><br>**Step 2: Why not?** The coverage report gives the reason: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*.<br><br>**Step 3: Action.** The SME decides on the context → the generator regenerates → TCs and TDs are created.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r8"></a>8

</td>
<td align="left" valign="top">

**All 378 TCs** (rules are only checked inside other tests)<br>Source: `fleetcor2_fleet\test_cases\coverage_report.json` → `rules`:<br>• `linked_request_rules` = **417**<br>• `tested_by_own_test_case` = **0**<br>• `referenced_on_happy_paths` = **417**<br>• `response_check_rules` = **15**

</td>
<td align="left" valign="top">

**Coverage gap**<br>(no dedicated test per spec rule)

</td>
<td align="left" valign="top">

**None of the 417 request rules has its own dedicated test case.**<br><br>The generator linked **417** spec rules to the request messages of this BR. `referenced_on_happy_paths` = 417: they are checked as side conditions inside happy-path tests, and `tested_by_own_test_case` = **0**. This BR has 118 negative / boundary TCs (`negative_share` = 0.312).<br><br>**Effect:** a happy path proves that a correct message is accepted; it does not prove that a wrong one is rejected.<br><br>**Fix:** treat the rule coverage as indirect only, and add focused negative TCs for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry), each breaking **one** rule.

</td>
<td align="left" valign="top">

**Example test case:** **TC-017763** (BR16_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**File:** `TD-TC-017763.step1.purchase.json`, `TD-TC-017763.step2.reversal.json`<br><br>**Step 1: What the TC carries.** **23 `rule_checks`**, for example:<br>• **`LEG-TXN-TYPE`**: Prompt Code positions 1-1 must be in `0` (*Appendix G Transaction Type of the leg (element 78 p.400-401)*); sent `0` ✅<br>• **`LEG-CARD-TYPE`**: Prompt Code positions 2-4 must be in `001` (*Appendix E card type (element 78 p.400-401)*); sent `001` ✅<br>• **`LEG-ENTRY-MODE`**: Table 005 positions 1-2 must be in `90` (*Appendix J PAN Entry Mode (Table 005 positions 1-2, p.638; follow-on 90 → 02)*); sent `90` ✅<br><br>**Step 2: What this proves.** Only that a **correct** value is accepted.<br><br>**Step 3: What is missing.** The coverage report counts `tested_by_own_test_case` = 0: no TC was built to break one of these rules on its own and expect the decline.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r9"></a>9

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-017763 → TD-TC-017763.step1.purchase.json, TD-TC-017763.step2.reversal.json (NEEDS_SME `78eda478`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (113):**<br>TC-017785 to TC-017787 (3 TCs)<br>TC-017789 to TC-017792 (4 TCs)<br>TC-017800, TC-017802<br>TC-017824 to TC-017826 (3 TCs)<br>TC-017828 to TC-017831 (4 TCs)<br>TC-017857 to TC-017859 (3 TCs)<br>TC-017861 to TC-017864 (4 TCs)<br>TC-017890 to TC-017892 (3 TCs)<br>TC-017894 to TC-017897 (4 TCs)<br>TC-017921 to TC-017923 (3 TCs)<br>TC-017925 to TC-017928 (4 TCs)<br>TC-017956 to TC-017958 (3 TCs)<br>TC-017960 to TC-017963 (4 TCs)<br>TC-017973, TC-017974, TC-017986, TC-017987, TC-017999, TC-018000<br>TC-018012, TC-018013, TC-018025, TC-018026, TC-018037, TC-018038<br>TC-018046 to TC-018053 (8 TCs)<br>TC-018056 to TC-018062 (7 TCs)<br>TC-018065 to TC-018071 (7 TCs)<br>TC-018074 to TC-018080 (7 TCs)<br>TC-018083 to TC-018089 (7 TCs)<br>TC-018091 to TC-018097 (7 TCs)<br>TC-018107, TC-018110, TC-018113, TC-018116, TC-018119<br>TC-018136 to TC-018140 (5 TCs)<br>TC-018162, TC-018163, TC-018171, TC-018172<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`C-04`

</td>
<td align="left" valign="top">

**The test case accepts several response codes or leaves the expected code open.**<br><br>The definition accepts more than one Response Code (or none) for a step. Without a verified single code the test cannot fail for the right reason; the code must come from BUYPASS or a reference run.<br><br>**Action:** An operation-specific Response Code oracle<br><br>
**Recorded reviews:** `78eda478`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Fleetcor2_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 11](<Fleetcor2_Fleet_Defect_Demo_Sheet.md#d11>) · [easy-read card 12](<Fleetcor2_Fleet_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017763** (BR16_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-017763.step1.purchase.json`, `TD-TC-017763.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Expected Response Code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-017763.step1.purchase.json, TD-TC-017763.step2.reversal.json. ⚠️<br><br>**Step 4: Action.** An operation-specific Response Code oracle

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r10"></a>10

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-017848 → TD-TC-017848.step1.purchase.json, TD-TC-017848.step2.reversal.json (NEEDS_SME `7b045802`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (58):**<br>TC-017849 to TC-017851 (3 TCs)<br>TC-017857 to TC-017864 (8 TCs)<br>TC-017881 to TC-017884 (4 TCs)<br>TC-017890 to TC-017897 (8 TCs)<br>TC-017914 to TC-017917 (4 TCs)<br>TC-017921 to TC-017928 (8 TCs)<br>TC-017999, TC-018000, TC-018012, TC-018013, TC-018025, TC-018026<br>TC-018066 to TC-018070 (5 TCs)<br>TC-018075 to TC-018079 (5 TCs)<br>TC-018084 to TC-018088 (5 TCs)<br>TC-018113, TC-018116<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`D-16`

</td>
<td align="left" valign="top">

**The follow-on expiry format is stated only for credit, debit and stored value cards.**<br><br>The follow-on step repeats the keyed MMYY expiry, which read as YYMM is not a valid month. ATL105 states the YYMM follow-on format for credit, debit and stored value processing, but not for these card families; the statement is not generalized.<br><br>**Action:** BUYPASS-confirmed follow-on card data format for Fleetcor2 Fleet (if YYMM as for credit, debit and stored value: 2908)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15) [AI review]: "followed by the 4 digit Expiration Date (Storage format – YYMM)" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br><br>
**Recorded reviews:** `7b045802`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Fleetcor2_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 1](<Fleetcor2_Fleet_Defect_Demo_Sheet.md#d1>) · [easy-read card 3](<Fleetcor2_Fleet_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017848** (BR16_TS3_TC12)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-017848.step1.purchase.json`, `TD-TC-017848.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 -> CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0829 (step 1 keyed MMYY 0829; Table 005=011)` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-017848.step1.purchase.json and TD-TC-017848.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0829) and repeats 0829, which read in the storage format YYMM is month 29 - not a valid month. ATL105 states the YYMM follow-on storage format for credit, debit and stored value processing, but not for fleet card processing; that statement is not generalized to Fleetcor2 Fleet. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed follow-on card data format for Fleetcor2 Fleet (if YYMM as for credit, debit and stored value: 2908)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r11"></a>11

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-017799 → TD-TC-017799.json (NEEDS_SME `86086382`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (2):**<br>TC-018142 → TD-TC-018142.json<br>TC-018158 → TD-TC-018158.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`C-02`

</td>
<td align="left" valign="top">

**Fleet transaction support is defined outside ATL105.**<br><br>The validator checks the negative premise against the credit card list, but Section 10.6 refers fleet card processing requirements to a separate BUYPASS document.<br><br>**Action:** BUYPASS / Petroleum Industry Processing Specifications: is Mail/Phone Reversal supported for Fleetcor2 Fleet?<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.121** (printed 10-44) [AI review]: "Please refer to the most recent version of the following documents for fleet card processing requirements" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=121>)<br><br>
**Recorded reviews:** `86086382`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Fleetcor2_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 4](<Fleetcor2_Fleet_Defect_Demo_Sheet.md#d4>) · [easy-read card 7](<Fleetcor2_Fleet_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017799** (BR16_TS1_TC34)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Fleetcor2 Fleet card (transaction not supported) → declined<br>**File:** `TD-TC-017799.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Test objective (negative premise)`<br><br>**Step 2: What the test data sends / setup.** `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Fleetcor2 Fleet card (transaction not supported) -> dec` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-017799.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of Fleetcor2 Fleet, and Section 10.6 sends fleet card processing requirements to a separate document, so ATL105 alone cannot confirm or reject that the transaction is unsupported. ⚠️<br><br>**Step 4: Action.** BUYPASS / Petroleum Industry Processing Specifications: is Mail/Phone Reversal supported for Fleetcor2 Fleet?

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r12"></a>12

</td>
<td align="left" valign="top">

**1 reviewed TC** (2 results)<br>TC-017902 → TD-TC-017902.json (NEEDS_SME `41853ed1`, NEEDS_SME `46cb0198`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Response tables that depend on a request flag cannot be checked from the request alone.**<br><br>These v2026-5 rules describe tables the host returns (K-034, K-038, K-039, K-044, K-045, K-046, K-047) only when the request sets the matching Table 049 sub-table. The opened requests were checked for the flag, but no captured host response is delivered, so the returned table's presence, value and length cannot be certified from the test data.<br><br>**Action:** Check each returned table against its request flag once a captured host response is available<br><br>**Specification check:**<br>
**ADDINFO-RULE-058** (compendium p.265) [AI review]: "Table 039 returned only when request had I-049/26" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=265>)<br>
**ADDINFO-RULE-061** (compendium p.265) [AI review]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=265>)<br><br>
**Recorded reviews:** `41853ed1` · `46cb0198`; **NEEDS_SME** 2; confidence `medium` 2<br>**Detailed report:** [technical sheet, AI review](<Fleetcor2_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017902** (BR16_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-017902.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/26; response K-039`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; gating sub-table 26 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-017902.json and its sidecar. The request lacks Table 049 sub-table 26, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Check a returned Table 039 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r13"></a>13

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-017783 → TD-TC-017783.json (NEEDS_SME `6103dfed`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The Incremental Authorization transaction number is still a client / simulator value.**<br><br>Table 082 carries an awaited client value. A single original request with a provisional value cannot show that the number is unique per terminal or that it is repeated on every follow-on of the series.<br><br>**Action:** Unique TTN per open original IA; retained across its series<br><br>**Specification check:**<br>
**VARINFO-RULE-196** (compendium p.263) [AI review]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=263>)<br><br>
**Recorded reviews:** `6103dfed`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Fleetcor2_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017783** (BR16_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-017783.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 -> Table 082`<br><br>**Step 2: What the test data sends / setup.** `5764; awaiting_client_value` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-017783.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. ⚠️<br><br>**Step 4: Action.** Unique TTN per open original IA; retained across its series

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r14"></a>14

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-017902 → TD-TC-017902.json (NEEDS_SME `abc3356d`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (49):**<br>TC-017903 to TC-017907 (5 TCs)<br>TC-017909 to TC-017912 (4 TCs)<br>TC-017914 to TC-017931 (18 TCs)<br>TC-017934<br>TC-018021 to TC-018032 (12 TCs)<br>TC-018083 to TC-018090 (8 TCs)<br>TC-018158<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-01`

</td>
<td align="left" valign="top">

**The expiry format for stored credentials (entry mode 10) is not stated in ATL105.**<br><br>The requests use stored-credential entry mode 10. The only expiry-format rule read (MMYY) is for manually keyed cards and cannot decide the stored-credential layout.<br><br>**Action:** Clarify the expiry format for stored credentials<br><br>**Specification check:**<br>
**ELEM-A-RULE-036** (compendium p.80) [AI review]: "Manually keyed card → expiration date MMYY in No. 12" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=80>)<br><br>
**Recorded reviews:** `abc3356d`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Fleetcor2_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 8](<Fleetcor2_Fleet_Defect_Demo_Sheet.md#d8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017902** (BR16_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-017902.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 -> CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0428` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-017902.json. The opened request uses stored-credential entry mode 10, not manual entry. The cited MMYY rule is conditional on manually keyed cards and cannot decide the stored-credential layout. ⚠️<br><br>**Step 4: Action.** Clarify the expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r15"></a>15

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-017977 → TD-TC-017977.step1.auth-only.json, TD-TC-017977.step2.completion.json, TD-TC-017977.step3.totals.json (NEEDS_SME `a72e5124`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (5):**<br>TC-017990 → TD-TC-017990.step1.auth-only.json, TD-TC-017990.step2.completion.json, TD-TC-017990.step3.totals.json<br>TC-018003 → TD-TC-018003.step1.auth-only.json, TD-TC-018003.step2.completion.json, TD-TC-018003.step3.totals.json<br>TC-018016 → TD-TC-018016.step1.auth-only.json, TD-TC-018016.step2.completion.json, TD-TC-018016.step3.totals.json<br>TC-018029 → TD-TC-018029.step1.auth-only.json, TD-TC-018029.step2.completion.json, TD-TC-018029.step3.totals.json<br>TC-018041 → TD-TC-018041.step1.auth-only.json, TD-TC-018041.step2.completion.json, TD-TC-018041.step3.totals.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-02`

</td>
<td align="left" valign="top">

**The AO bucket after an Authorization Only flow is not settled.**<br><br>The grand total excludes the AO category, but the rules read do not settle a separate AO bucket after the flow; the arithmetic finding of the same flow is reviewed separately.<br><br>**Action:** Clarify the AO bucket treatment after the flow<br><br>**Specification check:**<br>
**CODE-RULE-053** (compendium p.292) [AI review]: "Grand total excludes AO, SV1, SV3, SV4, HD" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=292>)<br><br>
**Recorded reviews:** `a72e5124`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Fleetcor2_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 10](<Fleetcor2_Fleet_Defect_Demo_Sheet.md#d10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017977** (BR16_TS7_TC11)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-017977.step1.auth-only.json`, `TD-TC-017977.step2.completion.json`, `TD-TC-017977.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 -> AO bucket`<br><br>**Step 2: What the test data sends / setup.** `FL  ` ⚠️<br><br>**Step 3: Conclusion.** Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-017977.step1.auth-only.json, TD-TC-017977.step2.completion.json, TD-TC-017977.step3.totals.json. ⚠️<br><br>**Step 4: Action.** Clarify the AO bucket treatment after the flow

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r16"></a>16

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-018053 → TD-TC-018053.step1.return.json, TD-TC-018053.step2.totals.json (NEEDS_SME `b0581346`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (5):**<br>TC-018062 → TD-TC-018062.step1.return.json, TD-TC-018062.step2.totals.json<br>TC-018071 → TD-TC-018071.step1.return.json, TD-TC-018071.step2.totals.json<br>TC-018080 → TD-TC-018080.step1.return.json, TD-TC-018080.step2.totals.json<br>TC-018089 → TD-TC-018089.step1.return.json, TD-TC-018089.step2.totals.json<br>TC-018097 → TD-TC-018097.step1.return.json, TD-TC-018097.step2.totals.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-06`

</td>
<td align="left" valign="top">

**ATL105 does not define the sign of a negative totals amount after a return.**<br><br>A Merchandise Return reduces the dollar total; no signed representation of a negative amount is defined and the sidecars await the device totals.<br><br>**Action:** BUYPASS-confirmed encoding of a negative amount after the return<br><br>**Specification check:**<br>
**CODE-RULE-052** (compendium p.292) [AI review]: "Merchandise Return +count/−amount" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=292>)<br><br>
**Recorded reviews:** `b0581346`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Fleetcor2_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 13](<Fleetcor2_Fleet_Defect_Demo_Sheet.md#d13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018053** (BR16_TS13_TC8)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-018053.step1.return.json`, `TD-TC-018053.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 -> totals`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-018053.step1.return.json, TD-TC-018053.step2.totals.json. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed encoding of a negative amount after the return

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r17"></a>17

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-017776 → TD-TC-017776.step1.purchase.json, TD-TC-017776.step2.reversal.json (NEEDS_SME `a73d8e90`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`C-05`

</td>
<td align="left" valign="top">

**The requests use another brand's card type.**<br><br>The network's requests use the Appendix E-2b card type of a different program (for example Valero 050 for every proprietary network, BUYPASS fleet 001 for most fleet networks, Certegy 041 for both check networks, Phone 078 for gift cards). ATL105 does not map authorizers to card types, so BUYPASS must confirm the card type of each network.<br><br>**Action:** The Appendix E-2b card type BUYPASS uses for Fleetcor2 Fleet<br><br>**Specification check:**<br>
**compendium p.274** [AI review]: "001 BUYPASS fleet Fleet" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=274>)<br><br>
**Recorded reviews:** `a73d8e90`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Fleetcor2_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017776** (BR16_TS1_TC13)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-017776.step1.purchase.json`, `TD-TC-017776.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 -> PromptCode -> CardType`<br><br>**Step 2: What the test data sends / setup.** `0001 (001 BUYPASS fleet Fleet); card type 001 in 581 of 581 test data files with a financial Prompt Code` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-017776.step1.purchase.json and counted the card types of the network's test data. This is the Fleetcor2 Fleet business requirement (Appendix C authorizer 15 Fleetcor2 Fleet), but its requests use the card type that Appendix E-2b assigns to '001 BUYPASS fleet Fleet'. ATL105 does not map authorizers to card types, so the card type to use must be confirmed by BUYPASS; the validator's 'not 020' expectation is not the answer (reviewed separately). ⚠️<br><br>**Step 4: Action.** The Appendix E-2b card type BUYPASS uses for Fleetcor2 Fleet

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r18"></a>18

</td>
<td align="left" valign="top">

**377 TCs** (validator rule `TERMINAL_PLACEHOLDER`)<br>TC-017763 to TC-017769 (7 TCs)<br>TC-017771 to TC-017774 (4 TCs)<br>TC-017776 to TC-017780 (5 TCs)<br>TC-017782 to TC-017795 (14 TCs)<br>TC-017797 to TC-017808 (12 TCs)<br>TC-017810 to TC-017813 (4 TCs)<br>TC-017815 to TC-017819 (5 TCs)<br>TC-017821 to TC-017834 (14 TCs)<br>TC-017836 to TC-017841 (6 TCs)<br>TC-017843 to TC-017846 (4 TCs)<br>TC-017848 to TC-017852 (5 TCs)<br>TC-017854 to TC-017867 (14 TCs)<br>TC-017869 to TC-017874 (6 TCs)<br>TC-017876 to TC-017879 (4 TCs)<br>TC-017881 to TC-017885 (5 TCs)<br>TC-017887 to TC-017900 (14 TCs)<br>TC-017902 to TC-017907 (6 TCs)<br>TC-017909 to TC-017912 (4 TCs)<br>TC-017914 to TC-017931 (18 TCs)<br>TC-017934 to TC-017940 (7 TCs)<br>TC-017942 to TC-017945 (4 TCs)<br>TC-017947 to TC-017951 (5 TCs)<br>TC-017953 to TC-017966 (14 TCs)<br>TC-017968 to TC-017978 (11 TCs)<br>TC-017980 to TC-017991 (12 TCs)<br>TC-017993 to TC-018004 (12 TCs)<br>TC-018006 to TC-018017 (12 TCs)<br>TC-018019 to TC-018042 (24 TCs)<br>TC-018044 to TC-018053 (10 TCs)<br>TC-018055 to TC-018062 (8 TCs)<br>TC-018064 to TC-018071 (8 TCs)<br>TC-018073 to TC-018080 (8 TCs)<br>TC-018082 to TC-018097 (16 TCs)<br>TC-018099 to TC-018105 (7 TCs)<br>TC-018107 to TC-018140 (34 TCs)<br>TC-018142 to TC-018151 (10 TCs)<br>TC-018153 to TC-018176 (24 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Terminal Identifier is a generated placeholder)<br>`I-01`

</td>
<td align="left" valign="top">

**The Terminal Identifier is a generated placeholder, yet the test cases are marked ready.**<br><br>**What the validator reports:**<br>• The Terminal Identifier is a placeholder: The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.<br><br>**BA explanation:** *"Every request uses a made-up terminal. BUYPASS only accepts terminals it has set up, so these tests cannot run until the real Terminal ID is supplied - and they should not be 'ready' until then."*<br><br>**Expected:** Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.<br><br>**How to check:** merchant_provenance = placeholder; flags MERCHANT_PLACEHOLDER.<br><br>**Action:**<br>• Client / BUYPASS supply the real Terminal Identifier of the merchant's terminal; every step uses it and the Segment 100 length is recalculated.<br>• A test case with a placeholder terminal has a status other than 'ready'.<br>• A regression check flags 'ready' test cases whose merchant is a placeholder.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "The Terminal Identifier must be assigned by and set up at BUYPASS." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code)." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br><br>
**Detailed report:** [technical sheet, Defect 5](<Fleetcor2_Fleet_Defect_Demo_Sheet.md#d5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017763** (BR16_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-017763.step1.purchase.json`, `TD-TC-017763.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-017763.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560938169301878`**<br>• **Card Discretionary Block Data** = **`30071017813350643712`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`** ⚠️<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`033`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br><br>**Step 2 file: `TD-TC-017763.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5560938169301878`**<br>• **Card Discretionary Block Data** = **`3007`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`2ILX2T`**<br>• **Terminal Identifier** = **`JX41894821001`** ⚠️<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br><br>**What is awaited.** The Terminal Identifier is a placeholder ⚠️<br>• **Where** = `Standard Message Data Segment -> TerminalIdentifier (every step)`<br>• **Actual** = `JX41894821001` ⚠️<br>• **Expected** = Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location.<br><br>**Why:** The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r19"></a>19

</td>
<td align="left" valign="top">

**36 TCs** (validator rule `TOTALS_VERSION_PLACEHOLDER`)<br>TC-017792, TC-017793, TC-017831, TC-017832, TC-017864, TC-017865<br>TC-017897, TC-017898, TC-017928, TC-017929, TC-017963, TC-017964<br>TC-017977, TC-017978, TC-017990, TC-017991, TC-018003, TC-018004<br>TC-018016, TC-018017, TC-018029, TC-018030, TC-018041, TC-018042<br>TC-018052, TC-018053, TC-018061, TC-018062, TC-018070, TC-018071<br>TC-018079, TC-018080, TC-018088, TC-018089, TC-018096, TC-018097<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Totals Request device versions are generated placeholders)<br>`I-05`

</td>
<td align="left" valign="top">

**Totals Request device versions are generated placeholders.**<br><br>**What the validator reports:**<br>• The device version fields of the Totals Request are generated values: ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.<br><br>**Expected:** Use the versions of the certified device that runs the test.<br><br>**How to check:** Hardware/Software/Firmware Version hold random strings.<br><br>**Action:**<br>• Client to supply the versions of the certified device.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.379** (printed 13-46), Element 43 Hardware Version (Chapter 13): "Fixed length of four or eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=379>)<br>
**ATL105 2026-3, PDF p.407** (printed 13-74), Element 96 Software Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=407>)<br>
**ATL105 2026-3, PDF p.377** (printed 13-44), Element 39 Firmware Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=377>)<br><br>
**Detailed report:** [technical sheet, Defect 9](<Fleetcor2_Fleet_Defect_Demo_Sheet.md#d9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017792** (BR16_TS1_TC28)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-017792.step1.purchase.json`, `TD-TC-017792.step2.reversal.json`, `TD-TC-017792.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-017792.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5564196087998848`**<br>• **Card Discretionary Block Data** = **`28031017867387745212`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-017792.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5564196087998848`**<br>• **Card Discretionary Block Data** = **`2803`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`HQRDIC`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-017792.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`084`** ⚠️<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br><br>**What is awaited.** The device version fields of the Totals Request are generated values ⚠️<br>• **Where** = `TD-TC-017792.step3.totals.json -> Totals Data Segment`<br>• **Actual** = `PMIE11ET, WPM17JGI, OAHAVKE0` ⚠️<br>• **Expected** = Use the versions of the certified device that runs the test.<br><br>**Why:** ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r20"></a>20

</td>
<td align="left" valign="top">

**36 TCs** (validator rule `KB_DECLARED_STAND_IN`)<br>Reviewed by the AI: TC-017980 (CONFIRMED `cfe86e94`), TC-017782 (CONFIRMED `446b98e9`)<br>TC-017782, TC-017821, TC-017854, TC-017887, TC-017953, TC-017980<br>TC-017981, TC-017993, TC-017994, TC-018006, TC-018007, TC-018019<br>TC-018020, TC-018031, TC-018032, TC-018044, TC-018045, TC-018055<br>TC-018064, TC-018073, TC-018082, TC-018090, TC-018099, TC-018108<br>TC-018111, TC-018114, TC-018117, TC-018120, TC-018123, TC-018126<br>TC-018129, TC-018132, TC-018135, TC-018143, TC-018155, TC-018156<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value))<br>`I-12`

</td>
<td align="left" valign="top">

**Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value).**<br><br>**What the validator reports:**<br>• Declared stand-in (awaiting_client_value): Account Number: Declared stand-in: test_data_meta/TD-TC-017980.step1.auth-only.meta.json lists AccountNumber = '5126257941656831' as awaiting_client_value (replaced by client outcome test card (config/test_data/issuer_outcome_profiles.json)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5126257941656831'.<br><br>**Why it matters:** Declared stand-in: test_data_meta/TD-TC-017782.meta.json lists EncryptedPINBlockData = '616A53C7A8B7F3E336E31687E752B7FB7409' as awaiting_client_value (replaced by DUKPT KSN + PIN block from the client's online-PIN test card and key (p.382)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '616A53C7A8B7F3E336E31687E752B7FB7409'.<br><br>**Expected:** Client to supply the value; recalculate the segment length when it is filled in.<br><br>**How to check:** Open the step's test_data_meta/&lt;file&gt;.meta.json: valueSubstitutions lists the field with kind awaiting_client_value; the test case lists it in awaiting_inputs.<br><br>**Action:**<br>• Client to supply the value; recalculate the segment length when it is filled in.<br><br>**AI review:** **CONFIRMED** for TC-017980 (`cfe86e94`): Opened TD-TC-017980.step1.auth-only.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.; **CONFIRMED** for TC-017782 (`446b98e9`): Opened TD-TC-017782.json (line 16) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.<br><br>
**Detailed report:** [technical sheet, Defect 12](<Fleetcor2_Fleet_Defect_Demo_Sheet.md#d12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017980** (BR16_TS7_TC13)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** Response / oracle check: Authorization Only → Purchase/Capture → declined (issuer decline)<br>**File:** `TD-TC-017980.step1.auth-only.json`, `TD-TC-017980.step2.completion.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-017980.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`083`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `3` + `001`<br>• **Account Number** = **`5126257941656831`** ⚠️<br>• **Card Discretionary Block Data** = **`290210152042342`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-017980.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5126257941656831`**<br>• **Card Discretionary Block Data** = **`2902`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`ZKTL9I`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is awaited.** Declared stand-in (awaiting_client_value): Account Number ⚠️<br>• **Where** = `TD-TC-017980.step1.auth-only.json -> Standard Message Data Segment -> AccountNumber`<br>• **Actual** = `5126257941656831` ⚠️<br>• **Expected** = Client to supply the value; recalculate the segment length when it is filled in.<br><br>**Why:** Declared stand-in: test_data_meta/TD-TC-017980.step1.auth-only.meta.json lists AccountNumber = '5126257941656831' as awaiting_client_value (replaced by client outcome test card (config/test_data/issuer_outcome_profiles.json)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5126257941656831'.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r21"></a>21

</td>
<td align="left" valign="top">

**All 378 TCs** by status (`status` field in `test_cases.jsonl`):<br>• **`pending_sme`**: **378**<br><br>Scenario mapping (`requirements_scenarios\business_scenarios.json`): `unconfirmed` 93; open SME questions: 28<br><br>Validator result: BLOCKED 2 · FAIL 376

</td>
<td align="left" valign="top">

**Execution readiness blocker**

</td>
<td align="left" valign="top">

**None of the 378 test cases is marked ready to run; every test case waits for an SME decision on the scenario mapping.**<br><br>The generator gives every TC a **status**:<br>• **`pending_sme`** (378): the TC's scenario is not confirmed (`scenario_status` = `unconfirmed` on 378 TCs, `requires_sme` = true on 378). The generator's mapping of this BR's dimension pairs waits for an SME answer: `open_pair_questions.json` lists **28** questions (`txn_category-entry_mode` 16, `program-entry_mode` 6, `network-txn_category` 3, `program-txn_category` 3).<br><br>**Client inputs named in the TCs** (`awaiting_inputs`, TCs that name them):<br>• Terminal Identifier registered with BUYPASS (the merchant is a placeholder): 314<br>• Segment 123 SME decision: SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized' (MasterCard Token / DSRP / Visa TAVV), making Segment 123 re…: 63<br>• Segment 114 client capability: Does the merchant send SKU data?: 62<br>• Segment 153 client capability: Is the merchant entitled to First Data provisioned Network Tokens?: 62<br>• Segment 111 Variable Information Length [3] - Table 006 length follows its awaited data: 45<br>• Segment 111 Variable Information [3] - Table 006: Table 006 Currency Code Information data from the client's test data (the layout gives no single spec value) - p.555…: 45<br><br>**Effect:** the run set is generated and validated, but almost none of it can be executed yet.<br><br>**Action:** the SME answers the open mapping questions (unblocks the `pending_sme` TCs), the client supplies the awaited values (rows 18-20), and the generator rechecks the blocked TCs.

</td>
<td align="left" valign="top">

**Test case:** **TC-017763** (BR16_TS1_TC2), the BR's first happy path<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-017763.step1.purchase.json`, `TD-TC-017763.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-017763.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560938169301878`**<br>• **Card Discretionary Block Data** = **`30071017813350643712`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`033`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br><br>**Step 2 file: `TD-TC-017763.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5560938169301878`**<br>• **Card Discretionary Block Data** = **`3007`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`2ILX2T`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br><br>**Why it cannot run yet.**<br>• `status` = `pending_sme`; `scenario_status` = `unconfirmed`; `requires_sme` = `true` ⚠️<br>• Open SME questions for scenario `BR16_TS1`: `Q-network-txn_category-FLEETCOR2-AT-FLEET-PURCHASE` (pair `network-txn_category`: *Fleetcor2 (Fleet)* × *Purchase/Capture*); `Q-program-txn_category-FLEET-PURCHASE` (pair `program-txn_category`: *Fleet* × *Purchase/Capture*) and 1 more ⚠️<br>• Awaiting: *"Terminal Identifier of merchant M01 registered with the host (merchants.json terminal_id); JX41894821001 is a same-layout generated value"* ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r22"></a>22

</td>
<td align="left" valign="top">

**376 TCs** affected; **693 findings** (no test-data change for the rejected examples)<br>Validator rule → findings / TCs:<br>• `FIELD_78` (D-09/D-11) → 581 / 376<br>• `FIELD_105_13` (D-11) → 30 / 30<br>• `COF_INDICATORS_MISSING` (D-09/D-11) → 82 / 50

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(rules written for MasterCard Credit)

</td>
<td align="left" valign="top">

**The validator applies MasterCard Credit rules to this fleet BR, so these findings do not fit the card family under test.**<br><br>Validator result of this BR: FAIL 376 of 378 TCs (MasterCard Credit itself: FAIL 34 of 839). The rules concerned:<br>• **`FIELD_78`** expects Prompt Code card type 020 (Credit) on every request (row 23)<br>• **`FIELD_105_13`** expects the CC (MasterCard / Visa) bucket on every Totals Request (row 25)<br>• **`COF_INDICATORS_MISSING`** expects the MasterCard MIT/CIT table (Table 056 sub-table 09) on credential-on-file requests (row 24)<br><br>**Review:** the AI review rejected the reviewed example of each rule (rows named above). The other findings of the same rules were not reviewed one by one; they stay listed in the easy-read sheet. This is a validator limitation, not proof that every listed request is correct.<br><br>**Action (framework owners):** make these rules network-aware before the next run. **Don't raise them as test-data defects** without checking the card family's own rules.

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

**2 reviewed TCs**<br>TC-017776 → TD-TC-017776.step1.purchase.json, TD-TC-017776.step2.reversal.json (REJECTED `2d48ff57`)<br>TC-017763 → TD-TC-017763.step1.purchase.json, TD-TC-017763.step2.reversal.json (REJECTED `9abe00a8`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (374):**<br>TC-017764 to TC-017769 (6 TCs)<br>TC-017771 to TC-017774 (4 TCs)<br>TC-017777 to TC-017780 (4 TCs)<br>TC-017782 to TC-017795 (14 TCs)<br>TC-017797 to TC-017808 (12 TCs)<br>TC-017810 to TC-017813 (4 TCs)<br>TC-017815 to TC-017819 (5 TCs)<br>TC-017821 to TC-017834 (14 TCs)<br>TC-017836 to TC-017841 (6 TCs)<br>TC-017843 to TC-017846 (4 TCs)<br>TC-017848 to TC-017852 (5 TCs)<br>TC-017854 to TC-017867 (14 TCs)<br>TC-017869 to TC-017874 (6 TCs)<br>TC-017876 to TC-017879 (4 TCs)<br>TC-017881 to TC-017885 (5 TCs)<br>TC-017887 to TC-017900 (14 TCs)<br>TC-017902 to TC-017907 (6 TCs)<br>TC-017909 to TC-017912 (4 TCs)<br>TC-017914 to TC-017931 (18 TCs)<br>TC-017934 to TC-017940 (7 TCs)<br>TC-017942 to TC-017945 (4 TCs)<br>TC-017947 to TC-017951 (5 TCs)<br>TC-017953 to TC-017966 (14 TCs)<br>TC-017968 to TC-017978 (11 TCs)<br>TC-017980 to TC-017991 (12 TCs)<br>TC-017993 to TC-018004 (12 TCs)<br>TC-018006 to TC-018017 (12 TCs)<br>TC-018019 to TC-018042 (24 TCs)<br>TC-018044 to TC-018053 (10 TCs)<br>TC-018055 to TC-018062 (8 TCs)<br>TC-018064 to TC-018071 (8 TCs)<br>TC-018073 to TC-018080 (8 TCs)<br>TC-018082 to TC-018097 (16 TCs)<br>TC-018099 to TC-018105 (7 TCs)<br>TC-018107 to TC-018140 (34 TCs)<br>TC-018142 to TC-018154 (13 TCs)<br>TC-018157 to TC-018176 (20 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-09`, `D-11`

</td>
<td align="left" valign="top">

**The card type belongs to this card family; 020 Credit is not required.**<br><br>The validator expects Prompt Code card type 020 (Credit) on every request; Appendix E-2b lists the sent card type in the network's own card family (debit, EBT, fleet, proprietary, stored value, check, loyalty).<br><br>**Conclusion:** An Appendix E-2b financial card type of the fleet card family (001 is listed as '001 BUYPASS fleet Fleet'); not 020 Credit<br><br>**Specification check:**<br>
**compendium p.274** [AI review]: "001 BUYPASS fleet Fleet" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=274>)<br><br>
**Recorded reviews:** `2d48ff57` · `9abe00a8`; **REJECTED** 2; confidence `high` 2<br>**Detailed report:** [technical sheet, AI review](<Fleetcor2_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 2](<Fleetcor2_Fleet_Defect_Demo_Sheet.md#d2>) · [technical sheet, Defect 6](<Fleetcor2_Fleet_Defect_Demo_Sheet.md#d6>) · [easy-read card 4](<Fleetcor2_Fleet_Defect_Sheet_Easy_Read.md#p4>) · [easy-read card 8](<Fleetcor2_Fleet_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017776** (BR16_TS1_TC13)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-017776.step1.purchase.json`, `TD-TC-017776.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 -> PromptCode -> CardType`<br><br>**Step 2: What the test data sends / setup.** `0001 (card type 001)` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-017776.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a Fleetcor2 Fleet test and Appendix E-2b lists 001 as a financial Prompt Code card type of the fleet card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** An Appendix E-2b financial card type of the fleet card family (001 is listed as '001 BUYPASS fleet Fleet'); not 020 Credit

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r24"></a>24

</td>
<td align="left" valign="top">

**2 reviewed TCs**<br>TC-017914 → TD-TC-017914.step1.purchase.json, TD-TC-017914.step2.reversal.json (REJECTED `e02e2bbf`)<br>TC-017902 → TD-TC-017902.json (REJECTED `2e749cd5`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (48):**<br>TC-017903 to TC-017907 (5 TCs)<br>TC-017909 to TC-017912 (4 TCs)<br>TC-017915 to TC-017931 (17 TCs)<br>TC-017934<br>TC-018021 to TC-018032 (12 TCs)<br>TC-018083 to TC-018090 (8 TCs)<br>TC-018158<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-09`, `D-11`

</td>
<td align="left" valign="top">

**The MasterCard MIT/CIT table is not required for this card brand.**<br><br>The credential-on-file requests already send Table 032/08 and Table 049/02; the only missing item the validator names is Table 056 sub-table 09, which ATL105 describes for the MasterCard card type.<br><br>**Conclusion:** No Table 056 sub-table 09 for a Fleetcor2 Fleet card; the COF indicators 032/08 and 049/02 are sent<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.142** (printed 10-65) [AI review]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=142>)<br><br>
**Recorded reviews:** `e02e2bbf` · `2e749cd5`; **REJECTED** 2; confidence `high` 2<br>**Detailed report:** [technical sheet, AI review](<Fleetcor2_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 6](<Fleetcor2_Fleet_Defect_Demo_Sheet.md#d6>) · [technical sheet, Defect 2](<Fleetcor2_Fleet_Defect_Demo_Sheet.md#d2>) · [easy-read card 5](<Fleetcor2_Fleet_Defect_Sheet_Easy_Read.md#p5>) · [easy-read card 9](<Fleetcor2_Fleet_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017914** (BR16_TS5_TC12)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-017914.step1.purchase.json`, `TD-TC-017914.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 1 Segment 111 -> Table 056 sub-table 09`<br><br>**Step 2: What the test data sends / setup.** `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-017914.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a Fleetcor2 Fleet test.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** No Table 056 sub-table 09 for a Fleetcor2 Fleet card; the COF indicators 032/08 and 049/02 are sent

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r25"></a>25

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-017793 → TD-TC-017793.step1.purchase.json, TD-TC-017793.step2.totals.json (REJECTED `ec04a724`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (29):**<br>TC-017832 → TD-TC-017832.step1.purchase.json, TD-TC-017832.step2.totals.json<br>TC-017865 → TD-TC-017865.step1.purchase.json, TD-TC-017865.step2.totals.json<br>TC-017898 → TD-TC-017898.step1.purchase.json, TD-TC-017898.step2.totals.json<br>TC-017929 → TD-TC-017929.step1.purchase.json, TD-TC-017929.step2.totals.json<br>TC-017964 → TD-TC-017964.step1.purchase.json, TD-TC-017964.step2.totals.json<br>TC-017977 → TD-TC-017977.step1.auth-only.json, TD-TC-017977.step2.completion.json, TD-TC-017977.step3.totals.json<br>TC-017978 → TD-TC-017978.step1.auth-only.json, TD-TC-017978.step2.totals.json<br>TC-017990 → TD-TC-017990.step1.auth-only.json, TD-TC-017990.step2.completion.json, TD-TC-017990.step3.totals.json<br>TC-017991 → TD-TC-017991.step1.auth-only.json, TD-TC-017991.step2.totals.json<br>TC-018003 → TD-TC-018003.step1.auth-only.json, TD-TC-018003.step2.completion.json, TD-TC-018003.step3.totals.json<br>TC-018004 → TD-TC-018004.step1.auth-only.json, TD-TC-018004.step2.totals.json<br>TC-018016 → TD-TC-018016.step1.auth-only.json, TD-TC-018016.step2.completion.json, TD-TC-018016.step3.totals.json<br>TC-018017 → TD-TC-018017.step1.auth-only.json, TD-TC-018017.step2.totals.json<br>TC-018029 → TD-TC-018029.step1.auth-only.json, TD-TC-018029.step2.completion.json, TD-TC-018029.step3.totals.json<br>TC-018030 → TD-TC-018030.step1.auth-only.json, TD-TC-018030.step2.totals.json<br>TC-018041 → TD-TC-018041.step1.auth-only.json, TD-TC-018041.step2.completion.json, TD-TC-018041.step3.totals.json<br>TC-018042 → TD-TC-018042.step1.auth-only.json, TD-TC-018042.step2.totals.json<br>TC-018052 → TD-TC-018052.step1.return.json, TD-TC-018052.step2.void-return.json, TD-TC-018052.step3.totals.json<br>TC-018053 → TD-TC-018053.step1.return.json, TD-TC-018053.step2.totals.json<br>TC-018061 → TD-TC-018061.step1.return.json, TD-TC-018061.step2.void-return.json, TD-TC-018061.step3.totals.json<br>TC-018062 → TD-TC-018062.step1.return.json, TD-TC-018062.step2.totals.json<br>TC-018070 → TD-TC-018070.step1.return.json, TD-TC-018070.step2.void-return.json, TD-TC-018070.step3.totals.json<br>TC-018071 → TD-TC-018071.step1.return.json, TD-TC-018071.step2.totals.json<br>TC-018079 → TD-TC-018079.step1.return.json, TD-TC-018079.step2.void-return.json, TD-TC-018079.step3.totals.json<br>TC-018080 → TD-TC-018080.step1.return.json, TD-TC-018080.step2.totals.json<br>TC-018088 → TD-TC-018088.step1.return.json, TD-TC-018088.step2.void-return.json, TD-TC-018088.step3.totals.json<br>TC-018089 → TD-TC-018089.step1.return.json, TD-TC-018089.step2.totals.json<br>TC-018096 → TD-TC-018096.step1.return.json, TD-TC-018096.step2.void-return.json, TD-TC-018096.step3.totals.json<br>TC-018097 → TD-TC-018097.step1.return.json, TD-TC-018097.step2.totals.json

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-11`

</td>
<td align="left" valign="top">

**The totals card label matches this card family; the CC bucket does not apply.**<br><br>The validator expects the CC bucket of a MasterCard Credit card on every Totals Request; Section 9.2 lists the category that the reviewed label names (AO, TE, DS, DB, FL, PR, CK, EF).<br><br>**Conclusion:** 'FL' (Section 9.2 category of this flow), as sent<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.69** (printed 9-7) [AI review]: "FL Fleet" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=69>)<br><br>
**Recorded reviews:** `ec04a724`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<Fleetcor2_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 6](<Fleetcor2_Fleet_Defect_Demo_Sheet.md#d6>) · [easy-read card 10](<Fleetcor2_Fleet_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017793** (BR16_TS1_TC29)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-017793.step1.purchase.json`, `TD-TC-017793.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 105 -> CardLabel`<br><br>**Step 2: What the test data sends / setup.** `'FL'` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-017793.step1.purchase.json, TD-TC-017793.step2.totals.json. The totals request (line 20) uses the 'FL' category and fleet card transactions, which Section 9.2 groups under 'FL'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** 'FL' (Section 9.2 category of this flow), as sent

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r26"></a>26

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-017777 → TD-TC-017777.step1.purchase.json, TD-TC-017777.step2.reversal.json (REJECTED `29880423`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (25):**<br>TC-017779 → TD-TC-017779.step1.purchase.json, TD-TC-017779.step2.timeout-reversal.json<br>TC-017816 → TD-TC-017816.step1.purchase.json, TD-TC-017816.step2.reversal.json<br>TC-017818 → TD-TC-017818.step1.purchase.json, TD-TC-017818.step2.timeout-reversal.json<br>TC-017849 → TD-TC-017849.step1.purchase.json, TD-TC-017849.step2.reversal.json<br>TC-017851 → TD-TC-017851.step1.purchase.json, TD-TC-017851.step2.timeout-reversal.json<br>TC-017882 → TD-TC-017882.step1.purchase.json, TD-TC-017882.step2.reversal.json<br>TC-017884 → TD-TC-017884.step1.purchase.json, TD-TC-017884.step2.timeout-reversal.json<br>TC-017915 → TD-TC-017915.step1.purchase.json, TD-TC-017915.step2.reversal.json<br>TC-017917 → TD-TC-017917.step1.purchase.json, TD-TC-017917.step2.timeout-reversal.json<br>TC-017948 → TD-TC-017948.step1.purchase.json, TD-TC-017948.step2.reversal.json<br>TC-017950 → TD-TC-017950.step1.purchase.json, TD-TC-017950.step2.timeout-reversal.json<br>TC-017971 → TD-TC-017971.step1.auth-only.json, TD-TC-017971.step2.completion.json<br>TC-017984 → TD-TC-017984.step1.auth-only.json, TD-TC-017984.step2.completion.json<br>TC-017997 → TD-TC-017997.step1.auth-only.json, TD-TC-017997.step2.completion.json<br>TC-018010 → TD-TC-018010.step1.auth-only.json, TD-TC-018010.step2.completion.json<br>TC-018023 → TD-TC-018023.step1.auth-only.json, TD-TC-018023.step2.completion.json<br>TC-018035 → TD-TC-018035.step1.auth-only.json, TD-TC-018035.step2.completion.json<br>TC-018049 → TD-TC-018049.step1.return.json, TD-TC-018049.step2.void-return.json<br>TC-018058 → TD-TC-018058.step1.return.json, TD-TC-018058.step2.void-return.json<br>TC-018067 → TD-TC-018067.step1.return.json, TD-TC-018067.step2.void-return.json<br>TC-018076 → TD-TC-018076.step1.return.json, TD-TC-018076.step2.void-return.json<br>TC-018085 → TD-TC-018085.step1.return.json, TD-TC-018085.step2.void-return.json<br>TC-018093 → TD-TC-018093.step1.return.json, TD-TC-018093.step2.void-return.json<br>TC-018152 → TD-TC-018152.json<br>TC-018153 → TD-TC-018153.json

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`C-07`

</td>
<td align="left" valign="top">

**The 'different terminal' is an environment value, not a test-data defect.**<br><br>The second terminal of a different-terminal test is generated; the recorded BA/dev decision classes it as an environment value assigned by BUYPASS. Where Segment 100 is deliberately omitted there is no terminal at all.<br><br>**Conclusion:** A second terminal assigned and set up by BUYPASS for execution<br><br>
**Recorded reviews:** `29880423`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<Fleetcor2_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 7](<Fleetcor2_Fleet_Defect_Demo_Sheet.md#d7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017777** (BR16_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-017777.step1.purchase.json`, `TD-TC-017777.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 -> TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1 JX41894821001)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened TD-TC-017777.step1.purchase.json, TD-TC-017777.step2.reversal.json and their sidecars. The different-terminal step deliberately uses a second generated Terminal Identifier (JX41894821002); the recorded BA/dev decision for C-07 classes this generated terminal as an environment value that BUYPASS assigns at execution, not a test-data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** A second terminal assigned and set up by BUYPASS for execution

</td>
</tr>
</tbody>
</table>
