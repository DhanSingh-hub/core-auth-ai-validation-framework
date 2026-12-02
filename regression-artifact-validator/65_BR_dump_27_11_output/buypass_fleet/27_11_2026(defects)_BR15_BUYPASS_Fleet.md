# Run Set 27-11-2026: Defect Sheet (BR15 BUYPASS Fleet, ATL105 2026-4)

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

[`65_BR_dump_27_11\buypass_fleet\test_cases\test_cases.jsonl`](<../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl>) (380 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

[`65_BR_dump_27_11\buypass_fleet\test_data`](<../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_data>) (621 files)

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

`atl105-full-generated-196870996d` (business requirement **BR15**, Fleet card family; generator run `20261127T140204857886Z`, state `CANDIDATE`, dimension mapping `candidate`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

[BUYPASS_Fleet_Defect_Demo_Sheet.md](<BUYPASS_Fleet_Defect_Demo_Sheet.md>) (technical sheet) · [BUYPASS_Fleet_Defect_Sheet_Easy_Read.md](<BUYPASS_Fleet_Defect_Sheet_Easy_Read.md>) (easy-read sheet)

</td>
</tr>
<tr>
<td align="left" valign="top">

Validation

</td>
<td align="left" valign="top">

`atl105_kb.py validate-run`, run key `buypass_fleet:main:20261130-172005-310d76`: BLOCKED 2 · FAIL 378; AI review: 30 recorded results (NEEDS_SME 15 · REJECTED 6 · COMPLIANT 5 · CONFIRMED 4); `finalize` citation problems: 0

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

5-6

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

7-9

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

10-22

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

23-27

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

**Coverage of the main report:** every section of [BUYPASS_Fleet_Defect_Demo_Sheet.md](<BUYPASS_Fleet_Defect_Demo_Sheet.md>) and every card of [BUYPASS_Fleet_Defect_Sheet_Easy_Read.md](<BUYPASS_Fleet_Defect_Sheet_Easy_Read.md>) has a row here.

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

§ Purpose and scope: readiness of the 380 TCs (380 `pending_sme`)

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

§ Defect 1: Follow-on steps send the keyed card's expiry as MMYY instead of YYMM (`D-16`; 59 TCs)

</td>
<td align="left" valign="top">

11

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 2: Other negative tests that break a second rule besides the one under test (`D-09`; 115 TCs)

</td>
<td align="left" valign="top">

2, 4, 24-25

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

13

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 5: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready (`I-01`; 379 TCs)

</td>
<td align="left" valign="top">

19

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 6: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) (`D-11`; 263 TCs)

</td>
<td align="left" valign="top">

3, 24-26

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 7: 'Different terminal' negative tests use a terminal BUYPASS does not know (`C-07`; 26 TCs)

</td>
<td align="left" valign="top">

27

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 8: Expiry format for stored credentials (entry mode 10) not stated (`S-01`; 50 TCs)

</td>
<td align="left" valign="top">

16

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 9: Totals Request device versions are generated placeholders (`I-05`; 36 TCs)

</td>
<td align="left" valign="top">

20

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 10: Totals: Authorization Only (AO) bucket after the flow (`S-02`; 6 TCs)

</td>
<td align="left" valign="top">

17

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 11: Expected Response Code not stated for a step, or several codes accepted (`C-04`; 117 TCs)

</td>
<td align="left" valign="top">

10

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 12: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (`I-12`; 36 TCs)

</td>
<td align="left" valign="top">

21

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 13: Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts (`S-06`; 6 TCs)

</td>
<td align="left" valign="top">

18

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 14: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (`Q-03`; 40 TCs)

</td>
<td align="left" valign="top">

5-6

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

§ AI review (Copilot): 30 recorded results

</td>
<td align="left" valign="top">

NEEDS_SME 15 (rows 10-18); REJECTED 6 (rows 24-27); COMPLIANT 5 (no defect; listed in the technical sheet); CONFIRMED 4 (rows 1-2, 21)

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

11

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 4: Prompt Code is not valid (Other negative tests that break a second rule besides the one under test) (`D-09`)

</td>
<td align="left" valign="top">

24

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 5: The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test) (`D-09`)

</td>
<td align="left" valign="top">

25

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

13

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 8: Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

24

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 9: The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

25

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 10: Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

26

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

10

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 13: The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context) (`Q-03`)

</td>
<td align="left" valign="top">

5

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 14: The quote cited for p.583 is on the neighbouring page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context) (`Q-02`)

</td>
<td align="left" valign="top">

6

</td>
</tr>
<tr>
<td align="left" valign="top">

Generator coverage report (`test_cases\coverage_report.json`)

</td>
<td align="left" valign="top">

7-9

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

