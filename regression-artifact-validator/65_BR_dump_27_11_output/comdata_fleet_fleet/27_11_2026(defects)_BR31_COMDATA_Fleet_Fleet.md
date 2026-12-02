# Run Set 27-11-2026: Defect Sheet (BR31 COMDATA Fleet Fleet, ATL105 2026-4)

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

[`65_BR_dump_27_11\comdata_fleet_fleet\test_cases\test_cases.jsonl`](<../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl>) (368 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

[`65_BR_dump_27_11\comdata_fleet_fleet\test_data`](<../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data>) (609 files)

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

`atl105-full-generated-0bb9c86c01` (business requirement **BR31**, Fleet card family; generator run `20261127T140204857886Z`, state `CANDIDATE`, dimension mapping `candidate`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

[COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md](<COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md>) (technical sheet) · [COMDATA_Fleet_Fleet_Defect_Sheet_Easy_Read.md](<COMDATA_Fleet_Fleet_Defect_Sheet_Easy_Read.md>) (easy-read sheet)

</td>
</tr>
<tr>
<td align="left" valign="top">

Validation

</td>
<td align="left" valign="top">

`atl105_kb.py validate-run`, run key `comdata_fleet_fleet:main:20261130-172403-1545dd`: BLOCKED 1 · FAIL 367; AI review: 21 recorded results (NEEDS_SME 9 · REJECTED 6 · CONFIRMED 4 · COMPLIANT 2); `finalize` citation problems: 0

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

1-3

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

4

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

8-19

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

20-24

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

**Coverage of the main report:** every section of [COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md](<COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md>) and every card of [COMDATA_Fleet_Fleet_Defect_Sheet_Easy_Read.md](<COMDATA_Fleet_Fleet_Defect_Sheet_Easy_Read.md>) has a row here.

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

§ Purpose and scope: readiness of the 368 TCs (368 `pending_sme`)

</td>
<td align="left" valign="top">

19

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

18

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 1: Follow-on steps send the keyed card's expiry as MMYY instead of YYMM (`D-16`; 59 TCs)

</td>
<td align="left" valign="top">

9

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 2: Other negative tests that break a second rule besides the one under test (`D-09`; 115 TCs)

</td>
<td align="left" valign="top">

2-3, 21-22

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 3: Totals Request does not match the transactions of the flow (`D-01`; 12 TCs)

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

10

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 5: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready (`I-01`; 367 TCs)

</td>
<td align="left" valign="top">

16

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 6: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) (`D-11`; 252 TCs)

</td>
<td align="left" valign="top">

21-23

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

§ Defect 8: Expiry format for stored credentials (entry mode 10) not stated (`S-01`; 52 TCs)

</td>
<td align="left" valign="top">

13

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 9: Totals Request device versions are generated placeholders (`I-05`; 36 TCs)

</td>
<td align="left" valign="top">

17

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 10: Totals: Authorization Only (AO) bucket after the flow (`S-02`; 6 TCs)

</td>
<td align="left" valign="top">

14

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 11: Expected Response Code not stated for a step, or several codes accepted (`C-04`; 94 TCs)

</td>
<td align="left" valign="top">

8

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 12: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (`I-12`; 34 TCs)

</td>
<td align="left" valign="top">

18

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 13: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (`Q-03`; 32 TCs)

</td>
<td align="left" valign="top">

4

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Not defects (shown so they are not raised again)

</td>
<td align="left" valign="top">

No defect row: 1 × Information, 4 × Intended violation of a negative test (correct) in the sheet's examples; validator groups `INFO` 178 TC findings, `N-01` 61 TC findings, `V-01` 27 TC findings (N-01 = intended violation of a negative test, INFO = information, V-01 = rule not applicable)

</td>
</tr>
<tr>
<td align="left" valign="top">

§ AI review (Copilot): 21 recorded results

</td>
<td align="left" valign="top">

NEEDS_SME 9 (rows 8-15); REJECTED 6 (rows 21-24); CONFIRMED 4 (rows 1-2, 18); COMPLIANT 2 (no defect; listed in the technical sheet)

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

9

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 4: Prompt Code is not valid (Other negative tests that break a second rule besides the one under test) (`D-09`)

</td>
<td align="left" valign="top">

21

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 5: The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test) (`D-09`)

</td>
<td align="left" valign="top">

22

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 6: Table 005 value is not valid (Other negative tests that break a second rule besides the one under test) (`D-09`)

</td>
<td align="left" valign="top">

3

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 7: Negative tests whose premise is not in ATL105 - the expected decline is not justified (`C-02`)

</td>
<td align="left" valign="top">

10

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 8: Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

21

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 9: The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

22

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 10: Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

23

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 11: Expected Response Code not stated for a step, or several codes accepted (`C-04`)

</td>
<td align="left" valign="top">

8

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 12: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (`Q-03`)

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

19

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