**18 TCs**<br>TC-017561 → TD-TC-017561.step1.auth-only.json, TD-TC-017561.step2.completion.json, TD-TC-017561.step3.totals.json<br>TC-017562 → TD-TC-017562.step1.auth-only.json, TD-TC-017562.step2.totals.json<br>TC-017574 → TD-TC-017574.step1.auth-only.json, TD-TC-017574.step2.completion.json, TD-TC-017574.step3.totals.json<br>TC-017575 → TD-TC-017575.step1.auth-only.json, TD-TC-017575.step2.totals.json<br>TC-017587 → TD-TC-017587.step1.auth-only.json, TD-TC-017587.step2.completion.json, TD-TC-017587.step3.totals.json<br>TC-017588 → TD-TC-017588.step1.auth-only.json, TD-TC-017588.step2.totals.json<br>TC-017600 → TD-TC-017600.step1.auth-only.json, TD-TC-017600.step2.completion.json, TD-TC-017600.step3.totals.json<br>TC-017601 → TD-TC-017601.step1.auth-only.json, TD-TC-017601.step2.totals.json<br>TC-017613 → TD-TC-017613.step1.auth-only.json, TD-TC-017613.step2.completion.json, TD-TC-017613.step3.totals.json<br>TC-017614 → TD-TC-017614.step1.auth-only.json, TD-TC-017614.step2.totals.json<br>TC-017625 → TD-TC-017625.step1.auth-only.json, TD-TC-017625.step2.completion.json, TD-TC-017625.step3.totals.json<br>TC-017626 → TD-TC-017626.step1.auth-only.json, TD-TC-017626.step2.totals.json<br>TC-017636 → TD-TC-017636.step1.return.json, TD-TC-017636.step2.void-return.json, TD-TC-017636.step3.totals.json<br>TC-017645 → TD-TC-017645.step1.return.json, TD-TC-017645.step2.void-return.json, TD-TC-017645.step3.totals.json<br>TC-017654 → TD-TC-017654.step1.return.json, TD-TC-017654.step2.void-return.json, TD-TC-017654.step3.totals.json<br>TC-017663 → TD-TC-017663.step1.return.json, TD-TC-017663.step2.void-return.json, TD-TC-017663.step3.totals.json<br>TC-017672 → TD-TC-017672.step1.return.json, TD-TC-017672.step2.void-return.json, TD-TC-017672.step3.totals.json<br>TC-017680 → TD-TC-017680.step1.return.json, TD-TC-017680.step2.void-return.json, TD-TC-017680.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(The final totals do not add up the approved transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**The final totals do not add up the approved transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Why (AI review):** Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation.<br><br>**Review:** ❌ confirmed by the AI review on TC-017561 (result `2321999b`, high confidence); the other 17 listed TCs carry the same validator finding and were not reviewed one by one.<br><br>**Fix:** count 00001, amount 00001500, grand total 00001500 for this flow<br><br>**Specification check:**<br>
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
**Detailed report:** [easy-read card 2](<BUYPASS_Fleet_Defect_Sheet_Easy_Read.md#p2>) · [technical sheet, Defect 3](<BUYPASS_Fleet_Defect_Demo_Sheet.md#d3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017561** (BR15_TS7_TC11)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-017561.step1.auth-only.json`, `TD-TC-017561.step2.completion.json`, `TD-TC-017561.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-017561.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `3` + `001`<br>• **Account Number** = **`5560995156878326`**<br>• **Card Discretionary Block Data** = **`30041016742535699512`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-017561.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560995156878326`**<br>• **Card Discretionary Block Data** = **`3004`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`UWLYQ6`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-017561.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Card Label** = **`FL  `**<br>• **Card Type Total Count** = **`00001`** ✅ (matches the expected value)<br>• **Card Type Total Amount** = **`00000000`** ❌<br>• **Grand Total** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-017561.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_data/TD-TC-017561.step3.totals.json#L5) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r2"></a>2

</td>
<td align="left" valign="top">

**1 TC**<br>TC-017742 → TD-TC-017742.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(A negative test also leaves out Table 030, a second violation)<br>`D-09`

</td>
<td align="left" valign="top">

**A negative test also leaves out Table 030, a second violation.**<br><br>This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions.<br><br>**Why (AI review):** Opened TD-TC-017742.json and its sidecar. The step is a credential-on-file transaction (entry mode 10) and sends no Table 030; the negative objective ('Enhanced Fleet Request (segment 145) omitted where p.561 requires it') targets another rule, so the missing table is a second violation.<br><br>**Review:** ❌ confirmed by the AI review on TC-017742 (result `a24e6e5f`, high confidence).<br><br>**Fix:** Table 030 (10 characters) for the certified terminal<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.561** (printed Appendix I-19), Appendix I. Variable Information Data Layouts - POS Condition Code (Table 030): "Required for all EMV transactions, all internet based transactions (Ex: Mobile Commerce, ecommerce and In App), and all Credential on File transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=561)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)<br>
**ATL105 2026-3, PDF p.561** (printed Appendix I-19): definition of Table 030 POS Condition Code (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=561)<br>
**VARINFO-RULE-044** (compendium p.258) [AI review]: "EMV, internet (mCommerce, eCommerce, In-App) or COF txn → Table 030 present, 10 chars" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=258)<br>
**VARINFO-RULE-044** (compendium p.258): "EMV, internet (mCommerce, eCommerce, In-App) or COF txn → Table 030 present, 10 chars pI-19" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=258)<br>
**Compendium p.232**: Table 030 POS Condition Code, the table in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=232)<br><br>
**Detailed report:** [easy-read card 1](<BUYPASS_Fleet_Defect_Sheet_Easy_Read.md#p1>) · [technical sheet, Defect 2](<BUYPASS_Fleet_Defect_Demo_Sheet.md#d2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017742** (BR15_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined"*<br>**Goal:** Enhanced Fleet Request (segment 145) omitted where p.561 requires it<br>**File:** `TD-TC-017742.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5562180821161865`**<br>• **Card Discretionary Block Data** = **`0328`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 101 (Fleet), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Segment 102 (Product Code), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Segment 111 (Variable Information), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ❌<br>• **Actual** = `tables sent: 005, 031` ❌<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-017742.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_data/TD-TC-017742.json#L58) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r3"></a>3

</td>
<td align="left" valign="top">

**3 TCs**<br>TC-017384 → TD-TC-017384.json<br>TC-017746 → TD-TC-017746.json<br>TC-017756 → TD-TC-017756.json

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
**Detailed report:** [easy-read card 11](<BUYPASS_Fleet_Defect_Sheet_Easy_Read.md#p11>) · [technical sheet, Defect 6](<BUYPASS_Fleet_Defect_Demo_Sheet.md#d6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017384** (BR15_TS1_TC35)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-017384.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `S` + `001`<br>• **Account Number** = **`5560839462331804`**<br>• **Card Discretionary Block Data** = **`3201`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **empty** ⚠️<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 101 (Fleet), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Segment 102 (Product Code), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Segment 111 (Variable Information), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What the checker reports.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-017384.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_data/TD-TC-017384.json#L23) → Standard Message Data Segment (Segment 100) → `ApprovalNumber`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r4"></a>4

</td>
<td align="left" valign="top">

**2 TCs**<br>TC-017732 → TD-TC-017732.json<br>TC-017738 → TD-TC-017738.json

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
**Detailed report:** [easy-read card 6](<BUYPASS_Fleet_Defect_Sheet_Easy_Read.md#p6>) · [technical sheet, Defect 2](<BUYPASS_Fleet_Defect_Demo_Sheet.md#d2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017732** (BR15_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Partial Approval Indicator one byte over its documented maximum length (1) → declined"*<br>**Goal:** Partial Approval Indicator one byte over its documented maximum length (1)<br>**File:** `TD-TC-017732.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `089`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `3` + `001`<br>• **Account Number** = **`5568171537524961`**<br>• **Card Discretionary Block Data** = **`29051019351301232012`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 101 (Fleet), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Segment 102 (Product Code), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Segment 111 (Variable Information), Length `026`.** ⚠️<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What the checker reports.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Check by hand:** step 1, [TD-TC-017732.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_data/TD-TC-017732.json#L58) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r5"></a>5

</td>
<td align="left" valign="top">

**40 TCs**<br>TC-017348, TC-017355, TC-017364, TC-017387, TC-017394, TC-017395<br>TC-017403, TC-017420, TC-017427, TC-017428, TC-017436, TC-017453<br>TC-017460, TC-017461, TC-017469, TC-017486, TC-017493, TC-017494<br>TC-017502, TC-017519, TC-017526, TC-017527, TC-017535<br>TC-017726 to TC-017742 (17 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 quote cited in the test case is not word for word on its page)<br>`Q-03`

</td>
<td align="left" valign="top">

**The ATL105 quote cited in the test case is not word for word on its page.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [easy-read card 13](<BUYPASS_Fleet_Defect_Sheet_Easy_Read.md#p13>) · [technical sheet, Defect 14](<BUYPASS_Fleet_Defect_Demo_Sheet.md#d14>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017348** (BR15_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-017348.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5564206687405720`**<br>• **Card Discretionary Block Data** = **`28021019414459137312`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 101 (Fleet), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Segment 102 (Product Code), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Segment 111 (Variable Information), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What the checker reports.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L2)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r6"></a>6

</td>
<td align="left" valign="top">

**5 TCs**<br>TC-017395 → TD-TC-017395.json<br>TC-017428 → TD-TC-017428.json<br>TC-017461 → TD-TC-017461.json<br>TC-017494 → TD-TC-017494.json<br>TC-017527 → TD-TC-017527.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 quote cited in the test case is on the neighbouring page)<br>`Q-02`

</td>
<td align="left" valign="top">

**The ATL105 quote cited in the test case is on the neighbouring page.**<br><br>**What the checker reports:** The test case quotes "Cardholder Language from the ISO 639-2 standard (e.g. - eng = English, fre = French)." for p.583. Found on a neighbouring page, not the cited one (p.584).<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Cite p.584 instead of p.583.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [easy-read card 14](<BUYPASS_Fleet_Defect_Sheet_Easy_Read.md#p14>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017395** (BR15_TS2_TC8)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 042 Cardholder Language<br>**File:** `TD-TC-017395.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5532539873455441`**<br>• **Card Discretionary Block Data** = **`27082014150138652112`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 101 (Fleet), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Segment 102 (Product Code), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Segment 111 (Variable Information), Length `035`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`911`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `042` **Cardholder Language**: Length = **`003`**, Data = **`eng`**<br><br>**What the checker reports.** The test case quotes "Cardholder Language from the ISO 639-2 standard (e.g. - eng = English, fre = French)." for p.583. Found on a neighbouring page, not the cited one (p.584). ⚠️<br>• **Actual** = `spec_basis[0]` = p.583: "Cardholder Language from the ISO 639-2 standard (e.g. - eng = English, fre = French)." ⚠️<br>• **Expected** = Cite p.584 instead of p.583.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 44](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L44)) → `spec_basis[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r7"></a>7

</td>
<td align="left" valign="top">

**No TC exists** for these codes<br>Source: `buypass_fleet\test_cases\coverage_report.json` →<br>• `dimension_codes.transaction_type.missing` = `4`, `5`<br>• `dimension_codes.entry_mode.missing` = `80`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(spec values never tested)

</td>
<td align="left" valign="top">

**Transaction types `4`, `5` and POS entry mode `80` are expected but never used by a positive test case.**<br><br>The generator's own coverage report lists, per dimension, the codes it **expects** for this BR and the codes that appear **in a positive** test:<br>• **Transaction types** (Appendix G, compendium p.276): expects 5, positive tests use 3; missing: **`4`** = *Customer-activated Purchase/Capture Customer-activated purchase completion*; **`5`** = *Customer-activated Authorization Only Customer-activated authorization only (no draft capture)*<br>• **POS entry modes** (Appendix J, compendium p.280): expects 8, positive tests use 7; missing: **`80`** = *Chip card capable – unaltered track data read (contact EMV fallback to swiped)*<br><br>**Effect:** if the host mishandles these values, no positive test of this BR would catch it.<br><br>**Fix:** add at least one happy-path TC per missing code, or record an SME decision that the code is out of scope for this BR.

</td>
<td align="left" valign="top">

**Reference test case:** **TC-017347** (BR15_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Why this one:** it is the BR's first happy path; a test for a missing code would be this message with only that code changed.<br>**File:** `TD-TC-017347.step1.purchase.json`, `TD-TC-017347.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-017347.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5568841915842058`**<br>• **Card Discretionary Block Data** = **`32061014722824309812`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`033`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br><br>**Step 2 file: `TD-TC-017347.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5568841915842058`**<br>• **Card Discretionary Block Data** = **`3206`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`BVF50D`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br><br>**What is missing.** no positive TC uses transaction types `4`, `5` (coverage report `in_a_positive` = `0`, `3`, `7`); no positive TC uses POS entry modes `80` (coverage report `in_a_positive` = `01`, `02`, `10`, `79`, `82`, `90`, `91`) ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r8"></a>8

</td>
<td align="left" valign="top">

**45 scenarios with no test cases** (no TD files exist)<br>• 15 × `@SUPERMARKET-ATTENDED`<br>• 15 × `@MAIL_ORDER-ATTENDED`<br>• 15 × `@UTILITIES-ATTENDED`<br>Source: `buypass_fleet\test_cases\coverage_report.json` → `scenarios.without_test_cases`; `skips_by_reason`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(scenarios deferred / skipped)

</td>
<td align="left" valign="top">

**45 of the 93 planned scenarios (48%) produced no test cases.**<br><br>A **scenario** is a combination of card program, transaction, entry mode and merchant context. The generator planned **93** for this BR and built test cases for **48**.<br><br>**Why the others are missing:**<br>• **15 scenarios**: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **15 scenarios**: *"deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **15 scenarios**: *"deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br><br>**Effect:** whole merchant contexts are untested until the SME decides.<br><br>**Fix:** get the SME decision on the deferred contexts, then regenerate.

</td>
<td align="left" valign="top">

**Example scenario (no test data):** **`TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED`**<br><br>**Step 1: Is there a TC?** No. The coverage report lists it under `scenarios.without_test_cases`, so no `TD-TC-…json` file exists.<br><br>**Step 2: Why not?** The coverage report gives the reason: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*.<br><br>**Step 3: Action.** The SME decides on the context → the generator regenerates → TCs and TDs are created.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r9"></a>9

</td>
<td align="left" valign="top">

**All 380 TCs** (rules are only checked inside other tests)<br>Source: `buypass_fleet\test_cases\coverage_report.json` → `rules`:<br>• `linked_request_rules` = **519**<br>• `tested_by_own_test_case` = **0**<br>• `referenced_on_happy_paths` = **519**<br>• `response_check_rules` = **31**

</td>
<td align="left" valign="top">

**Coverage gap**<br>(no dedicated test per spec rule)

</td>
<td align="left" valign="top">

**None of the 519 request rules has its own dedicated test case.**<br><br>The generator linked **519** spec rules to the request messages of this BR. `referenced_on_happy_paths` = 519: they are checked as side conditions inside happy-path tests, and `tested_by_own_test_case` = **0**. This BR has 117 negative / boundary TCs (`negative_share` = 0.308).<br><br>**Effect:** a happy path proves that a correct message is accepted; it does not prove that a wrong one is rejected.<br><br>**Fix:** treat the rule coverage as indirect only, and add focused negative TCs for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry), each breaking **one** rule.

</td>
<td align="left" valign="top">

**Example test case:** **TC-017347** (BR15_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**File:** `TD-TC-017347.step1.purchase.json`, `TD-TC-017347.step2.reversal.json`<br><br>**Step 1: What the TC carries.** **23 `rule_checks`**, for example:<br>• **`LEG-TXN-TYPE`**: Prompt Code positions 1-1 must be in `0` (*Appendix G Transaction Type of the leg (element 78 p.400-401)*); sent `0` ✅<br>• **`LEG-CARD-TYPE`**: Prompt Code positions 2-4 must be in `001` (*Appendix E card type (element 78 p.400-401)*); sent `001` ✅<br>• **`LEG-ENTRY-MODE`**: Table 005 positions 1-2 must be in `90` (*Appendix J PAN Entry Mode (Table 005 positions 1-2, p.638; follow-on 90 → 02)*); sent `90` ✅<br><br>**Step 2: What this proves.** Only that a **correct** value is accepted.<br><br>**Step 3: What is missing.** The coverage report counts `tested_by_own_test_case` = 0: no TC was built to break one of these rules on its own and expect the decline.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r10"></a>10

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-017347 → TD-TC-017347.step1.purchase.json, TD-TC-017347.step2.reversal.json (NEEDS_SME `24a781b3`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (116):**<br>TC-017369 to TC-017371 (3 TCs)<br>TC-017373 to TC-017376 (4 TCs)<br>TC-017384 to TC-017386 (3 TCs)<br>TC-017408 to TC-017410 (3 TCs)<br>TC-017412 to TC-017415 (4 TCs)<br>TC-017441 to TC-017443 (3 TCs)<br>TC-017445 to TC-017448 (4 TCs)<br>TC-017474 to TC-017476 (3 TCs)<br>TC-017478 to TC-017481 (4 TCs)<br>TC-017505 to TC-017507 (3 TCs)<br>TC-017509 to TC-017512 (4 TCs)<br>TC-017540 to TC-017542 (3 TCs)<br>TC-017544 to TC-017547 (4 TCs)<br>TC-017557, TC-017558, TC-017570, TC-017571, TC-017583, TC-017584<br>TC-017596, TC-017597, TC-017609, TC-017610, TC-017621, TC-017622<br>TC-017630 to TC-017637 (8 TCs)<br>TC-017640 to TC-017646 (7 TCs)<br>TC-017649 to TC-017655 (7 TCs)<br>TC-017658 to TC-017664 (7 TCs)<br>TC-017667 to TC-017673 (7 TCs)<br>TC-017675 to TC-017681 (7 TCs)<br>TC-017691, TC-017694, TC-017697, TC-017700, TC-017703<br>TC-017720 to TC-017724 (5 TCs)<br>TC-017746 to TC-017748 (3 TCs)<br>TC-017756 to TC-017758 (3 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`C-04`

</td>
<td align="left" valign="top">

**The test case accepts several response codes or leaves the expected code open.**<br><br>The definition accepts more than one Response Code (or none) for a step. Without a verified single code the test cannot fail for the right reason; the code must come from BUYPASS or a reference run.<br><br>**Action:** An operation-specific Response Code oracle<br><br>
**Recorded reviews:** `24a781b3`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<BUYPASS_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 11](<BUYPASS_Fleet_Defect_Demo_Sheet.md#d11>) · [easy-read card 12](<BUYPASS_Fleet_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017347** (BR15_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-017347.step1.purchase.json`, `TD-TC-017347.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Expected Response Code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-017347.step1.purchase.json, TD-TC-017347.step2.reversal.json. ⚠️<br><br>**Step 4: Action.** An operation-specific Response Code oracle

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r11"></a>11

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-017432 → TD-TC-017432.step1.purchase.json, TD-TC-017432.step2.reversal.json (NEEDS_SME `73865f71`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (58):**<br>TC-017433 to TC-017435 (3 TCs)<br>TC-017441 to TC-017448 (8 TCs)<br>TC-017465 to TC-017468 (4 TCs)<br>TC-017474 to TC-017481 (8 TCs)<br>TC-017498 to TC-017501 (4 TCs)<br>TC-017505 to TC-017512 (8 TCs)<br>TC-017583, TC-017584, TC-017596, TC-017597, TC-017609, TC-017610<br>TC-017650 to TC-017654 (5 TCs)<br>TC-017659 to TC-017663 (5 TCs)<br>TC-017668 to TC-017672 (5 TCs)<br>TC-017697, TC-017700<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`D-16`

</td>
<td align="left" valign="top">

**The follow-on expiry format is stated only for credit, debit and stored value cards.**<br><br>The follow-on step repeats the keyed MMYY expiry, which read as YYMM is not a valid month. ATL105 states the YYMM follow-on format for credit, debit and stored value processing, but not for these card families; the statement is not generalized.<br><br>**Action:** BUYPASS-confirmed follow-on card data format for BUYPASS Fleet (if YYMM as for credit, debit and stored value: 2910)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15) [AI review]: "followed by the 4 digit Expiration Date (Storage format – YYMM)" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br><br>
**Recorded reviews:** `73865f71`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<BUYPASS_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 1](<BUYPASS_Fleet_Defect_Demo_Sheet.md#d1>) · [easy-read card 3](<BUYPASS_Fleet_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017432** (BR15_TS3_TC12)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-017432.step1.purchase.json`, `TD-TC-017432.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 -> CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `1029 (step 1 keyed MMYY 1029; Table 005=011)` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-017432.step1.purchase.json and TD-TC-017432.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 1029) and repeats 1029, which read in the storage format YYMM is month 29 - not a valid month. ATL105 states the YYMM follow-on storage format for credit, debit and stored value processing, but not for fleet card processing; that statement is not generalized to BUYPASS Fleet. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed follow-on card data format for BUYPASS Fleet (if YYMM as for credit, debit and stored value: 2910)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r12"></a>12

</td>
<td align="left" valign="top">

**1 reviewed TC** (7 results)<br>TC-017486 → TD-TC-017486.json (NEEDS_SME `17ab1982`, NEEDS_SME `653263bb`, NEEDS_SME `490f7e06`, NEEDS_SME `8fdceb5d`, NEEDS_SME `7ae091d5`, NEEDS_SME `a7c3e6a0`, NEEDS_SME `bf5f2f40`)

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
**Recorded reviews:** `17ab1982` · `653263bb` · `490f7e06` · `8fdceb5d` · `7ae091d5` · `a7c3e6a0` · `bf5f2f40`; **NEEDS_SME** 7; confidence `medium` 7<br>**Detailed report:** [technical sheet, AI review](<BUYPASS_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017486** (BR15_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-017486.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/18; response K-034`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; gating sub-table 18 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-017486.json and its sidecar. The request lacks Table 049 sub-table 18, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Check a returned Table 034 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r13"></a>13

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-017383 → TD-TC-017383.json (NEEDS_SME `94daa6f6`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (2):**<br>TC-017726 → TD-TC-017726.json<br>TC-017742 → TD-TC-017742.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`C-02`

</td>
<td align="left" valign="top">

**Fleet transaction support is defined outside ATL105.**<br><br>The validator checks the negative premise against the credit card list, but Section 10.6 refers fleet card processing requirements to a separate BUYPASS document.<br><br>**Action:** BUYPASS / Petroleum Industry Processing Specifications: is Mail/Phone Reversal supported for BUYPASS Fleet?<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.121** (printed 10-44) [AI review]: "Please refer to the most recent version of the following documents for fleet card processing requirements" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=121>)<br><br>
**Recorded reviews:** `94daa6f6`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<BUYPASS_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 4](<BUYPASS_Fleet_Defect_Demo_Sheet.md#d4>) · [easy-read card 7](<BUYPASS_Fleet_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017383** (BR15_TS1_TC34)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 BUYPASS Fleet card (transaction not supported) → declined<br>**File:** `TD-TC-017383.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Test objective (negative premise)`<br><br>**Step 2: What the test data sends / setup.** `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 BUYPASS Fleet card (transaction not supported) -> decli` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-017383.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of BUYPASS Fleet, and Section 10.6 sends fleet card processing requirements to a separate document, so ATL105 alone cannot confirm or reject that the transaction is unsupported. ⚠️<br><br>**Step 4: Action.** BUYPASS / Petroleum Industry Processing Specifications: is Mail/Phone Reversal supported for BUYPASS Fleet?

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r14"></a>14

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-017367 → TD-TC-017367.json (NEEDS_SME `5d3bf244`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The Incremental Authorization transaction number is still a client / simulator value.**<br><br>Table 082 carries an awaited client value. A single original request with a provisional value cannot show that the number is unique per terminal or that it is repeated on every follow-on of the series.<br><br>**Action:** Unique TTN per open original IA; retained across its series<br><br>**Specification check:**<br>
**VARINFO-RULE-196** (compendium p.263) [AI review]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=263>)<br><br>
**Recorded reviews:** `5d3bf244`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<BUYPASS_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017367** (BR15_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-017367.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 -> Table 082`<br><br>**Step 2: What the test data sends / setup.** `1024; awaiting_client_value` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-017367.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. ⚠️<br><br>**Step 4: Action.** Unique TTN per open original IA; retained across its series

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r15"></a>15

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-017347 → TD-TC-017347.step1.purchase.json, TD-TC-017347.step2.reversal.json (NEEDS_SME `3c905d6f`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A non-fuel product is sent without a measurement-code table, and the rule does not say it is required here.**<br><br>Segment 102 sends product 400 (General merchandise) and no Table 078 sub-table 14. The rule says where the non-fuel measurement code is carried, especially for MasterCard Enhanced Fleet EMV, but these requests are not Enhanced Fleet requests.<br><br>**Action:** BUYPASS-confirmed whether this request must carry the non-fuel measurement code in Table 078 sub-table 14<br><br>**Specification check:**<br>
**ELEM-B-RULE-140** (compendium p.215) [AI review]: "Non-Fuel products in DS 102 (especially MasterCard Enhanced Fleet EMV) 243 identifies the Non-Fuel product measurement code" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=215>)<br><br>
**Recorded reviews:** `3c905d6f`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<BUYPASS_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017347** (BR15_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-017347.step1.purchase.json`, `TD-TC-017347.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 102 -> non-fuel product; Segment 111 -> Table 078 sub-table 14`<br><br>**Step 2: What the test data sends / setup.** `Segment 102 ProductCode=400 UnitofMeasure=U; Table 078 (absent); no Enhanced Fleet segment` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-017347.step1.purchase.json, TD-TC-017347.step2.reversal.json and its sidecar. Segment 102 carries product 400 (General merchandise, a non-fuel product) and no Table 078. The rule says where the non-fuel measurement code is carried, especially for MasterCard Enhanced Fleet EMV, but this request is not an Enhanced Fleet request and the rule does not state that it must send the code. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed whether this request must carry the non-fuel measurement code in Table 078 sub-table 14

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r16"></a>16

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-017486 → TD-TC-017486.json (NEEDS_SME `3d3ec133`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (49):**<br>TC-017487 to TC-017491 (5 TCs)<br>TC-017493 to TC-017496 (4 TCs)<br>TC-017498 to TC-017515 (18 TCs)<br>TC-017518<br>TC-017605 to TC-017616 (12 TCs)<br>TC-017667 to TC-017674 (8 TCs)<br>TC-017742<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-01`

</td>
<td align="left" valign="top">

**The expiry format for stored credentials (entry mode 10) is not stated in ATL105.**<br><br>The requests use stored-credential entry mode 10. The only expiry-format rule read (MMYY) is for manually keyed cards and cannot decide the stored-credential layout.<br><br>**Action:** Clarify the expiry format for stored credentials<br><br>**Specification check:**<br>
**ELEM-A-RULE-036** (compendium p.80) [AI review]: "Manually keyed card → expiration date MMYY in No. 12" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=80>)<br><br>
**Recorded reviews:** `3d3ec133`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<BUYPASS_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 8](<BUYPASS_Fleet_Defect_Demo_Sheet.md#d8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017486** (BR15_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-017486.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 -> CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0230` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-017486.json. The opened request uses stored-credential entry mode 10, not manual entry. The cited MMYY rule is conditional on manually keyed cards and cannot decide the stored-credential layout. ⚠️<br><br>**Step 4: Action.** Clarify the expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r17"></a>17

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-017561 → TD-TC-017561.step1.auth-only.json, TD-TC-017561.step2.completion.json, TD-TC-017561.step3.totals.json (NEEDS_SME `981bdae2`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (5):**<br>TC-017574 → TD-TC-017574.step1.auth-only.json, TD-TC-017574.step2.completion.json, TD-TC-017574.step3.totals.json<br>TC-017587 → TD-TC-017587.step1.auth-only.json, TD-TC-017587.step2.completion.json, TD-TC-017587.step3.totals.json<br>TC-017600 → TD-TC-017600.step1.auth-only.json, TD-TC-017600.step2.completion.json, TD-TC-017600.step3.totals.json<br>TC-017613 → TD-TC-017613.step1.auth-only.json, TD-TC-017613.step2.completion.json, TD-TC-017613.step3.totals.json<br>TC-017625 → TD-TC-017625.step1.auth-only.json, TD-TC-017625.step2.completion.json, TD-TC-017625.step3.totals.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-02`

</td>
<td align="left" valign="top">

**The AO bucket after an Authorization Only flow is not settled.**<br><br>The grand total excludes the AO category, but the rules read do not settle a separate AO bucket after the flow; the arithmetic finding of the same flow is reviewed separately.<br><br>**Action:** Clarify the AO bucket treatment after the flow<br><br>**Specification check:**<br>
**CODE-RULE-053** (compendium p.292) [AI review]: "Grand total excludes AO, SV1, SV3, SV4, HD" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=292>)<br><br>
**Recorded reviews:** `981bdae2`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<BUYPASS_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 10](<BUYPASS_Fleet_Defect_Demo_Sheet.md#d10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017561** (BR15_TS7_TC11)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-017561.step1.auth-only.json`, `TD-TC-017561.step2.completion.json`, `TD-TC-017561.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 -> AO bucket`<br><br>**Step 2: What the test data sends / setup.** `FL  ` ⚠️<br><br>**Step 3: Conclusion.** Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-017561.step1.auth-only.json, TD-TC-017561.step2.completion.json, TD-TC-017561.step3.totals.json. ⚠️<br><br>**Step 4: Action.** Clarify the AO bucket treatment after the flow

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r18"></a>18

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-017637 → TD-TC-017637.step1.return.json, TD-TC-017637.step2.totals.json (NEEDS_SME `d184363e`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (5):**<br>TC-017646 → TD-TC-017646.step1.return.json, TD-TC-017646.step2.totals.json<br>TC-017655 → TD-TC-017655.step1.return.json, TD-TC-017655.step2.totals.json<br>TC-017664 → TD-TC-017664.step1.return.json, TD-TC-017664.step2.totals.json<br>TC-017673 → TD-TC-017673.step1.return.json, TD-TC-017673.step2.totals.json<br>TC-017681 → TD-TC-017681.step1.return.json, TD-TC-017681.step2.totals.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-06`

</td>
<td align="left" valign="top">

**ATL105 does not define the sign of a negative totals amount after a return.**<br><br>A Merchandise Return reduces the dollar total; no signed representation of a negative amount is defined and the sidecars await the device totals.<br><br>**Action:** BUYPASS-confirmed encoding of a negative amount after the return<br><br>**Specification check:**<br>
**CODE-RULE-052** (compendium p.292) [AI review]: "Merchandise Return +count/−amount" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=292>)<br><br>
**Recorded reviews:** `d184363e`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<BUYPASS_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 13](<BUYPASS_Fleet_Defect_Demo_Sheet.md#d13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017637** (BR15_TS13_TC8)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-017637.step1.return.json`, `TD-TC-017637.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 -> totals`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-017637.step1.return.json, TD-TC-017637.step2.totals.json. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed encoding of a negative amount after the return

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r19"></a>19

</td>
<td align="left" valign="top">

**379 TCs** (validator rule `TERMINAL_PLACEHOLDER`)<br>TC-017347 to TC-017353 (7 TCs)<br>TC-017355 to TC-017358 (4 TCs)<br>TC-017360 to TC-017364 (5 TCs)<br>TC-017366 to TC-017379 (14 TCs)<br>TC-017381 to TC-017392 (12 TCs)<br>TC-017394 to TC-017397 (4 TCs)<br>TC-017399 to TC-017403 (5 TCs)<br>TC-017405 to TC-017418 (14 TCs)<br>TC-017420 to TC-017425 (6 TCs)<br>TC-017427 to TC-017430 (4 TCs)<br>TC-017432 to TC-017436 (5 TCs)<br>TC-017438 to TC-017451 (14 TCs)<br>TC-017453 to TC-017458 (6 TCs)<br>TC-017460 to TC-017463 (4 TCs)<br>TC-017465 to TC-017469 (5 TCs)<br>TC-017471 to TC-017484 (14 TCs)<br>TC-017486 to TC-017491 (6 TCs)<br>TC-017493 to TC-017496 (4 TCs)<br>TC-017498 to TC-017515 (18 TCs)<br>TC-017518 to TC-017524 (7 TCs)<br>TC-017526 to TC-017529 (4 TCs)<br>TC-017531 to TC-017535 (5 TCs)<br>TC-017537 to TC-017550 (14 TCs)<br>TC-017552 to TC-017562 (11 TCs)<br>TC-017564 to TC-017575 (12 TCs)<br>TC-017577 to TC-017588 (12 TCs)<br>TC-017590 to TC-017601 (12 TCs)<br>TC-017603 to TC-017626 (24 TCs)<br>TC-017628 to TC-017637 (10 TCs)<br>TC-017639 to TC-017646 (8 TCs)<br>TC-017648 to TC-017655 (8 TCs)<br>TC-017657 to TC-017664 (8 TCs)<br>TC-017666 to TC-017681 (16 TCs)<br>TC-017683 to TC-017689 (7 TCs)<br>TC-017691 to TC-017724 (34 TCs)<br>TC-017726 to TC-017735 (10 TCs)<br>TC-017737 to TC-017762 (26 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Terminal Identifier is a generated placeholder)<br>`I-01`

</td>
<td align="left" valign="top">

**The Terminal Identifier is a generated placeholder, yet the test cases are marked ready.**<br><br>**What the validator reports:**<br>• The Terminal Identifier is a placeholder: The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.<br><br>**BA explanation:** *"Every request uses a made-up terminal. BUYPASS only accepts terminals it has set up, so these tests cannot run until the real Terminal ID is supplied - and they should not be 'ready' until then."*<br><br>**Expected:** Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.<br><br>**How to check:** merchant_provenance = placeholder; flags MERCHANT_PLACEHOLDER.<br><br>**Action:**<br>• Client / BUYPASS supply the real Terminal Identifier of the merchant's terminal; every step uses it and the Segment 100 length is recalculated.<br>• A test case with a placeholder terminal has a status other than 'ready'.<br>• A regression check flags 'ready' test cases whose merchant is a placeholder.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "The Terminal Identifier must be assigned by and set up at BUYPASS." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code)." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br><br>
**Detailed report:** [technical sheet, Defect 5](<BUYPASS_Fleet_Defect_Demo_Sheet.md#d5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017347** (BR15_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-017347.step1.purchase.json`, `TD-TC-017347.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-017347.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5568841915842058`**<br>• **Card Discretionary Block Data** = **`32061014722824309812`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`** ⚠️<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`033`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br><br>**Step 2 file: `TD-TC-017347.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5568841915842058`**<br>• **Card Discretionary Block Data** = **`3206`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`BVF50D`**<br>• **Terminal Identifier** = **`JX41894821001`** ⚠️<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br><br>**What is awaited.** The Terminal Identifier is a placeholder ⚠️<br>• **Where** = `Standard Message Data Segment -> TerminalIdentifier (every step)`<br>• **Actual** = `JX41894821001` ⚠️<br>• **Expected** = Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location.<br><br>**Why:** The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r20"></a>20

</td>
<td align="left" valign="top">

**36 TCs** (validator rule `TOTALS_VERSION_PLACEHOLDER`)<br>TC-017376, TC-017377, TC-017415, TC-017416, TC-017448, TC-017449<br>TC-017481, TC-017482, TC-017512, TC-017513, TC-017547, TC-017548<br>TC-017561, TC-017562, TC-017574, TC-017575, TC-017587, TC-017588<br>TC-017600, TC-017601, TC-017613, TC-017614, TC-017625, TC-017626<br>TC-017636, TC-017637, TC-017645, TC-017646, TC-017654, TC-017655<br>TC-017663, TC-017664, TC-017672, TC-017673, TC-017680, TC-017681<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Totals Request device versions are generated placeholders)<br>`I-05`

</td>
<td align="left" valign="top">

**Totals Request device versions are generated placeholders.**<br><br>**What the validator reports:**<br>• The device version fields of the Totals Request are generated values: ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.<br><br>**Expected:** Use the versions of the certified device that runs the test.<br><br>**How to check:** Hardware/Software/Firmware Version hold random strings.<br><br>**Action:**<br>• Client to supply the versions of the certified device.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.379** (printed 13-46), Element 43 Hardware Version (Chapter 13): "Fixed length of four or eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=379>)<br>
**ATL105 2026-3, PDF p.407** (printed 13-74), Element 96 Software Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=407>)<br>
**ATL105 2026-3, PDF p.377** (printed 13-44), Element 39 Firmware Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=377>)<br><br>
**Detailed report:** [technical sheet, Defect 9](<BUYPASS_Fleet_Defect_Demo_Sheet.md#d9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017376** (BR15_TS1_TC28)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-017376.step1.purchase.json`, `TD-TC-017376.step2.reversal.json`, `TD-TC-017376.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-017376.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560868760330739`**<br>• **Card Discretionary Block Data** = **`32051014611436864812`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-017376.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5560868760330739`**<br>• **Card Discretionary Block Data** = **`3205`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`FIUFLS`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-017376.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`084`** ⚠️<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br><br>**What is awaited.** The device version fields of the Totals Request are generated values ⚠️<br>• **Where** = `TD-TC-017376.step3.totals.json -> Totals Data Segment`<br>• **Actual** = `CIHPC4N0, OULKZCQE, PQD5MMJI` ⚠️<br>• **Expected** = Use the versions of the certified device that runs the test.<br><br>**Why:** ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r21"></a>21

</td>
<td align="left" valign="top">

**36 TCs** (validator rule `KB_DECLARED_STAND_IN`)<br>Reviewed by the AI: TC-017564 (CONFIRMED `2d364b87`), TC-017366 (CONFIRMED `c8734138`)<br>TC-017366, TC-017405, TC-017438, TC-017471, TC-017537, TC-017564<br>TC-017565, TC-017577, TC-017578, TC-017590, TC-017591, TC-017603<br>TC-017604, TC-017615, TC-017616, TC-017628, TC-017629, TC-017639<br>TC-017648, TC-017657, TC-017666, TC-017674, TC-017683, TC-017692<br>TC-017695, TC-017698, TC-017701, TC-017704, TC-017707, TC-017710<br>TC-017713, TC-017716, TC-017719, TC-017727, TC-017739, TC-017740<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value))<br>`I-12`

</td>
<td align="left" valign="top">

**Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value).**<br><br>**What the validator reports:**<br>• Declared stand-in (awaiting_client_value): Account Number: Declared stand-in: test_data_meta/TD-TC-017564.step1.auth-only.meta.json lists AccountNumber = '5112144965599780' as awaiting_client_value (replaced by client outcome test card (config/test_data/issuer_outcome_profiles.json)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5112144965599780'.<br><br>**Why it matters:** Declared stand-in: test_data_meta/TD-TC-017366.meta.json lists EncryptedPINBlockData = '72DE939C701ACCD4E118FDCE3E643D2E115A' as awaiting_client_value (replaced by DUKPT KSN + PIN block from the client's online-PIN test card and key (p.382)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '72DE939C701ACCD4E118FDCE3E643D2E115A'.<br><br>**Expected:** Client to supply the value; recalculate the segment length when it is filled in.<br><br>**How to check:** Open the step's test_data_meta/&lt;file&gt;.meta.json: valueSubstitutions lists the field with kind awaiting_client_value; the test case lists it in awaiting_inputs.<br><br>**Action:**<br>• Client to supply the value; recalculate the segment length when it is filled in.<br><br>**AI review:** **CONFIRMED** for TC-017564 (`2d364b87`): Opened TD-TC-017564.step1.auth-only.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.; **CONFIRMED** for TC-017366 (`c8734138`): Opened TD-TC-017366.json (line 16) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.<br><br>
**Detailed report:** [technical sheet, Defect 12](<BUYPASS_Fleet_Defect_Demo_Sheet.md#d12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017564** (BR15_TS7_TC13)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** Response / oracle check: Authorization Only → Purchase/Capture → declined (issuer decline)<br>**File:** `TD-TC-017564.step1.auth-only.json`, `TD-TC-017564.step2.completion.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-017564.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`083`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `3` + `001`<br>• **Account Number** = **`5112144965599780`** ⚠️<br>• **Card Discretionary Block Data** = **`280610191765170`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-017564.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5112144965599780`**<br>• **Card Discretionary Block Data** = **`2806`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`IO3MMX`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is awaited.** Declared stand-in (awaiting_client_value): Account Number ⚠️<br>• **Where** = `TD-TC-017564.step1.auth-only.json -> Standard Message Data Segment -> AccountNumber`<br>• **Actual** = `5112144965599780` ⚠️<br>• **Expected** = Client to supply the value; recalculate the segment length when it is filled in.<br><br>**Why:** Declared stand-in: test_data_meta/TD-TC-017564.step1.auth-only.meta.json lists AccountNumber = '5112144965599780' as awaiting_client_value (replaced by client outcome test card (config/test_data/issuer_outcome_profiles.json)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5112144965599780'.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r22"></a>22

</td>
<td align="left" valign="top">

**All 380 TCs** by status (`status` field in `test_cases.jsonl`):<br>• **`pending_sme`**: **380**<br><br>Scenario mapping (`requirements_scenarios\business_scenarios.json`): `unconfirmed` 93; open SME questions: 28<br><br>Validator result: BLOCKED 2 · FAIL 378

</td>
<td align="left" valign="top">

**Execution readiness blocker**

</td>
<td align="left" valign="top">

**None of the 380 test cases is marked ready to run; every test case waits for an SME decision on the scenario mapping.**<br><br>The generator gives every TC a **status**:<br>• **`pending_sme`** (380): the TC's scenario is not confirmed (`scenario_status` = `unconfirmed` on 380 TCs, `requires_sme` = true on 380). The generator's mapping of this BR's dimension pairs waits for an SME answer: `open_pair_questions.json` lists **28** questions (`txn_category-entry_mode` 16, `program-entry_mode` 6, `network-txn_category` 3, `program-txn_category` 3).<br><br>**Client inputs named in the TCs** (`awaiting_inputs`, TCs that name them):<br>• Terminal Identifier registered with BUYPASS (the merchant is a placeholder): 314<br>• Segment 114 client capability: Does the merchant send SKU data?: 64<br>• Segment 153 client capability: Is the merchant entitled to First Data provisioned Network Tokens?: 64<br>• Segment 123 SME decision: SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized' (MasterCard Token / DSRP / Visa TAVV), making Segment 123 re…: 63<br>• Segment 111 Variable Information Length [3] - Table 006 length follows its awaited data: 45<br>• Segment 111 Variable Information [3] - Table 006: Table 006 Currency Code Information data from the client's test data (the layout gives no single spec value) - p.555…: 45<br><br>**Effect:** the run set is generated and validated, but almost none of it can be executed yet.<br><br>**Action:** the SME answers the open mapping questions (unblocks the `pending_sme` TCs), the client supplies the awaited values (rows 19-21), and the generator rechecks the blocked TCs.

</td>
<td align="left" valign="top">

**Test case:** **TC-017347** (BR15_TS1_TC2), the BR's first happy path<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-017347.step1.purchase.json`, `TD-TC-017347.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-017347.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5568841915842058`**<br>• **Card Discretionary Block Data** = **`32061014722824309812`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`033`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br><br>**Step 2 file: `TD-TC-017347.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5568841915842058`**<br>• **Card Discretionary Block Data** = **`3206`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`BVF50D`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br><br>**Why it cannot run yet.**<br>• `status` = `pending_sme`; `scenario_status` = `unconfirmed`; `requires_sme` = `true` ⚠️<br>• Open SME questions for scenario `BR15_TS1`: `Q-network-txn_category-BUYPASS-AT-FLEET-PURCHASE` (pair `network-txn_category`: *BUYPASS (Fleet)* × *Purchase/Capture*); `Q-program-txn_category-FLEET-PURCHASE` (pair `program-txn_category`: *Fleet* × *Purchase/Capture*) and 1 more ⚠️<br>• Awaiting: *"Terminal Identifier of merchant M01 registered with the host (merchants.json terminal_id); JX41894821001 is a same-layout generated value"* ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r23"></a>23

</td>
<td align="left" valign="top">

**378 TCs** affected; **695 findings** (no test-data change for the rejected examples)<br>Validator rule → findings / TCs:<br>• `FIELD_78` (D-09/D-11) → 583 / 378<br>• `FIELD_105_13` (D-11) → 30 / 30<br>• `COF_INDICATORS_MISSING` (D-09/D-11) → 82 / 50

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(rules written for MasterCard Credit)

</td>
<td align="left" valign="top">

**The validator applies MasterCard Credit rules to this fleet BR, so these findings do not fit the card family under test.**<br><br>Validator result of this BR: FAIL 378 of 380 TCs (MasterCard Credit itself: FAIL 34 of 839). The rules concerned:<br>• **`FIELD_78`** expects Prompt Code card type 020 (Credit) on every request (row 24)<br>• **`FIELD_105_13`** expects the CC (MasterCard / Visa) bucket on every Totals Request (row 26)<br>• **`COF_INDICATORS_MISSING`** expects the MasterCard MIT/CIT table (Table 056 sub-table 09) on credential-on-file requests (row 25)<br><br>**Review:** the AI review rejected the reviewed example of each rule (rows named above). The other findings of the same rules were not reviewed one by one; they stay listed in the easy-read sheet. This is a validator limitation, not proof that every listed request is correct.<br><br>**Action (framework owners):** make these rules network-aware before the next run. **Don't raise them as test-data defects** without checking the card family's own rules.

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

**2 reviewed TCs**<br>TC-017360 → TD-TC-017360.step1.purchase.json, TD-TC-017360.step2.reversal.json (REJECTED `8c83bbe2`)<br>TC-017347 → TD-TC-017347.step1.purchase.json, TD-TC-017347.step2.reversal.json (REJECTED `e38f485a`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (376):**<br>TC-017348 to TC-017353 (6 TCs)<br>TC-017355 to TC-017358 (4 TCs)<br>TC-017361 to TC-017364 (4 TCs)<br>TC-017366 to TC-017379 (14 TCs)<br>TC-017381 to TC-017392 (12 TCs)<br>TC-017394 to TC-017397 (4 TCs)<br>TC-017399 to TC-017403 (5 TCs)<br>TC-017405 to TC-017418 (14 TCs)<br>TC-017420 to TC-017425 (6 TCs)<br>TC-017427 to TC-017430 (4 TCs)<br>TC-017432 to TC-017436 (5 TCs)<br>TC-017438 to TC-017451 (14 TCs)<br>TC-017453 to TC-017458 (6 TCs)<br>TC-017460 to TC-017463 (4 TCs)<br>TC-017465 to TC-017469 (5 TCs)<br>TC-017471 to TC-017484 (14 TCs)<br>TC-017486 to TC-017491 (6 TCs)<br>TC-017493 to TC-017496 (4 TCs)<br>TC-017498 to TC-017515 (18 TCs)<br>TC-017518 to TC-017524 (7 TCs)<br>TC-017526 to TC-017529 (4 TCs)<br>TC-017531 to TC-017535 (5 TCs)<br>TC-017537 to TC-017550 (14 TCs)<br>TC-017552 to TC-017562 (11 TCs)<br>TC-017564 to TC-017575 (12 TCs)<br>TC-017577 to TC-017588 (12 TCs)<br>TC-017590 to TC-017601 (12 TCs)<br>TC-017603 to TC-017626 (24 TCs)<br>TC-017628 to TC-017637 (10 TCs)<br>TC-017639 to TC-017646 (8 TCs)<br>TC-017648 to TC-017655 (8 TCs)<br>TC-017657 to TC-017664 (8 TCs)<br>TC-017666 to TC-017681 (16 TCs)<br>TC-017683 to TC-017689 (7 TCs)<br>TC-017691 to TC-017724 (34 TCs)<br>TC-017726 to TC-017738 (13 TCs)<br>TC-017741 to TC-017762 (22 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-09`, `D-11`

</td>
<td align="left" valign="top">

**The card type belongs to this card family; 020 Credit is not required.**<br><br>The validator expects Prompt Code card type 020 (Credit) on every request; Appendix E-2b lists the sent card type in the network's own card family (debit, EBT, fleet, proprietary, stored value, check, loyalty).<br><br>**Conclusion:** An Appendix E-2b financial card type of the fleet card family (001 is listed as '001 BUYPASS fleet Fleet'); not 020 Credit<br><br>**Specification check:**<br>
**compendium p.274** [AI review]: "001 BUYPASS fleet Fleet" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=274>)<br><br>
**Recorded reviews:** `8c83bbe2` · `e38f485a`; **REJECTED** 2; confidence `high` 2<br>**Detailed report:** [technical sheet, AI review](<BUYPASS_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 2](<BUYPASS_Fleet_Defect_Demo_Sheet.md#d2>) · [technical sheet, Defect 6](<BUYPASS_Fleet_Defect_Demo_Sheet.md#d6>) · [easy-read card 4](<BUYPASS_Fleet_Defect_Sheet_Easy_Read.md#p4>) · [easy-read card 8](<BUYPASS_Fleet_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017360** (BR15_TS1_TC13)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-017360.step1.purchase.json`, `TD-TC-017360.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 -> PromptCode -> CardType`<br><br>**Step 2: What the test data sends / setup.** `0001 (card type 001)` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-017360.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a BUYPASS Fleet test and Appendix E-2b lists 001 as a financial Prompt Code card type of the fleet card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** An Appendix E-2b financial card type of the fleet card family (001 is listed as '001 BUYPASS fleet Fleet'); not 020 Credit

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r25"></a>25

</td>
<td align="left" valign="top">

**2 reviewed TCs**<br>TC-017498 → TD-TC-017498.step1.purchase.json, TD-TC-017498.step2.reversal.json (REJECTED `802cb77b`)<br>TC-017486 → TD-TC-017486.json (REJECTED `181d720c`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (48):**<br>TC-017487 to TC-017491 (5 TCs)<br>TC-017493 to TC-017496 (4 TCs)<br>TC-017499 to TC-017515 (17 TCs)<br>TC-017518<br>TC-017605 to TC-017616 (12 TCs)<br>TC-017667 to TC-017674 (8 TCs)<br>TC-017742<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-09`, `D-11`

</td>
<td align="left" valign="top">

**The MasterCard MIT/CIT table is not required for this card brand.**<br><br>The credential-on-file requests already send Table 032/08 and Table 049/02; the only missing item the validator names is Table 056 sub-table 09, which ATL105 describes for the MasterCard card type.<br><br>**Conclusion:** No Table 056 sub-table 09 for a BUYPASS Fleet card; the COF indicators 032/08 and 049/02 are sent<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.142** (printed 10-65) [AI review]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=142>)<br><br>
**Recorded reviews:** `802cb77b` · `181d720c`; **REJECTED** 2; confidence `high` 2<br>**Detailed report:** [technical sheet, AI review](<BUYPASS_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 6](<BUYPASS_Fleet_Defect_Demo_Sheet.md#d6>) · [technical sheet, Defect 2](<BUYPASS_Fleet_Defect_Demo_Sheet.md#d2>) · [easy-read card 5](<BUYPASS_Fleet_Defect_Sheet_Easy_Read.md#p5>) · [easy-read card 9](<BUYPASS_Fleet_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017498** (BR15_TS5_TC12)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-017498.step1.purchase.json`, `TD-TC-017498.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 1 Segment 111 -> Table 056 sub-table 09`<br><br>**Step 2: What the test data sends / setup.** `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-017498.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a BUYPASS Fleet test.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** No Table 056 sub-table 09 for a BUYPASS Fleet card; the COF indicators 032/08 and 049/02 are sent

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r26"></a>26

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-017377 → TD-TC-017377.step1.purchase.json, TD-TC-017377.step2.totals.json (REJECTED `dffafbc3`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (29):**<br>TC-017416 → TD-TC-017416.step1.purchase.json, TD-TC-017416.step2.totals.json<br>TC-017449 → TD-TC-017449.step1.purchase.json, TD-TC-017449.step2.totals.json<br>TC-017482 → TD-TC-017482.step1.purchase.json, TD-TC-017482.step2.totals.json<br>TC-017513 → TD-TC-017513.step1.purchase.json, TD-TC-017513.step2.totals.json<br>TC-017548 → TD-TC-017548.step1.purchase.json, TD-TC-017548.step2.totals.json<br>TC-017561 → TD-TC-017561.step1.auth-only.json, TD-TC-017561.step2.completion.json, TD-TC-017561.step3.totals.json<br>TC-017562 → TD-TC-017562.step1.auth-only.json, TD-TC-017562.step2.totals.json<br>TC-017574 → TD-TC-017574.step1.auth-only.json, TD-TC-017574.step2.completion.json, TD-TC-017574.step3.totals.json<br>TC-017575 → TD-TC-017575.step1.auth-only.json, TD-TC-017575.step2.totals.json<br>TC-017587 → TD-TC-017587.step1.auth-only.json, TD-TC-017587.step2.completion.json, TD-TC-017587.step3.totals.json<br>TC-017588 → TD-TC-017588.step1.auth-only.json, TD-TC-017588.step2.totals.json<br>TC-017600 → TD-TC-017600.step1.auth-only.json, TD-TC-017600.step2.completion.json, TD-TC-017600.step3.totals.json<br>TC-017601 → TD-TC-017601.step1.auth-only.json, TD-TC-017601.step2.totals.json<br>TC-017613 → TD-TC-017613.step1.auth-only.json, TD-TC-017613.step2.completion.json, TD-TC-017613.step3.totals.json<br>TC-017614 → TD-TC-017614.step1.auth-only.json, TD-TC-017614.step2.totals.json<br>TC-017625 → TD-TC-017625.step1.auth-only.json, TD-TC-017625.step2.completion.json, TD-TC-017625.step3.totals.json<br>TC-017626 → TD-TC-017626.step1.auth-only.json, TD-TC-017626.step2.totals.json<br>TC-017636 → TD-TC-017636.step1.return.json, TD-TC-017636.step2.void-return.json, TD-TC-017636.step3.totals.json<br>TC-017637 → TD-TC-017637.step1.return.json, TD-TC-017637.step2.totals.json<br>TC-017645 → TD-TC-017645.step1.return.json, TD-TC-017645.step2.void-return.json, TD-TC-017645.step3.totals.json<br>TC-017646 → TD-TC-017646.step1.return.json, TD-TC-017646.step2.totals.json<br>TC-017654 → TD-TC-017654.step1.return.json, TD-TC-017654.step2.void-return.json, TD-TC-017654.step3.totals.json<br>TC-017655 → TD-TC-017655.step1.return.json, TD-TC-017655.step2.totals.json<br>TC-017663 → TD-TC-017663.step1.return.json, TD-TC-017663.step2.void-return.json, TD-TC-017663.step3.totals.json<br>TC-017664 → TD-TC-017664.step1.return.json, TD-TC-017664.step2.totals.json<br>TC-017672 → TD-TC-017672.step1.return.json, TD-TC-017672.step2.void-return.json, TD-TC-017672.step3.totals.json<br>TC-017673 → TD-TC-017673.step1.return.json, TD-TC-017673.step2.totals.json<br>TC-017680 → TD-TC-017680.step1.return.json, TD-TC-017680.step2.void-return.json, TD-TC-017680.step3.totals.json<br>TC-017681 → TD-TC-017681.step1.return.json, TD-TC-017681.step2.totals.json

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-11`

</td>
<td align="left" valign="top">

**The totals card label matches this card family; the CC bucket does not apply.**<br><br>The validator expects the CC bucket of a MasterCard Credit card on every Totals Request; Section 9.2 lists the category that the reviewed label names (AO, TE, DS, DB, FL, PR, CK, EF).<br><br>**Conclusion:** 'FL' (Section 9.2 category of this flow), as sent<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.69** (printed 9-7) [AI review]: "FL Fleet" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=69>)<br><br>
**Recorded reviews:** `dffafbc3`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<BUYPASS_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 6](<BUYPASS_Fleet_Defect_Demo_Sheet.md#d6>) · [easy-read card 10](<BUYPASS_Fleet_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017377** (BR15_TS1_TC29)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-017377.step1.purchase.json`, `TD-TC-017377.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 105 -> CardLabel`<br><br>**Step 2: What the test data sends / setup.** `'FL'` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-017377.step1.purchase.json, TD-TC-017377.step2.totals.json. The totals request (line 20) uses the 'FL' category and fleet card transactions, which Section 9.2 groups under 'FL'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** 'FL' (Section 9.2 category of this flow), as sent

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r27"></a>27

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-017361 → TD-TC-017361.step1.purchase.json, TD-TC-017361.step2.reversal.json (REJECTED `8347de35`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (25):**<br>TC-017363 → TD-TC-017363.step1.purchase.json, TD-TC-017363.step2.timeout-reversal.json<br>TC-017400 → TD-TC-017400.step1.purchase.json, TD-TC-017400.step2.reversal.json<br>TC-017402 → TD-TC-017402.step1.purchase.json, TD-TC-017402.step2.timeout-reversal.json<br>TC-017433 → TD-TC-017433.step1.purchase.json, TD-TC-017433.step2.reversal.json<br>TC-017435 → TD-TC-017435.step1.purchase.json, TD-TC-017435.step2.timeout-reversal.json<br>TC-017466 → TD-TC-017466.step1.purchase.json, TD-TC-017466.step2.reversal.json<br>TC-017468 → TD-TC-017468.step1.purchase.json, TD-TC-017468.step2.timeout-reversal.json<br>TC-017499 → TD-TC-017499.step1.purchase.json, TD-TC-017499.step2.reversal.json<br>TC-017501 → TD-TC-017501.step1.purchase.json, TD-TC-017501.step2.timeout-reversal.json<br>TC-017532 → TD-TC-017532.step1.purchase.json, TD-TC-017532.step2.reversal.json<br>TC-017534 → TD-TC-017534.step1.purchase.json, TD-TC-017534.step2.timeout-reversal.json<br>TC-017555 → TD-TC-017555.step1.auth-only.json, TD-TC-017555.step2.completion.json<br>TC-017568 → TD-TC-017568.step1.auth-only.json, TD-TC-017568.step2.completion.json<br>TC-017581 → TD-TC-017581.step1.auth-only.json, TD-TC-017581.step2.completion.json<br>TC-017594 → TD-TC-017594.step1.auth-only.json, TD-TC-017594.step2.completion.json<br>TC-017607 → TD-TC-017607.step1.auth-only.json, TD-TC-017607.step2.completion.json<br>TC-017619 → TD-TC-017619.step1.auth-only.json, TD-TC-017619.step2.completion.json<br>TC-017633 → TD-TC-017633.step1.return.json, TD-TC-017633.step2.void-return.json<br>TC-017642 → TD-TC-017642.step1.return.json, TD-TC-017642.step2.void-return.json<br>TC-017651 → TD-TC-017651.step1.return.json, TD-TC-017651.step2.void-return.json<br>TC-017660 → TD-TC-017660.step1.return.json, TD-TC-017660.step2.void-return.json<br>TC-017669 → TD-TC-017669.step1.return.json, TD-TC-017669.step2.void-return.json<br>TC-017677 → TD-TC-017677.step1.return.json, TD-TC-017677.step2.void-return.json<br>TC-017736 → TD-TC-017736.json<br>TC-017737 → TD-TC-017737.json

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`C-07`

</td>
<td align="left" valign="top">

**The 'different terminal' is an environment value, not a test-data defect.**<br><br>The second terminal of a different-terminal test is generated; the recorded BA/dev decision classes it as an environment value assigned by BUYPASS. Where Segment 100 is deliberately omitted there is no terminal at all.<br><br>**Conclusion:** A second terminal assigned and set up by BUYPASS for execution<br><br>
**Recorded reviews:** `8347de35`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<BUYPASS_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 7](<BUYPASS_Fleet_Defect_Demo_Sheet.md#d7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017361** (BR15_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-017361.step1.purchase.json`, `TD-TC-017361.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 -> TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1 JX41894821001)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened TD-TC-017361.step1.purchase.json, TD-TC-017361.step2.reversal.json and their sidecars. The different-terminal step deliberately uses a second generated Terminal Identifier (JX41894821002); the recorded BA/dev decision for C-07 classes this generated terminal as an environment value that BUYPASS assigns at execution, not a test-data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** A second terminal assigned and set up by BUYPASS for execution

</td>
</tr>
</tbody>
</table>