**12 TCs**<br>TC-025264 → TD-TC-025264.step1.auth-only.json, TD-TC-025264.step2.completion.json, TD-TC-025264.step3.totals.json<br>TC-025265 → TD-TC-025265.step1.auth-only.json, TD-TC-025265.step2.totals.json<br>TC-025282 → TD-TC-025282.step1.auth-only.json, TD-TC-025282.step2.completion.json, TD-TC-025282.step3.totals.json<br>TC-025283 → TD-TC-025283.step1.auth-only.json, TD-TC-025283.step2.totals.json<br>TC-025300 → TD-TC-025300.step1.auth-only.json, TD-TC-025300.step2.completion.json, TD-TC-025300.step3.totals.json<br>TC-025301 → TD-TC-025301.step1.auth-only.json, TD-TC-025301.step2.totals.json<br>TC-025318 → TD-TC-025318.step1.auth-only.json, TD-TC-025318.step2.completion.json, TD-TC-025318.step3.totals.json<br>TC-025319 → TD-TC-025319.step1.auth-only.json, TD-TC-025319.step2.totals.json<br>TC-025336 → TD-TC-025336.step1.auth-only.json, TD-TC-025336.step2.completion.json, TD-TC-025336.step3.totals.json<br>TC-025337 → TD-TC-025337.step1.auth-only.json, TD-TC-025337.step2.totals.json<br>TC-025353 → TD-TC-025353.step1.auth-only.json, TD-TC-025353.step2.completion.json, TD-TC-025353.step3.totals.json<br>TC-025354 → TD-TC-025354.step1.auth-only.json, TD-TC-025354.step2.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(The final totals do not add up the approved transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**The final totals do not add up the approved transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Why (AI review):** Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation.<br><br>**Review:** ❌ confirmed by the AI review on TC-025264 (result `b432e4a9`, high confidence); the other 11 listed TCs carry the same validator finding and were not reviewed one by one.<br><br>**Fix:** count 00001, amount 00001500, grand total 00001500 for this flow<br><br>**Specification check:**<br>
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
**Detailed report:** [easy-read card 2](<COMDATA_Fleet_Fleet_Defect_Sheet_Easy_Read.md#p2>) · [technical sheet, Defect 3](<COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#d3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025264** (BR31_TS7_TC16)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-025264.step1.auth-only.json`, `TD-TC-025264.step2.completion.json`, `TD-TC-025264.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-025264.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `3` + `001`<br>• **Account Number** = **`5565185376275819`**<br>• **Card Discretionary Block Data** = **`30091012376243702412`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-025264.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5565185376275819`**<br>• **Card Discretionary Block Data** = **`3009`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`14ZAMI`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-025264.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Card Label** = **`FL  `**<br>• **Card Type Total Count** = **`00001`** ✅ (matches the expected value)<br>• **Card Type Total Amount** = **`00000000`** ❌<br>• **Grand Total** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-025264.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step3.totals.json#L5) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r2"></a>2

</td>
<td align="left" valign="top">

**3 TCs**<br>TC-025421 → TD-TC-025421.json<br>TC-025423 → TD-TC-025423.json<br>TC-025430 → TD-TC-025430.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(A negative test also leaves out Table 030, a second violation)<br>`D-09`

</td>
<td align="left" valign="top">

**A negative test also leaves out Table 030, a second violation.**<br><br>This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions.<br><br>**Why (AI review):** Opened TD-TC-025421.json and its sidecar. The step is a credential-on-file transaction (entry mode 10) and sends no Table 030; the negative objective ('Required field Sequence Number omitted') targets another rule, so the missing table is a second violation.<br><br>**Review:** ❌ confirmed by the AI review on TC-025421 (result `4b0b2a50`, high confidence); the other 2 listed TCs carry the same validator finding and were not reviewed one by one.<br><br>**Fix:** Table 030 (10 characters) for the certified terminal<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.561** (printed Appendix I-19), Appendix I. Variable Information Data Layouts - POS Condition Code (Table 030): "Required for all EMV transactions, all internet based transactions (Ex: Mobile Commerce, ecommerce and In App), and all Credential on File transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=561)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)<br>
**ATL105 2026-3, PDF p.561** (printed Appendix I-19): definition of Table 030 POS Condition Code (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=561)<br>
**VARINFO-RULE-044** (compendium p.258) [AI review]: "EMV, internet (mCommerce, eCommerce, In-App) or COF txn → Table 030 present, 10 chars" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=258)<br>
**VARINFO-RULE-044** (compendium p.258): "EMV, internet (mCommerce, eCommerce, In-App) or COF txn → Table 030 present, 10 chars pI-19" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=258)<br>
**Compendium p.232**: Table 030 POS Condition Code, the table in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=232)<br><br>
**Detailed report:** [easy-read card 1](<COMDATA_Fleet_Fleet_Defect_Sheet_Easy_Read.md#p1>) · [technical sheet, Defect 2](<COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#d2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025421** (BR31_TS17_TC1)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Account Verification Required field Sequence Number omitted → declined"*<br>**Goal:** Required field Sequence Number omitted<br>**File:** `TD-TC-025421.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `062`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `A` + `001`<br>• **Account Number** = **`5560840532060308`**<br>• **Card Discretionary Block Data** = **`0231`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 101 (Fleet), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Segment 102 (Product Code), Length `025`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`2000`**<br>• **Product Amount** = **`0`**<br><br>**Step 5: Segment 111 (Variable Information), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ❌<br>• **Actual** = `tables sent: 005, 031` ❌<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-025421.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025421.json#L58) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r3"></a>3

</td>
<td align="left" valign="top">

**2 TCs**<br>TC-025419 → TD-TC-025419.json<br>TC-025425 → TD-TC-025425.json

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
**Detailed report:** [easy-read card 6](<COMDATA_Fleet_Fleet_Defect_Sheet_Easy_Read.md#p6>) · [technical sheet, Defect 2](<COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#d2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025419** (BR31_TS13_TC2)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Account Verification Approval Number one byte over its documented maximum length (6) → declined"*<br>**Goal:** Approval Number one byte over its documented maximum length (6)<br>**File:** `TD-TC-025419.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `091`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `A` + `001`<br>• **Account Number** = **`5562976189537772`**<br>• **Card Discretionary Block Data** = **`30041017276467162112`**<br>• **Approval Number** = **`AAAAAAA`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 101 (Fleet), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Segment 102 (Product Code), Length `025`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`2000`**<br>• **Product Amount** = **`0`**<br><br>**Step 5: Segment 111 (Variable Information), Length `026`.** ⚠️<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What the checker reports.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Check by hand:** step 1, [TD-TC-025419.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025419.json#L58) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r4"></a>4

</td>
<td align="left" valign="top">

**32 TCs**<br>TC-025039, TC-025046, TC-025055, TC-025079, TC-025086, TC-025095<br>TC-025113, TC-025120, TC-025129, TC-025147, TC-025154, TC-025163<br>TC-025181, TC-025188, TC-025197, TC-025215, TC-025222, TC-025231<br>TC-025417 to TC-025430 (14 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 quote cited in the test case is not word for word on its page)<br>`Q-03`

</td>
<td align="left" valign="top">

**The ATL105 quote cited in the test case is not word for word on its page.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [easy-read card 12](<COMDATA_Fleet_Fleet_Defect_Sheet_Easy_Read.md#p12>) · [technical sheet, Defect 13](<COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#d13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025039** (BR31_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-025039.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5567582477716485`**<br>• **Card Discretionary Block Data** = **`31111017448450713912`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 101 (Fleet), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Segment 102 (Product Code), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Segment 111 (Variable Information), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What the checker reports.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L2)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r5"></a>5

</td>
<td align="left" valign="top">

**No TC exists** for these codes<br>Source: `comdata_fleet_fleet\test_cases\coverage_report.json` →<br>• `dimension_codes.transaction_type.missing` = `4`, `5`<br>• `dimension_codes.card_type.missing` = `053`, `059`, `060`, `070`, `071`, `080`, `081`, `083`<br>• `dimension_codes.entry_mode.missing` = `80`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(spec values never tested)

</td>
<td align="left" valign="top">

**Transaction types `4`, `5` and card types `053`, `059`, `060`, `070`, `071`, `080`, `081`, `083` and POS entry mode `80` are expected but never used by a positive test case.**<br><br>The generator's own coverage report lists, per dimension, the codes it **expects** for this BR and the codes that appear **in a positive** test:<br>• **Transaction types** (Appendix G, compendium p.276): expects 5, positive tests use 3; missing: **`4`** = *Customer-activated Purchase/Capture Customer-activated purchase completion*; **`5`** = *Customer-activated Authorization Only Customer-activated authorization only (no draft capture)*<br>• **Card types** (Appendix E-2b, compendium p.274): expects 9, positive tests use 1; missing: **`053`** = *ExxonMobil Fleet Fleet*; **`059`** = *Wright Express Fleet*; **`060`** = *Voyager℠ Fleet*; **`070`** = *Valero Fleet Fleet*; **`071`** = *Fleet One Fleet*; **`080`** = *MasterCard® fleet Fleet*; **`081`** = *Fuelman/Gascard Fleet*; **`083`** = *Cardlock Fuel System, Inc. fleet Fleet (only in this table, not in Table Load table)*<br>• **POS entry modes** (Appendix J, compendium p.280): expects 8, positive tests use 7; missing: **`80`** = *Chip card capable – unaltered track data read (contact EMV fallback to swiped)*<br><br>**Effect:** if the host mishandles these values, no positive test of this BR would catch it.<br><br>**Fix:** add at least one happy-path TC per missing code, or record an SME decision that the code is out of scope for this BR.

</td>
<td align="left" valign="top">

**Reference test case:** **TC-025038** (BR31_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Why this one:** it is the BR's first happy path; a test for a missing code would be this message with only that code changed.<br>**File:** `TD-TC-025038.step1.purchase.json`, `TD-TC-025038.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-025038.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5562736739216396`**<br>• **Card Discretionary Block Data** = **`27041018165624152812`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`033`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br><br>**Step 2 file: `TD-TC-025038.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5562736739216396`**<br>• **Card Discretionary Block Data** = **`2704`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`KANM6I`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br><br>**What is missing.** no positive TC uses transaction types `4`, `5` (coverage report `in_a_positive` = `0`, `3`, `A`); no positive TC uses card types `053`, `059`, `060`, `070`, `071`, `080`, `081`, `083` (coverage report `in_a_positive` = `001`); no positive TC uses POS entry modes `80` (coverage report `in_a_positive` = `01`, `02`, `10`, `79`, `82`, `90`, `91`) ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r6"></a>6

</td>
<td align="left" valign="top">

**45 scenarios with no test cases** (no TD files exist)<br>• 15 × `@SUPERMARKET-ATTENDED`<br>• 15 × `@MAIL_ORDER-ATTENDED`<br>• 15 × `@UTILITIES-ATTENDED`<br>Source: `comdata_fleet_fleet\test_cases\coverage_report.json` → `scenarios.without_test_cases`; `skips_by_reason`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(scenarios deferred / skipped)

</td>
<td align="left" valign="top">

**45 of the 88 planned scenarios (51%) produced no test cases.**<br><br>A **scenario** is a combination of card program, transaction, entry mode and merchant context. The generator planned **88** for this BR and built test cases for **43**.<br><br>**Why the others are missing:**<br>• **15 scenarios**: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **15 scenarios**: *"deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **15 scenarios**: *"deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br><br>**Effect:** whole merchant contexts are untested until the SME decides.<br><br>**Fix:** get the SME decision on the deferred contexts, then regenerate.

</td>
<td align="left" valign="top">

**Example scenario (no test data):** **`TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED`**<br><br>**Step 1: Is there a TC?** No. The coverage report lists it under `scenarios.without_test_cases`, so no `TD-TC-…json` file exists.<br><br>**Step 2: Why not?** The coverage report gives the reason: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*.<br><br>**Step 3: Action.** The SME decides on the context → the generator regenerates → TCs and TDs are created.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r7"></a>7

</td>
<td align="left" valign="top">

**All 368 TCs** (rules are only checked inside other tests)<br>Source: `comdata_fleet_fleet\test_cases\coverage_report.json` → `rules`:<br>• `linked_request_rules` = **467**<br>• `tested_by_own_test_case` = **0**<br>• `referenced_on_happy_paths` = **467**<br>• `response_check_rules` = **17**

</td>
<td align="left" valign="top">

**Coverage gap**<br>(no dedicated test per spec rule)

</td>
<td align="left" valign="top">

**None of the 467 request rules has its own dedicated test case.**<br><br>The generator linked **467** spec rules to the request messages of this BR. `referenced_on_happy_paths` = 467: they are checked as side conditions inside happy-path tests, and `tested_by_own_test_case` = **0**. This BR has 116 negative / boundary TCs (`negative_share` = 0.315).<br><br>**Effect:** a happy path proves that a correct message is accepted; it does not prove that a wrong one is rejected.<br><br>**Fix:** treat the rule coverage as indirect only, and add focused negative TCs for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry), each breaking **one** rule.

</td>
<td align="left" valign="top">

**Example test case:** **TC-025038** (BR31_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**File:** `TD-TC-025038.step1.purchase.json`, `TD-TC-025038.step2.reversal.json`<br><br>**Step 1: What the TC carries.** **23 `rule_checks`**, for example:<br>• **`LEG-TXN-TYPE`**: Prompt Code positions 1-1 must be in `0` (*Appendix G Transaction Type of the leg (element 78 p.400-401)*); sent `0` ✅<br>• **`LEG-CARD-TYPE`**: Prompt Code positions 2-4 must be in `001` (*Appendix E card type (element 78 p.400-401)*); sent `001` ✅<br>• **`LEG-ENTRY-MODE`**: Table 005 positions 1-2 must be in `90` (*Appendix J PAN Entry Mode (Table 005 positions 1-2, p.638; follow-on 90 → 02)*); sent `90` ✅<br><br>**Step 2: What this proves.** Only that a **correct** value is accepted.<br><br>**Step 3: What is missing.** The coverage report counts `tested_by_own_test_case` = 0: no TC was built to break one of these rules on its own and expect the decline.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r8"></a>8

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-025038 → TD-TC-025038.step1.purchase.json, TD-TC-025038.step2.reversal.json (NEEDS_SME `6bfa2c08`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (93):**<br>TC-025061 to TC-025063 (3 TCs)<br>TC-025065 to TC-025068 (4 TCs)<br>TC-025075<br>TC-025101 to TC-025103 (3 TCs)<br>TC-025105 to TC-025108 (4 TCs)<br>TC-025135 to TC-025137 (3 TCs)<br>TC-025139 to TC-025142 (4 TCs)<br>TC-025169 to TC-025171 (3 TCs)<br>TC-025173 to TC-025176 (4 TCs)<br>TC-025201 to TC-025203 (3 TCs)<br>TC-025205 to TC-025208 (4 TCs)<br>TC-025237 to TC-025239 (3 TCs)<br>TC-025241 to TC-025244 (4 TCs)<br>TC-025249, TC-025256, TC-025258, TC-025259, TC-025262, TC-025263<br>TC-025274, TC-025276, TC-025277, TC-025280, TC-025281, TC-025292<br>TC-025294, TC-025295, TC-025298, TC-025299, TC-025310, TC-025312<br>TC-025313, TC-025316, TC-025317, TC-025328, TC-025330, TC-025331<br>TC-025334, TC-025335, TC-025345, TC-025347, TC-025348, TC-025351<br>TC-025352, TC-025358, TC-025359, TC-025362, TC-025363, TC-025366<br>TC-025367, TC-025370, TC-025371, TC-025374, TC-025375, TC-025377<br>TC-025378, TC-025388, TC-025391, TC-025394, TC-025397, TC-025400<br>TC-025434, TC-025442<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`C-04`

</td>
<td align="left" valign="top">

**The test case accepts several response codes or leaves the expected code open.**<br><br>The definition accepts more than one Response Code (or none) for a step. Without a verified single code the test cannot fail for the right reason; the code must come from BUYPASS or a reference run.<br><br>**Action:** An operation-specific Response Code oracle<br><br>
**Recorded reviews:** `6bfa2c08`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 11](<COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#d11>) · [easy-read card 11](<COMDATA_Fleet_Fleet_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025038** (BR31_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-025038.step1.purchase.json`, `TD-TC-025038.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Expected Response Code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-025038.step1.purchase.json, TD-TC-025038.step2.reversal.json. ⚠️<br><br>**Step 4: Action.** An operation-specific Response Code oracle

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r9"></a>9

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-025125 → TD-TC-025125.step1.purchase.json, TD-TC-025125.step2.reversal.json (NEEDS_SME `7b77eea5`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (58):**<br>TC-025126 to TC-025128 (3 TCs)<br>TC-025135 to TC-025142 (8 TCs)<br>TC-025159 to TC-025162 (4 TCs)<br>TC-025169 to TC-025176 (8 TCs)<br>TC-025193 to TC-025196 (4 TCs)<br>TC-025201 to TC-025208 (8 TCs)<br>TC-025288, TC-025289, TC-025292, TC-025294, TC-025295, TC-025298<br>TC-025299, TC-025306, TC-025307, TC-025310, TC-025312, TC-025313<br>TC-025316, TC-025317, TC-025324, TC-025325, TC-025328, TC-025330<br>TC-025331, TC-025334, TC-025335, TC-025394, TC-025397<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`D-16`

</td>
<td align="left" valign="top">

**The follow-on expiry format is stated only for credit, debit and stored value cards.**<br><br>The follow-on step repeats the keyed MMYY expiry, which read as YYMM is not a valid month. ATL105 states the YYMM follow-on format for credit, debit and stored value processing, but not for these card families; the statement is not generalized.<br><br>**Action:** BUYPASS-confirmed follow-on card data format for COMDATA Fleet Fleet (if YYMM as for credit, debit and stored value: 2810)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15) [AI review]: "followed by the 4 digit Expiration Date (Storage format – YYMM)" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br><br>
**Recorded reviews:** `7b77eea5`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 1](<COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#d1>) · [easy-read card 3](<COMDATA_Fleet_Fleet_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025125** (BR31_TS3_TC11)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-025125.step1.purchase.json`, `TD-TC-025125.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 -> CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `1028 (step 1 keyed MMYY 1028; Table 005=011)` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-025125.step1.purchase.json and TD-TC-025125.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 1028) and repeats 1028, which read in the storage format YYMM is month 28 - not a valid month. ATL105 states the YYMM follow-on storage format for credit, debit and stored value processing, but not for fleet card processing; that statement is not generalized to COMDATA Fleet Fleet. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed follow-on card data format for COMDATA Fleet Fleet (if YYMM as for credit, debit and stored value: 2810)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r10"></a>10

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-025077 → TD-TC-025077.json (NEEDS_SME `97caf226`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (2):**<br>TC-025418 → TD-TC-025418.json<br>TC-025430 → TD-TC-025430.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`C-02`

</td>
<td align="left" valign="top">

**Fleet transaction support is defined outside ATL105.**<br><br>The validator checks the negative premise against the credit card list, but Section 10.6 refers fleet card processing requirements to a separate BUYPASS document.<br><br>**Action:** BUYPASS / Petroleum Industry Processing Specifications: is Mail/Phone Reversal supported for COMDATA Fleet Fleet?<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.121** (printed 10-44) [AI review]: "Please refer to the most recent version of the following documents for fleet card processing requirements" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=121>)<br><br>
**Recorded reviews:** `97caf226`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 4](<COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#d4>) · [easy-read card 7](<COMDATA_Fleet_Fleet_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025077** (BR31_TS1_TC36)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 COMDATA Fleet Fleet card (transaction not supported) → declined<br>**File:** `TD-TC-025077.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Test objective (negative premise)`<br><br>**Step 2: What the test data sends / setup.** `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 COMDATA Fleet Fleet card (transaction not supported) ->` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-025077.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of COMDATA Fleet Fleet, and Section 10.6 sends fleet card processing requirements to a separate document, so ATL105 alone cannot confirm or reject that the transaction is unsupported. ⚠️<br><br>**Step 4: Action.** BUYPASS / Petroleum Industry Processing Specifications: is Mail/Phone Reversal supported for COMDATA Fleet Fleet?

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r11"></a>11

</td>
<td align="left" valign="top">

**1 reviewed TC** (2 results)<br>TC-025181 → TD-TC-025181.json (NEEDS_SME `b6e82c33`, NEEDS_SME `d2e4b929`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Response tables that depend on a request flag cannot be checked from the request alone.**<br><br>These v2026-5 rules describe tables the host returns (K-034, K-038, K-039, K-044, K-045, K-046, K-047) only when the request sets the matching Table 049 sub-table. The opened requests were checked for the flag, but no captured host response is delivered, so the returned table's presence, value and length cannot be certified from the test data.<br><br>**Action:** Check each returned table against its request flag once a captured host response is available<br><br>**Specification check:**<br>
**ADDINFO-RULE-058** (compendium p.265) [AI review]: "Table 039 returned only when request had I-049/26" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=265>)<br>
**ADDINFO-RULE-061** (compendium p.265) [AI review]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=265>)<br><br>
**Recorded reviews:** `b6e82c33` · `d2e4b929`; **NEEDS_SME** 2; confidence `medium` 2<br>**Detailed report:** [technical sheet, AI review](<COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025181** (BR31_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-025181.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/26; response K-039`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; gating sub-table 26 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-025181.json and its sidecar. The request lacks Table 049 sub-table 26, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Check a returned Table 039 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r12"></a>12

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-025058 → TD-TC-025058.json (NEEDS_SME `7e238c68`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The Incremental Authorization transaction number is still a client / simulator value.**<br><br>Table 082 carries an awaited client value. A single original request with a provisional value cannot show that the number is unique per terminal or that it is repeated on every follow-on of the series.<br><br>**Action:** Unique TTN per open original IA; retained across its series<br><br>**Specification check:**<br>
**VARINFO-RULE-196** (compendium p.263) [AI review]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=263>)<br><br>
**Recorded reviews:** `7e238c68`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025058** (BR31_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-025058.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 -> Table 082`<br><br>**Step 2: What the test data sends / setup.** `7704; awaiting_client_value` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-025058.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. ⚠️<br><br>**Step 4: Action.** Unique TTN per open original IA; retained across its series

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r13"></a>13

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-025181 → TD-TC-025181.json (NEEDS_SME `98c39e93`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (51):**<br>TC-025182 to TC-025186 (5 TCs)<br>TC-025188 to TC-025191 (4 TCs)<br>TC-025193 to TC-025199 (7 TCs)<br>TC-025201 to TC-025211 (11 TCs)<br>TC-025214<br>TC-025323 to TC-025339 (17 TCs)<br>TC-025374 to TC-025376 (3 TCs)<br>TC-025421, TC-025423, TC-025430<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-01`

</td>
<td align="left" valign="top">

**The expiry format for stored credentials (entry mode 10) is not stated in ATL105.**<br><br>The requests use stored-credential entry mode 10. The only expiry-format rule read (MMYY) is for manually keyed cards and cannot decide the stored-credential layout.<br><br>**Action:** Clarify the expiry format for stored credentials<br><br>**Specification check:**<br>
**ELEM-A-RULE-036** (compendium p.80) [AI review]: "Manually keyed card → expiration date MMYY in No. 12" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=80>)<br><br>
**Recorded reviews:** `98c39e93`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 8](<COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#d8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025181** (BR31_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-025181.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 -> CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `1129` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-025181.json. The opened request uses stored-credential entry mode 10, not manual entry. The cited MMYY rule is conditional on manually keyed cards and cannot decide the stored-credential layout. ⚠️<br><br>**Step 4: Action.** Clarify the expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r14"></a>14

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-025264 → TD-TC-025264.step1.auth-only.json, TD-TC-025264.step2.completion.json, TD-TC-025264.step3.totals.json (NEEDS_SME `31a96d4f`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (5):**<br>TC-025282 → TD-TC-025282.step1.auth-only.json, TD-TC-025282.step2.completion.json, TD-TC-025282.step3.totals.json<br>TC-025300 → TD-TC-025300.step1.auth-only.json, TD-TC-025300.step2.completion.json, TD-TC-025300.step3.totals.json<br>TC-025318 → TD-TC-025318.step1.auth-only.json, TD-TC-025318.step2.completion.json, TD-TC-025318.step3.totals.json<br>TC-025336 → TD-TC-025336.step1.auth-only.json, TD-TC-025336.step2.completion.json, TD-TC-025336.step3.totals.json<br>TC-025353 → TD-TC-025353.step1.auth-only.json, TD-TC-025353.step2.completion.json, TD-TC-025353.step3.totals.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-02`

</td>
<td align="left" valign="top">

**The AO bucket after an Authorization Only flow is not settled.**<br><br>The grand total excludes the AO category, but the rules read do not settle a separate AO bucket after the flow; the arithmetic finding of the same flow is reviewed separately.<br><br>**Action:** Clarify the AO bucket treatment after the flow<br><br>**Specification check:**<br>
**CODE-RULE-053** (compendium p.292) [AI review]: "Grand total excludes AO, SV1, SV3, SV4, HD" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=292>)<br><br>
**Recorded reviews:** `31a96d4f`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 10](<COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#d10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025264** (BR31_TS7_TC16)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-025264.step1.auth-only.json`, `TD-TC-025264.step2.completion.json`, `TD-TC-025264.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 -> AO bucket`<br><br>**Step 2: What the test data sends / setup.** `FL  ` ⚠️<br><br>**Step 3: Conclusion.** Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-025264.step1.auth-only.json, TD-TC-025264.step2.completion.json, TD-TC-025264.step3.totals.json. ⚠️<br><br>**Step 4: Action.** Clarify the AO bucket treatment after the flow

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r15"></a>15

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-025051 → TD-TC-025051.step1.purchase.json, TD-TC-025051.step2.reversal.json (NEEDS_SME `f57437b0`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`C-05`

</td>
<td align="left" valign="top">

**The requests use another brand's card type.**<br><br>The network's requests use the Appendix E-2b card type of a different program (for example Valero 050 for every proprietary network, BUYPASS fleet 001 for most fleet networks, Certegy 041 for both check networks, Phone 078 for gift cards). ATL105 does not map authorizers to card types, so BUYPASS must confirm the card type of each network.<br><br>**Action:** The Appendix E-2b card type BUYPASS uses for COMDATA Fleet Fleet<br><br>**Specification check:**<br>
**compendium p.274** [AI review]: "001 BUYPASS fleet Fleet" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=274>)<br><br>
**Recorded reviews:** `f57437b0`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025051** (BR31_TS1_TC13)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-025051.step1.purchase.json`, `TD-TC-025051.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 -> PromptCode -> CardType`<br><br>**Step 2: What the test data sends / setup.** `0001 (001 BUYPASS fleet Fleet); card type 001 in 572 of 572 test data files with a financial Prompt Code` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-025051.step1.purchase.json and counted the card types of the network's test data. This is the COMDATA Fleet Fleet business requirement (Appendix C authorizer 33 COMDATA Fleet Fleet), but its requests use the card type that Appendix E-2b assigns to '001 BUYPASS fleet Fleet'. ATL105 does not map authorizers to card types, so the card type to use must be confirmed by BUYPASS; the validator's 'not 020' expectation is not the answer (reviewed separately). ⚠️<br><br>**Step 4: Action.** The Appendix E-2b card type BUYPASS uses for COMDATA Fleet Fleet

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r16"></a>16

</td>
<td align="left" valign="top">

**367 TCs** (validator rule `TERMINAL_PLACEHOLDER`)<br>TC-025038 to TC-025044 (7 TCs)<br>TC-025046 to TC-025049 (4 TCs)<br>TC-025051 to TC-025055 (5 TCs)<br>TC-025057 to TC-025059 (3 TCs)<br>TC-025061 to TC-025071 (11 TCs)<br>TC-025073 to TC-025084 (12 TCs)<br>TC-025086 to TC-025089 (4 TCs)<br>TC-025091 to TC-025095 (5 TCs)<br>TC-025097 to TC-025099 (3 TCs)<br>TC-025101 to TC-025111 (11 TCs)<br>TC-025113 to TC-025118 (6 TCs)<br>TC-025120 to TC-025123 (4 TCs)<br>TC-025125 to TC-025129 (5 TCs)<br>TC-025131 to TC-025133 (3 TCs)<br>TC-025135 to TC-025145 (11 TCs)<br>TC-025147 to TC-025152 (6 TCs)<br>TC-025154 to TC-025157 (4 TCs)<br>TC-025159 to TC-025163 (5 TCs)<br>TC-025165 to TC-025167 (3 TCs)<br>TC-025169 to TC-025179 (11 TCs)<br>TC-025181 to TC-025186 (6 TCs)<br>TC-025188 to TC-025191 (4 TCs)<br>TC-025193 to TC-025199 (7 TCs)<br>TC-025201 to TC-025211 (11 TCs)<br>TC-025214 to TC-025220 (7 TCs)<br>TC-025222 to TC-025225 (4 TCs)<br>TC-025227 to TC-025231 (5 TCs)<br>TC-025233 to TC-025235 (3 TCs)<br>TC-025237 to TC-025247 (11 TCs)<br>TC-025249 to TC-025265 (17 TCs)<br>TC-025267 to TC-025283 (17 TCs)<br>TC-025285 to TC-025301 (17 TCs)<br>TC-025303 to TC-025319 (17 TCs)<br>TC-025321 to TC-025354 (34 TCs)<br>TC-025356 to TC-025359 (4 TCs)<br>TC-025361 to TC-025363 (3 TCs)<br>TC-025365 to TC-025367 (3 TCs)<br>TC-025369 to TC-025371 (3 TCs)<br>TC-025373 to TC-025378 (6 TCs)<br>TC-025380 to TC-025386 (7 TCs)<br>TC-025388 to TC-025424 (37 TCs)<br>TC-025426 to TC-025446 (21 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Terminal Identifier is a generated placeholder)<br>`I-01`

</td>
<td align="left" valign="top">

**The Terminal Identifier is a generated placeholder, yet the test cases are marked ready.**<br><br>**What the validator reports:**<br>• The Terminal Identifier is a placeholder: The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.<br><br>**BA explanation:** *"Every request uses a made-up terminal. BUYPASS only accepts terminals it has set up, so these tests cannot run until the real Terminal ID is supplied - and they should not be 'ready' until then."*<br><br>**Expected:** Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.<br><br>**How to check:** merchant_provenance = placeholder; flags MERCHANT_PLACEHOLDER.<br><br>**Action:**<br>• Client / BUYPASS supply the real Terminal Identifier of the merchant's terminal; every step uses it and the Segment 100 length is recalculated.<br>• A test case with a placeholder terminal has a status other than 'ready'.<br>• A regression check flags 'ready' test cases whose merchant is a placeholder.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "The Terminal Identifier must be assigned by and set up at BUYPASS." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code)." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br><br>
**Detailed report:** [technical sheet, Defect 5](<COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#d5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025038** (BR31_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-025038.step1.purchase.json`, `TD-TC-025038.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-025038.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5562736739216396`**<br>• **Card Discretionary Block Data** = **`27041018165624152812`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`** ⚠️<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`033`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br><br>**Step 2 file: `TD-TC-025038.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5562736739216396`**<br>• **Card Discretionary Block Data** = **`2704`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`KANM6I`**<br>• **Terminal Identifier** = **`JX41894821001`** ⚠️<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br><br>**What is awaited.** The Terminal Identifier is a placeholder ⚠️<br>• **Where** = `Standard Message Data Segment -> TerminalIdentifier (every step)`<br>• **Actual** = `JX41894821001` ⚠️<br>• **Expected** = Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location.<br><br>**Why:** The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r17"></a>17

</td>
<td align="left" valign="top">

**36 TCs** (validator rule `TOTALS_VERSION_PLACEHOLDER`)<br>TC-025068, TC-025069, TC-025108, TC-025109, TC-025142, TC-025143<br>TC-025176, TC-025177, TC-025208, TC-025209, TC-025244, TC-025245<br>TC-025263 to TC-025265 (3 TCs)<br>TC-025281 to TC-025283 (3 TCs)<br>TC-025299 to TC-025301 (3 TCs)<br>TC-025317 to TC-025319 (3 TCs)<br>TC-025335 to TC-025337 (3 TCs)<br>TC-025352 to TC-025354 (3 TCs)<br>TC-025359, TC-025363, TC-025367, TC-025371, TC-025375, TC-025378<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Totals Request device versions are generated placeholders)<br>`I-05`

</td>
<td align="left" valign="top">

**Totals Request device versions are generated placeholders.**<br><br>**What the validator reports:**<br>• The device version fields of the Totals Request are generated values: ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.<br><br>**Expected:** Use the versions of the certified device that runs the test.<br><br>**How to check:** Hardware/Software/Firmware Version hold random strings.<br><br>**Action:**<br>• Client to supply the versions of the certified device.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.379** (printed 13-46), Element 43 Hardware Version (Chapter 13): "Fixed length of four or eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=379>)<br>
**ATL105 2026-3, PDF p.407** (printed 13-74), Element 96 Software Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=407>)<br>
**ATL105 2026-3, PDF p.377** (printed 13-44), Element 39 Firmware Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=377>)<br><br>
**Detailed report:** [technical sheet, Defect 9](<COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#d9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025068** (BR31_TS1_TC28)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-025068.step1.purchase.json`, `TD-TC-025068.step2.reversal.json`, `TD-TC-025068.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-025068.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560932089124361`**<br>• **Card Discretionary Block Data** = **`28011013981914270612`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-025068.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5560932089124361`**<br>• **Card Discretionary Block Data** = **`2801`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`YHQ1Y9`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-025068.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`084`** ⚠️<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br><br>**What is awaited.** The device version fields of the Totals Request are generated values ⚠️<br>• **Where** = `TD-TC-025068.step3.totals.json -> Totals Data Segment`<br>• **Actual** = `92DUR7LB, H5KNTT4K, CPKQ3ES1` ⚠️<br>• **Expected** = Use the versions of the certified device that runs the test.<br><br>**Why:** ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r18"></a>18

</td>
<td align="left" valign="top">

**34 TCs** (validator rule `KB_DECLARED_STAND_IN`)<br>Reviewed by the AI: TC-025267 (CONFIRMED `0ddd1631`), TC-025057 (CONFIRMED `9ff7745a`)<br>TC-025057, TC-025097, TC-025131, TC-025165, TC-025233, TC-025267<br>TC-025268, TC-025285, TC-025286, TC-025303, TC-025304, TC-025321<br>TC-025322, TC-025338, TC-025339, TC-025356, TC-025357, TC-025361<br>TC-025365, TC-025369, TC-025373, TC-025376, TC-025380, TC-025389<br>TC-025392, TC-025395, TC-025398, TC-025401, TC-025404, TC-025407<br>TC-025410, TC-025413, TC-025416, TC-025429<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value))<br>`I-12`

</td>
<td align="left" valign="top">

**Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value).**<br><br>**What the validator reports:**<br>• Declared stand-in (awaiting_client_value): Account Number: Declared stand-in: test_data_meta/TD-TC-025267.step1.auth-only.meta.json lists AccountNumber = '5169294386677020' as awaiting_client_value (replaced by client outcome test card (config/test_data/issuer_outcome_profiles.json)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5169294386677020'.<br><br>**Why it matters:** Declared stand-in: test_data_meta/TD-TC-025057.meta.json lists EncryptedPINBlockData = 'BE8156881E25295470C163F6DE34260A3030' as awaiting_client_value (replaced by DUKPT KSN + PIN block from the client's online-PIN test card and key (p.382)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'BE8156881E25295470C163F6DE34260A3030'.<br><br>**Expected:** Client to supply the value; recalculate the segment length when it is filled in.<br><br>**How to check:** Open the step's test_data_meta/&lt;file&gt;.meta.json: valueSubstitutions lists the field with kind awaiting_client_value; the test case lists it in awaiting_inputs.<br><br>**Action:**<br>• Client to supply the value; recalculate the segment length when it is filled in.<br><br>**AI review:** **CONFIRMED** for TC-025267 (`0ddd1631`): Opened TD-TC-025267.step1.auth-only.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.; **CONFIRMED** for TC-025057 (`9ff7745a`): Opened TD-TC-025057.json (line 16) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.<br><br>
**Detailed report:** [technical sheet, Defect 12](<COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#d12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025267** (BR31_TS7_TC18)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** Response / oracle check: Authorization Only → Purchase/Capture → declined (issuer decline)<br>**File:** `TD-TC-025267.step1.auth-only.json`, `TD-TC-025267.step2.completion.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-025267.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`083`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `3` + `001`<br>• **Account Number** = **`5169294386677020`** ⚠️<br>• **Card Discretionary Block Data** = **`300910151154748`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-025267.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5169294386677020`**<br>• **Card Discretionary Block Data** = **`3009`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`8P0L7N`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is awaited.** Declared stand-in (awaiting_client_value): Account Number ⚠️<br>• **Where** = `TD-TC-025267.step1.auth-only.json -> Standard Message Data Segment -> AccountNumber`<br>• **Actual** = `5169294386677020` ⚠️<br>• **Expected** = Client to supply the value; recalculate the segment length when it is filled in.<br><br>**Why:** Declared stand-in: test_data_meta/TD-TC-025267.step1.auth-only.meta.json lists AccountNumber = '5169294386677020' as awaiting_client_value (replaced by client outcome test card (config/test_data/issuer_outcome_profiles.json)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5169294386677020'.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r19"></a>19

</td>
<td align="left" valign="top">

**All 368 TCs** by status (`status` field in `test_cases.jsonl`):<br>• **`pending_sme`**: **368**<br><br>Scenario mapping (`requirements_scenarios\business_scenarios.json`): `unconfirmed` 88; open SME questions: 22<br><br>Validator result: BLOCKED 1 · FAIL 367

</td>
<td align="left" valign="top">

**Execution readiness blocker**

</td>
<td align="left" valign="top">

**None of the 368 test cases is marked ready to run; every test case waits for an SME decision on the scenario mapping.**<br><br>The generator gives every TC a **status**:<br>• **`pending_sme`** (368): the TC's scenario is not confirmed (`scenario_status` = `unconfirmed` on 368 TCs, `requires_sme` = true on 368). The generator's mapping of this BR's dimension pairs waits for an SME answer: `open_pair_questions.json` lists **22** questions (`txn_category-entry_mode` 16, `program-entry_mode` 6).<br><br>**Client inputs named in the TCs** (`awaiting_inputs`, TCs that name them):<br>• Terminal Identifier registered with BUYPASS (the merchant is a placeholder): 312<br>• Segment 123 SME decision: SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized' (MasterCard Token / DSRP / Visa TAVV), making Segment 123 re…: 61<br>• Segment 114 client capability: Does the merchant send SKU data?: 54<br>• Segment 153 client capability: Is the merchant entitled to First Data provisioned Network Tokens?: 54<br>• Segment 111 Variable Information Length [3] - Table 006 length follows its awaited data: 45<br>• Segment 111 Variable Information [3] - Table 006: Table 006 Currency Code Information data from the client's test data (the layout gives no single spec value) - p.555…: 45<br><br>**Effect:** the run set is generated and validated, but almost none of it can be executed yet.<br><br>**Action:** the SME answers the open mapping questions (unblocks the `pending_sme` TCs), the client supplies the awaited values (rows 16-18), and the generator rechecks the blocked TCs.

</td>
<td align="left" valign="top">

**Test case:** **TC-025038** (BR31_TS1_TC2), the BR's first happy path<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-025038.step1.purchase.json`, `TD-TC-025038.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-025038.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5562736739216396`**<br>• **Card Discretionary Block Data** = **`27041018165624152812`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`033`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br><br>**Step 2 file: `TD-TC-025038.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5562736739216396`**<br>• **Card Discretionary Block Data** = **`2704`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`KANM6I`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br><br>**Why it cannot run yet.**<br>• `status` = `pending_sme`; `scenario_status` = `unconfirmed`; `requires_sme` = `true` ⚠️<br>• Open SME question for scenario `BR31_TS1`: `Q-program-entry_mode-FLEET-MAGSTRIPE` (pair `program-entry_mode`: *Fleet* × *Magnetic Stripe*) ⚠️<br>• Awaiting: *"Terminal Identifier of merchant M01 registered with the host (merchants.json terminal_id); JX41894821001 is a same-layout generated value"* ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r20"></a>20

</td>
<td align="left" valign="top">

**367 TCs** affected; **680 findings** (no test-data change for the rejected examples)<br>Validator rule → findings / TCs:<br>• `FIELD_78` (D-09/D-11) → 572 / 367<br>• `FIELD_105_13` (D-11) → 24 / 24<br>• `COF_INDICATORS_MISSING` (D-09/D-11) → 84 / 52

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(rules written for MasterCard Credit)

</td>
<td align="left" valign="top">

**The validator applies MasterCard Credit rules to this fleet BR, so these findings do not fit the card family under test.**<br><br>Validator result of this BR: FAIL 367 of 368 TCs (MasterCard Credit itself: FAIL 34 of 839). The rules concerned:<br>• **`FIELD_78`** expects Prompt Code card type 020 (Credit) on every request (row 21)<br>• **`FIELD_105_13`** expects the CC (MasterCard / Visa) bucket on every Totals Request (row 23)<br>• **`COF_INDICATORS_MISSING`** expects the MasterCard MIT/CIT table (Table 056 sub-table 09) on credential-on-file requests (row 22)<br><br>**Review:** the AI review rejected the reviewed example of each rule (rows named above). The other findings of the same rules were not reviewed one by one; they stay listed in the easy-read sheet. This is a validator limitation, not proof that every listed request is correct.<br><br>**Action (framework owners):** make these rules network-aware before the next run. **Don't raise them as test-data defects** without checking the card family's own rules.

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** network-specific validation<br><br>**Step 1: Which rules?** The 3 validator rules in column 2. ⚠️<br><br>**Step 2: What was checked.** One reviewed example per rule, rejected with the evidence in its own row.<br><br>**Step 3: What is missing.** The other findings of those rules were not reviewed one by one.<br><br>**Step 4: Action.** Read the rows named in the description, then check the remaining TCs of a rule only if the rule is made network-aware.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r21"></a>21

</td>
<td align="left" valign="top">

**2 reviewed TCs**<br>TC-025051 → TD-TC-025051.step1.purchase.json, TD-TC-025051.step2.reversal.json (REJECTED `63a19245`)<br>TC-025038 → TD-TC-025038.step1.purchase.json, TD-TC-025038.step2.reversal.json (REJECTED `ee2b3db0`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (365):**<br>TC-025039 to TC-025044 (6 TCs)<br>TC-025046 to TC-025049 (4 TCs)<br>TC-025052 to TC-025055 (4 TCs)<br>TC-025057 to TC-025059 (3 TCs)<br>TC-025061 to TC-025071 (11 TCs)<br>TC-025073 to TC-025084 (12 TCs)<br>TC-025086 to TC-025089 (4 TCs)<br>TC-025091 to TC-025095 (5 TCs)<br>TC-025097 to TC-025099 (3 TCs)<br>TC-025101 to TC-025111 (11 TCs)<br>TC-025113 to TC-025118 (6 TCs)<br>TC-025120 to TC-025123 (4 TCs)<br>TC-025125 to TC-025129 (5 TCs)<br>TC-025131 to TC-025133 (3 TCs)<br>TC-025135 to TC-025145 (11 TCs)<br>TC-025147 to TC-025152 (6 TCs)<br>TC-025154 to TC-025157 (4 TCs)<br>TC-025159 to TC-025163 (5 TCs)<br>TC-025165 to TC-025167 (3 TCs)<br>TC-025169 to TC-025179 (11 TCs)<br>TC-025181 to TC-025186 (6 TCs)<br>TC-025188 to TC-025191 (4 TCs)<br>TC-025193 to TC-025199 (7 TCs)<br>TC-025201 to TC-025211 (11 TCs)<br>TC-025214 to TC-025220 (7 TCs)<br>TC-025222 to TC-025225 (4 TCs)<br>TC-025227 to TC-025231 (5 TCs)<br>TC-025233 to TC-025235 (3 TCs)<br>TC-025237 to TC-025247 (11 TCs)<br>TC-025249 to TC-025265 (17 TCs)<br>TC-025267 to TC-025283 (17 TCs)<br>TC-025285 to TC-025301 (17 TCs)<br>TC-025303 to TC-025319 (17 TCs)<br>TC-025321 to TC-025354 (34 TCs)<br>TC-025356 to TC-025359 (4 TCs)<br>TC-025361 to TC-025363 (3 TCs)<br>TC-025365 to TC-025367 (3 TCs)<br>TC-025369 to TC-025371 (3 TCs)<br>TC-025373 to TC-025378 (6 TCs)<br>TC-025380 to TC-025386 (7 TCs)<br>TC-025388 to TC-025428 (41 TCs)<br>TC-025430 to TC-025446 (17 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-09`, `D-11`

</td>
<td align="left" valign="top">

**The card type belongs to this card family; 020 Credit is not required.**<br><br>The validator expects Prompt Code card type 020 (Credit) on every request; Appendix E-2b lists the sent card type in the network's own card family (debit, EBT, fleet, proprietary, stored value, check, loyalty).<br><br>**Conclusion:** An Appendix E-2b financial card type of the fleet card family (001 is listed as '001 BUYPASS fleet Fleet'); not 020 Credit<br><br>**Specification check:**<br>
**compendium p.274** [AI review]: "001 BUYPASS fleet Fleet" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=274>)<br><br>
**Recorded reviews:** `63a19245` · `ee2b3db0`; **REJECTED** 2; confidence `high` 2<br>**Detailed report:** [technical sheet, AI review](<COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 2](<COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#d2>) · [technical sheet, Defect 6](<COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#d6>) · [easy-read card 4](<COMDATA_Fleet_Fleet_Defect_Sheet_Easy_Read.md#p4>) · [easy-read card 8](<COMDATA_Fleet_Fleet_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025051** (BR31_TS1_TC13)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-025051.step1.purchase.json`, `TD-TC-025051.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 -> PromptCode -> CardType`<br><br>**Step 2: What the test data sends / setup.** `0001 (card type 001)` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-025051.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a COMDATA Fleet Fleet test and Appendix E-2b lists 001 as a financial Prompt Code card type of the fleet card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** An Appendix E-2b financial card type of the fleet card family (001 is listed as '001 BUYPASS fleet Fleet'); not 020 Credit

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r22"></a>22

</td>
<td align="left" valign="top">

**2 reviewed TCs**<br>TC-025193 → TD-TC-025193.step1.purchase.json, TD-TC-025193.step2.reversal.json (REJECTED `fda1712b`)<br>TC-025181 → TD-TC-025181.json (REJECTED `97b5d426`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (50):**<br>TC-025182 to TC-025186 (5 TCs)<br>TC-025188 to TC-025191 (4 TCs)<br>TC-025194 to TC-025199 (6 TCs)<br>TC-025201 to TC-025211 (11 TCs)<br>TC-025214<br>TC-025323 to TC-025339 (17 TCs)<br>TC-025374 to TC-025376 (3 TCs)<br>TC-025421, TC-025423, TC-025430<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-09`, `D-11`

</td>
<td align="left" valign="top">

**The MasterCard MIT/CIT table is not required for this card brand.**<br><br>The credential-on-file requests already send Table 032/08 and Table 049/02; the only missing item the validator names is Table 056 sub-table 09, which ATL105 describes for the MasterCard card type.<br><br>**Conclusion:** No Table 056 sub-table 09 for a COMDATA Fleet Fleet card; the COF indicators 032/08 and 049/02 are sent<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.142** (printed 10-65) [AI review]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=142>)<br><br>
**Recorded reviews:** `fda1712b` · `97b5d426`; **REJECTED** 2; confidence `high` 2<br>**Detailed report:** [technical sheet, AI review](<COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 6](<COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#d6>) · [technical sheet, Defect 2](<COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#d2>) · [easy-read card 5](<COMDATA_Fleet_Fleet_Defect_Sheet_Easy_Read.md#p5>) · [easy-read card 9](<COMDATA_Fleet_Fleet_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025193** (BR31_TS5_TC12)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-025193.step1.purchase.json`, `TD-TC-025193.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 1 Segment 111 -> Table 056 sub-table 09`<br><br>**Step 2: What the test data sends / setup.** `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-025193.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a COMDATA Fleet Fleet test.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** No Table 056 sub-table 09 for a COMDATA Fleet Fleet card; the COF indicators 032/08 and 049/02 are sent

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r23"></a>23

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-025069 → TD-TC-025069.step1.purchase.json, TD-TC-025069.step2.totals.json (REJECTED `da9ae72c`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (23):**<br>TC-025109 → TD-TC-025109.step1.purchase.json, TD-TC-025109.step2.totals.json<br>TC-025143 → TD-TC-025143.step1.purchase.json, TD-TC-025143.step2.totals.json<br>TC-025177 → TD-TC-025177.step1.purchase.json, TD-TC-025177.step2.totals.json<br>TC-025209 → TD-TC-025209.step1.purchase.json, TD-TC-025209.step2.totals.json<br>TC-025245 → TD-TC-025245.step1.purchase.json, TD-TC-025245.step2.totals.json<br>TC-025264 → TD-TC-025264.step1.auth-only.json, TD-TC-025264.step2.completion.json, TD-TC-025264.step3.totals.json<br>TC-025265 → TD-TC-025265.step1.auth-only.json, TD-TC-025265.step2.totals.json<br>TC-025282 → TD-TC-025282.step1.auth-only.json, TD-TC-025282.step2.completion.json, TD-TC-025282.step3.totals.json<br>TC-025283 → TD-TC-025283.step1.auth-only.json, TD-TC-025283.step2.totals.json<br>TC-025300 → TD-TC-025300.step1.auth-only.json, TD-TC-025300.step2.completion.json, TD-TC-025300.step3.totals.json<br>TC-025301 → TD-TC-025301.step1.auth-only.json, TD-TC-025301.step2.totals.json<br>TC-025318 → TD-TC-025318.step1.auth-only.json, TD-TC-025318.step2.completion.json, TD-TC-025318.step3.totals.json<br>TC-025319 → TD-TC-025319.step1.auth-only.json, TD-TC-025319.step2.totals.json<br>TC-025336 → TD-TC-025336.step1.auth-only.json, TD-TC-025336.step2.completion.json, TD-TC-025336.step3.totals.json<br>TC-025337 → TD-TC-025337.step1.auth-only.json, TD-TC-025337.step2.totals.json<br>TC-025353 → TD-TC-025353.step1.auth-only.json, TD-TC-025353.step2.completion.json, TD-TC-025353.step3.totals.json<br>TC-025354 → TD-TC-025354.step1.auth-only.json, TD-TC-025354.step2.totals.json<br>TC-025359 → TD-TC-025359.step1.account-verification.json, TD-TC-025359.step2.totals.json<br>TC-025363 → TD-TC-025363.step1.account-verification.json, TD-TC-025363.step2.totals.json<br>TC-025367 → TD-TC-025367.step1.account-verification.json, TD-TC-025367.step2.totals.json<br>TC-025371 → TD-TC-025371.step1.account-verification.json, TD-TC-025371.step2.totals.json<br>TC-025375 → TD-TC-025375.step1.account-verification.json, TD-TC-025375.step2.totals.json<br>TC-025378 → TD-TC-025378.step1.account-verification.json, TD-TC-025378.step2.totals.json

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-11`

</td>
<td align="left" valign="top">

**The totals card label matches this card family; the CC bucket does not apply.**<br><br>The validator expects the CC bucket of a MasterCard Credit card on every Totals Request; Section 9.2 lists the category that the reviewed label names (AO, TE, DS, DB, FL, PR, CK, EF).<br><br>**Conclusion:** 'FL' (Section 9.2 category of this flow), as sent<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.69** (printed 9-7) [AI review]: "FL Fleet" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=69>)<br><br>
**Recorded reviews:** `da9ae72c`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 6](<COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#d6>) · [easy-read card 10](<COMDATA_Fleet_Fleet_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025069** (BR31_TS1_TC29)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-025069.step1.purchase.json`, `TD-TC-025069.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 105 -> CardLabel`<br><br>**Step 2: What the test data sends / setup.** `'FL'` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-025069.step1.purchase.json, TD-TC-025069.step2.totals.json. The totals request (line 20) uses the 'FL' category and fleet card transactions, which Section 9.2 groups under 'FL'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** 'FL' (Section 9.2 category of this flow), as sent

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r24"></a>24

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-025052 → TD-TC-025052.step1.purchase.json, TD-TC-025052.step2.reversal.json (REJECTED `a83d954e`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (25):**<br>TC-025054 → TD-TC-025054.step1.purchase.json, TD-TC-025054.step2.timeout-reversal.json<br>TC-025092 → TD-TC-025092.step1.purchase.json, TD-TC-025092.step2.reversal.json<br>TC-025094 → TD-TC-025094.step1.purchase.json, TD-TC-025094.step2.timeout-reversal.json<br>TC-025126 → TD-TC-025126.step1.purchase.json, TD-TC-025126.step2.reversal.json<br>TC-025128 → TD-TC-025128.step1.purchase.json, TD-TC-025128.step2.timeout-reversal.json<br>TC-025160 → TD-TC-025160.step1.purchase.json, TD-TC-025160.step2.reversal.json<br>TC-025162 → TD-TC-025162.step1.purchase.json, TD-TC-025162.step2.timeout-reversal.json<br>TC-025194 → TD-TC-025194.step1.purchase.json, TD-TC-025194.step2.reversal.json<br>TC-025196 → TD-TC-025196.step1.purchase.json, TD-TC-025196.step2.timeout-reversal.json<br>TC-025228 → TD-TC-025228.step1.purchase.json, TD-TC-025228.step2.reversal.json<br>TC-025230 → TD-TC-025230.step1.purchase.json, TD-TC-025230.step2.timeout-reversal.json<br>TC-025253 → TD-TC-025253.step1.auth-only.json, TD-TC-025253.step2.cancellation.json<br>TC-025255 → TD-TC-025255.step1.auth-only.json, TD-TC-025255.step2.completion.json<br>TC-025271 → TD-TC-025271.step1.auth-only.json, TD-TC-025271.step2.cancellation.json<br>TC-025273 → TD-TC-025273.step1.auth-only.json, TD-TC-025273.step2.completion.json<br>TC-025289 → TD-TC-025289.step1.auth-only.json, TD-TC-025289.step2.cancellation.json<br>TC-025291 → TD-TC-025291.step1.auth-only.json, TD-TC-025291.step2.completion.json<br>TC-025307 → TD-TC-025307.step1.auth-only.json, TD-TC-025307.step2.cancellation.json<br>TC-025309 → TD-TC-025309.step1.auth-only.json, TD-TC-025309.step2.completion.json<br>TC-025325 → TD-TC-025325.step1.auth-only.json, TD-TC-025325.step2.cancellation.json<br>TC-025327 → TD-TC-025327.step1.auth-only.json, TD-TC-025327.step2.completion.json<br>TC-025342 → TD-TC-025342.step1.auth-only.json, TD-TC-025342.step2.cancellation.json<br>TC-025344 → TD-TC-025344.step1.auth-only.json, TD-TC-025344.step2.completion.json<br>TC-025425 → TD-TC-025425.json<br>TC-025426 → TD-TC-025426.json

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`C-07`

</td>
<td align="left" valign="top">

**The 'different terminal' is an environment value, not a test-data defect.**<br><br>The second terminal of a different-terminal test is generated; the recorded BA/dev decision classes it as an environment value assigned by BUYPASS. Where Segment 100 is deliberately omitted there is no terminal at all.<br><br>**Conclusion:** A second terminal assigned and set up by BUYPASS for execution<br><br>
**Recorded reviews:** `a83d954e`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 7](<COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#d7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025052** (BR31_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-025052.step1.purchase.json`, `TD-TC-025052.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 -> TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1 JX41894821001)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened TD-TC-025052.step1.purchase.json, TD-TC-025052.step2.reversal.json and their sidecars. The different-terminal step deliberately uses a second generated Terminal Identifier (JX41894821002); the recorded BA/dev decision for C-07 classes this generated terminal as an environment value that BUYPASS assigns at execution, not a test-data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** A second terminal assigned and set up by BUYPASS for execution

</td>
</tr>
</tbody>
</table>
