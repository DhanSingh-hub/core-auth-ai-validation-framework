# Run Set 27-11-2026: Defect Sheet (BR40 Maestro Direct Debit, ATL105 2026-4)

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

[`65_BR_dump_27_11\maestro_direct_debit\test_cases\test_cases.jsonl`](<../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl>) (424 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

[`65_BR_dump_27_11\maestro_direct_debit\test_data`](<../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data>) (730 files)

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

`atl105-full-generated-32bae153cf` (business requirement **BR40**, Debit card family; generator run `20261127T140204857886Z`, state `CANDIDATE`, dimension mapping `candidate`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

[Maestro_Direct_Debit_Defect_Demo_Sheet.md](<Maestro_Direct_Debit_Defect_Demo_Sheet.md>) (technical sheet) · [Maestro_Direct_Debit_Defect_Sheet_Easy_Read.md](<Maestro_Direct_Debit_Defect_Sheet_Easy_Read.md>) (easy-read sheet)

</td>
</tr>
<tr>
<td align="left" valign="top">

Validation

</td>
<td align="left" valign="top">

`atl105_kb.py validate-run`, run key `maestro_direct_debit:main:20261130-171117-6a045c`: BLOCKED 397 · FAIL 26 · REVIEW 1; AI review: 27 recorded results (NEEDS_SME 13 · COMPLIANT 7 · CONFIRMED 4 · REJECTED 3); `finalize` citation problems: 0

</td>
</tr>
</tbody>
</table>

**How to read the example test data:** a test-data file is the request message sent to BUYPASS. It is built from **segments** (numbered blocks such as **Segment 100** Standard Message, **Segment 111** Variable Information and **Segment 130** EMV chip data). **Segment 111** holds small **tables**. Each table has a **Table ID** (`VariableInformationIndicator`), a **Length** (`VariableInformationLength`) and the **Data** (`VariableInformation`). The test data of this BR uses **Segment 100** Standard Message, **Segment 105** Totals, **Segment 111** Variable Information, **Segment 130** EMV Request. The **Prompt Code** is the transaction type (Appendix G) plus the card type (Appendix E-2b); a **Totals Request** is **Segment 105** with one bucket per **Card Label**.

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

3-4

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

20-23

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

**Coverage of the main report:** every section of [Maestro_Direct_Debit_Defect_Demo_Sheet.md](<Maestro_Direct_Debit_Defect_Demo_Sheet.md>) and every card of [Maestro_Direct_Debit_Defect_Sheet_Easy_Read.md](<Maestro_Direct_Debit_Defect_Sheet_Easy_Read.md>) has a row here.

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

§ Purpose and scope: readiness of the 424 TCs (246 `pending_sme`, 142 `needs_client_input`, 35 `requires_review`, 1 `ready`)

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

§ Defect 1: Other negative tests that break a second rule besides the one under test (`D-09`; 1 TCs)

</td>
<td align="left" valign="top">

14

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 2: Totals Request does not match the transactions of the flow (`D-01`; 18 TCs)

</td>
<td align="left" valign="top">

1

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 3: Negative tests whose premise is not in ATL105 - the expected decline is not justified (`C-02`; 1 TCs)

</td>
<td align="left" valign="top">

23

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 4: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready (`I-01`; 421 TCs)

</td>
<td align="left" valign="top">

15

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 5: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) (`D-11`; 12 TCs)

</td>
<td align="left" valign="top">

2, 21

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 6: 'Different terminal' negative tests use a terminal BUYPASS does not know (`C-07`; 33 TCs)

</td>
<td align="left" valign="top">

22

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 7: EMV chip data is generated, not captured from a card or simulator (`I-04`; 175 TCs)

</td>
<td align="left" valign="top">

16

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 8: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (`I-12`; 423 TCs)

</td>
<td align="left" valign="top">

18

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 9: Other points to confirm (`S-05`; 24 TCs)

</td>
<td align="left" valign="top">

12

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 10: Totals Request device versions are generated placeholders (`I-05`; 48 TCs)

</td>
<td align="left" valign="top">

17

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 11: Totals: Authorization Only (AO) bucket after the flow (`S-02`; 6 TCs)

</td>
<td align="left" valign="top">

11

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 12: Expected Response Code not stated for a step, or several codes accepted (`C-04`; 149 TCs)

</td>
<td align="left" valign="top">

8

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 13: Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts (`S-06`; 6 TCs)

</td>
<td align="left" valign="top">

13

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 14: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (`Q-03`; 34 TCs)

</td>
<td align="left" valign="top">

3-4

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Not defects (shown so they are not raised again)

</td>
<td align="left" valign="top">

No defect row: 3 × Intended violation of a negative test (correct), 1 × Information in the sheet's examples; validator groups `INFO` 219 TC findings, `N-01` 74 TC findings (N-01 = intended violation of a negative test, INFO = information, V-01 = rule not applicable)

</td>
</tr>
<tr>
<td align="left" valign="top">

§ AI review (Copilot): 27 recorded results

</td>
<td align="left" valign="top">

NEEDS_SME 13 (rows 8-14); COMPLIANT 7 (no defect; listed in the technical sheet); CONFIRMED 4 (rows 1-2, 18); REJECTED 3 (rows 21-23)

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

Easy-read card 2: A Time-out Reversal is sent for a debit Completion (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

2

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 3: Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

21

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 4: Expected Response Code not stated for a step, or several codes accepted (`C-04`)

</td>
<td align="left" valign="top">

8

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 5: The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context) (`Q-03`)

</td>
<td align="left" valign="top">

3

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 6: The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context) (`Q-04`)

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

**18 TCs**<br>TC-028724 → TD-TC-028724.step1.auth-only.json, TD-TC-028724.step2.completion.json, TD-TC-028724.step3.totals.json<br>TC-028725 → TD-TC-028725.step1.auth-only.json, TD-TC-028725.step2.totals.json<br>TC-028772 → TD-TC-028772.step1.auth-only.json, TD-TC-028772.step2.completion.json, TD-TC-028772.step3.totals.json<br>TC-028773 → TD-TC-028773.step1.auth-only.json, TD-TC-028773.step2.totals.json<br>TC-028810 → TD-TC-028810.step1.auth-only.json, TD-TC-028810.step2.completion.json, TD-TC-028810.step3.totals.json<br>TC-028811 → TD-TC-028811.step1.auth-only.json, TD-TC-028811.step2.totals.json<br>TC-028847 → TD-TC-028847.step1.auth-only.json, TD-TC-028847.step2.completion.json, TD-TC-028847.step3.totals.json<br>TC-028848 → TD-TC-028848.step1.auth-only.json, TD-TC-028848.step2.totals.json<br>TC-028884 → TD-TC-028884.step1.auth-only.json, TD-TC-028884.step2.completion.json, TD-TC-028884.step3.totals.json<br>TC-028885 → TD-TC-028885.step1.auth-only.json, TD-TC-028885.step2.totals.json<br>TC-028921 → TD-TC-028921.step1.auth-only.json, TD-TC-028921.step2.completion.json, TD-TC-028921.step3.totals.json<br>TC-028922 → TD-TC-028922.step1.auth-only.json, TD-TC-028922.step2.totals.json<br>TC-028936 → TD-TC-028936.step1.return.json, TD-TC-028936.step2.void-return.json, TD-TC-028936.step3.totals.json<br>TC-028945 → TD-TC-028945.step1.return.json, TD-TC-028945.step2.void-return.json, TD-TC-028945.step3.totals.json<br>TC-028954 → TD-TC-028954.step1.return.json, TD-TC-028954.step2.void-return.json, TD-TC-028954.step3.totals.json<br>TC-028962 → TD-TC-028962.step1.return.json, TD-TC-028962.step2.void-return.json, TD-TC-028962.step3.totals.json<br>TC-028970 → TD-TC-028970.step1.return.json, TD-TC-028970.step2.void-return.json, TD-TC-028970.step3.totals.json<br>TC-028978 → TD-TC-028978.step1.return.json, TD-TC-028978.step2.void-return.json, TD-TC-028978.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(The final totals do not add up the approved transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**The final totals do not add up the approved transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Why (AI review):** Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation.<br><br>**Review:** ❌ confirmed by the AI review on TC-028724 (result `4d9c1d89`, high confidence); the other 17 listed TCs carry the same validator finding and were not reviewed one by one.<br><br>**Fix:** count 00001, amount 00001500, grand total 00001500 for this flow<br><br>**Specification check:**<br>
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
**Detailed report:** [easy-read card 1](<Maestro_Direct_Debit_Defect_Sheet_Easy_Read.md#p1>) · [technical sheet, Defect 2](<Maestro_Direct_Debit_Defect_Demo_Sheet.md#d2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028724** (BR40_TS7_TC38)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-028724.step1.auth-only.json`, `TD-TC-028724.step2.completion.json`, `TD-TC-028724.step3.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-028724.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5562934568132814`**<br>• **Card Discretionary Block Data** = **`28072016997821428810`**<br>• **Encrypted PIN Block Data** = `1A5A6E…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-028724.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5562934568132814`**<br>• **Card Discretionary Block Data** = **`2807`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`57GXJY`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-028724.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Card Label** = **`DB  `**<br>• **Card Type Total Count** = **`00001`** ✅ (matches the expected value)<br>• **Card Type Total Amount** = **`00000000`** ❌<br>• **Grand Total** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-028724.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step3.totals.json#L5) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r2"></a>2

</td>
<td align="left" valign="top">

**6 TCs**<br>TC-028717 → TD-TC-028717.step1.auth-only.json, TD-TC-028717.step2.completion.json, TD-TC-028717.step3.timeout-reversal.json<br>TC-028765 → TD-TC-028765.step1.auth-only.json, TD-TC-028765.step2.completion.json, TD-TC-028765.step3.timeout-reversal.json<br>TC-028805 → TD-TC-028805.step1.auth-only.json, TD-TC-028805.step2.completion.json, TD-TC-028805.step3.timeout-reversal.json<br>TC-028842 → TD-TC-028842.step1.auth-only.json, TD-TC-028842.step2.completion.json, TD-TC-028842.step3.timeout-reversal.json<br>TC-028879 → TD-TC-028879.step1.auth-only.json, TD-TC-028879.step2.completion.json, TD-TC-028879.step3.timeout-reversal.json<br>TC-028916 → TD-TC-028916.step1.auth-only.json, TD-TC-028916.step2.completion.json, TD-TC-028916.step3.timeout-reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(A Time-out Reversal is sent for a debit Completion, which ATL105 does not support)<br>`D-11`

</td>
<td align="left" valign="top">

**A Time-out Reversal is sent for a debit Completion, which ATL105 does not support.**<br><br>Step 3 reverses the debit Completion of step 2 with a Time-out Reversal, but ATL105 does not support a Time-out Reversal for a debit Completion transaction.<br><br>**Why (AI review):** Opened TD-TC-028717.step1.auth-only.json, TD-TC-028717.step2.completion.json, TD-TC-028717.step3.timeout-reversal.json and their sidecars: an Authorization Only, its debit Completion and then a Time-out Reversal of that Completion. The debit section of ATL105 states that this is not supported.<br><br>**Review:** ❌ confirmed by the AI review on TC-028717 (result `ad7b2f31`, high confidence); the other 5 listed TCs carry the same validator finding and were not reviewed one by one.<br><br>**Fix:** No Time-out Reversal of a debit Completion (reverse the Authorization Only, or change the flow)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.95** (printed 10-18), Section 10.2.2 Supported Transaction Types: "Note: Time-out Reversal for debit Completion transaction is not supported." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=95)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)<br>
**ATL105 2026-3, PDF p.95** [AI review]: "Time-out Reversal for debit Completion transaction is not supported." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=95)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=69)<br><br>
**Detailed report:** [easy-read card 2](<Maestro_Direct_Debit_Defect_Sheet_Easy_Read.md#p2>) · [technical sheet, Defect 5](<Maestro_Direct_Debit_Defect_Demo_Sheet.md#d5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028717** (BR40_TS7_TC31)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved"*<br>**Goal:** Valid flow: Authorization Only → Purchase/Capture → Time-out Reversal<br>**File:** `TD-TC-028717.step1.auth-only.json`, `TD-TC-028717.step2.completion.json`, `TD-TC-028717.step3.timeout-reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-028717.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5568554796103330`**<br>• **Card Discretionary Block Data** = **`28082015831288633010`**<br>• **Encrypted PIN Block Data** = `91DA1F…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-028717.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5568554796103330`**<br>• **Card Discretionary Block Data** = **`2808`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`WL3Y5B`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-028717.step3.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `Z` + `011` ❌<br>• **Account Number** = **`5568554796103330`**<br>• **Card Discretionary Block Data** = **`2808`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 3 reverses the debit Completion of step 2 with a Time-out Reversal, but ATL105 does not support a Time-out Reversal for a debit Completion transaction. ❌<br>• **Actual** = `Z (Time-out Reversal)` ❌<br>• **Expected** = Remove the Time-out Reversal of the debit Completion (or replace the test case); ask BUYPASS how an unanswered debit Completion is to be handled.<br><br>**Check by hand:** step 3, [TD-TC-028717.step3.timeout-reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step3.timeout-reversal.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r3"></a>3

</td>
<td align="left" valign="top">

**33 TCs**<br>TC-028693, TC-028700, TC-028701, TC-028707, TC-028712, TC-028740<br>TC-028747, TC-028748, TC-028754, TC-028759, TC-028781, TC-028789<br>TC-028800, TC-028818, TC-028826, TC-028837, TC-028855, TC-028863<br>TC-028874, TC-028892, TC-028900, TC-028911, TC-029051<br>TC-029053 to TC-029056 (4 TCs)<br>TC-029058 to TC-029061 (4 TCs)<br>TC-029064, TC-029065<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 quote cited in the test case is not word for word on its page)<br>`Q-03`

</td>
<td align="left" valign="top">

**The ATL105 quote cited in the test case is not word for word on its page.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [easy-read card 5](<Maestro_Direct_Debit_Defect_Sheet_Easy_Read.md#p5>) · [technical sheet, Defect 14](<Maestro_Direct_Debit_Defect_Demo_Sheet.md#d14>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028693** (BR40_TS7_TC7)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Authorization Only sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-028693.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5560853835394902`**<br>• **Card Discretionary Block Data** = **`27062016319344283910`**<br>• **Encrypted PIN Block Data** = `86C9F5…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What the checker reports.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 106](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L106)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r4"></a>4

</td>
<td align="left" valign="top">

**1 TC**<br>TC-029066 → TD-TC-029066.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 rule exists, but the cited page does not state it)<br>`Q-04`

</td>
<td align="left" valign="top">

**The ATL105 rule exists, but the cited page does not state it.**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.77 (printed 9-13) does not say so.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203)<br><br>
**Detailed report:** [easy-read card 6](<Maestro_Direct_Debit_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029066** (BR40_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-029066.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5533524508730037`**<br>• **Card Discretionary Block Data** = **`27022017619383747310`**<br>• **Encrypted PIN Block Data** = `2D5EB5…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**What the checker reports.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 424](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L424)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r5"></a>5

</td>
<td align="left" valign="top">

**No TC exists** for these codes<br>Source: `maestro_direct_debit\test_cases\coverage_report.json` →<br>• `dimension_codes.transaction_type.missing` = `4`, `5`<br>• `dimension_codes.card_type.missing` = `012`, `013`<br>• `dimension_codes.entry_mode.missing` = `86`, `95`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(spec values never tested)

</td>
<td align="left" valign="top">

**Transaction types `4`, `5` and card types `012`, `013` and POS entry modes `86`, `95` are expected but never used by a positive test case.**<br><br>The generator's own coverage report lists, per dimension, the codes it **expects** for this BR and the codes that appear **in a positive** test:<br>• **Transaction types** (Appendix G, compendium p.276): expects 6, positive tests use 4; missing: **`4`** = *Customer-activated Purchase/Capture Customer-activated purchase completion*; **`5`** = *Customer-activated Authorization Only Customer-activated authorization only (no draft capture)*<br>• **Card types** (Appendix E-2b, compendium p.274): expects 3, positive tests use 1; missing: **`012`** = *Debit saving Debit*; **`013`** = *Debit ACH Debit*<br>• **POS entry modes** (Appendix J, compendium p.280): expects 9, positive tests use 7; missing: **`86`** = *Dual interface contactless chip to contact chip*; **`95`** = *ICC read – CVV data unreliable*<br><br>**Effect:** if the host mishandles these values, no positive test of this BR would catch it.<br><br>**Fix:** add at least one happy-path TC per missing code, or record an SME decision that the code is out of scope for this BR.

</td>
<td align="left" valign="top">

**Reference test case:** **TC-028582** (BR40_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Transaction Link Identifier) → approved"*<br>**Why this one:** it is the BR's first happy path; a test for a missing code would be this message with only that code changed.<br>**File:** `TD-TC-028582.step1.purchase.json`, `TD-TC-028582.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-028582.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5560854323293366`**<br>• **Card Discretionary Block Data** = **`27112011643810565110`**<br>• **Encrypted PIN Block Data** = `6AF7F5…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`052`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0101000004`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`221Y`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-028582.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5560854323293366`**<br>• **Card Discretionary Block Data** = **`2711`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`M4VH09`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`054`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `072` **Transaction Link Identifier**: Length = **`022`**, Data = **`5GTJF7MQILJ4UAOJ3HYJ5E`**<br><br>**What is missing.** no positive TC uses transaction types `4`, `5` (coverage report `in_a_positive` = `0`, `3`, `7`, `E`); no positive TC uses card types `012`, `013` (coverage report `in_a_positive` = `011`); no positive TC uses POS entry modes `86`, `95` (coverage report `in_a_positive` = `02`, `05`, `07`, `80`, `82`, `90`, `91`) ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r6"></a>6

</td>
<td align="left" valign="top">

**72 scenarios with no test cases** (no TD files exist)<br>• 24 × `@SUPERMARKET-ATTENDED`<br>• 24 × `@MAIL_ORDER-ATTENDED`<br>• 24 × `@UTILITIES-ATTENDED`<br>Source: `maestro_direct_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`; `skips_by_reason`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(scenarios deferred / skipped)

</td>
<td align="left" valign="top">

**72 of the 132 planned scenarios (55%) produced no test cases.**<br><br>A **scenario** is a combination of card program, transaction, entry mode and merchant context. The generator planned **132** for this BR and built test cases for **60**.<br><br>**Why the others are missing:**<br>• **24 scenarios**: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **24 scenarios**: *"deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **24 scenarios**: *"deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br><br>**Effect:** whole merchant contexts are untested until the SME decides.<br><br>**Fix:** get the SME decision on the deferred contexts, then regenerate.

</td>
<td align="left" valign="top">

**Example scenario (no test data):** **`TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED`**<br><br>**Step 1: Is there a TC?** No. The coverage report lists it under `scenarios.without_test_cases`, so no `TD-TC-…json` file exists.<br><br>**Step 2: Why not?** The coverage report gives the reason: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*.<br><br>**Step 3: Action.** The SME decides on the context → the generator regenerates → TCs and TDs are created.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r7"></a>7

</td>
<td align="left" valign="top">

**All 424 TCs** (rules are only checked inside other tests)<br>Source: `maestro_direct_debit\test_cases\coverage_report.json` → `rules`:<br>• `linked_request_rules` = **404**<br>• `tested_by_own_test_case` = **0**<br>• `referenced_on_happy_paths` = **404**<br>• `response_check_rules` = **14**

</td>
<td align="left" valign="top">

**Coverage gap**<br>(no dedicated test per spec rule)

</td>
<td align="left" valign="top">

**None of the 404 request rules has its own dedicated test case.**<br><br>The generator linked **404** spec rules to the request messages of this BR. `referenced_on_happy_paths` = 404: they are checked as side conditions inside happy-path tests, and `tested_by_own_test_case` = **0**. This BR has 116 negative / boundary TCs (`negative_share` = 0.274).<br><br>**Effect:** a happy path proves that a correct message is accepted; it does not prove that a wrong one is rejected.<br><br>**Fix:** treat the rule coverage as indirect only, and add focused negative TCs for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry), each breaking **one** rule.

</td>
<td align="left" valign="top">

**Example test case:** **TC-028582** (BR40_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Transaction Link Identifier) → approved"*<br>**File:** `TD-TC-028582.step1.purchase.json`, `TD-TC-028582.step2.reversal.json`<br><br>**Step 1: What the TC carries.** **15 `rule_checks`**, for example:<br>• **`LEG-TXN-TYPE`**: Prompt Code positions 1-1 must be in `0` (*Appendix G Transaction Type of the leg (element 78 p.400-401)*); sent `0` ✅<br>• **`LEG-CARD-TYPE`**: Prompt Code positions 2-4 must be in `011` (*Appendix E card type (element 78 p.400-401)*); sent `011` ✅<br>• **`LEG-ENTRY-MODE`**: Table 005 positions 1-2 must be in `05` (*Appendix J PAN Entry Mode (Table 005 positions 1-2, p.638; follow-on 90 → 02)*); sent `05` ✅<br><br>**Step 2: What this proves.** Only that a **correct** value is accepted.<br><br>**Step 3: What is missing.** The coverage report counts `tested_by_own_test_case` = 0: no TC was built to break one of these rules on its own and expect the decline.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r8"></a>8

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-028717 → TD-TC-028717.step1.auth-only.json, TD-TC-028717.step2.completion.json, TD-TC-028717.step3.timeout-reversal.json (NEEDS_SME `06a68a26`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (148):**<br>TC-028582, TC-028583<br>TC-028591 to TC-028593 (3 TCs)<br>TC-028595 to TC-028598 (4 TCs)<br>TC-028609 to TC-028611 (3 TCs)<br>TC-028613 to TC-028616 (4 TCs)<br>TC-028627 to TC-028629 (3 TCs)<br>TC-028631 to TC-028634 (4 TCs)<br>TC-028644 to TC-028646 (3 TCs)<br>TC-028648 to TC-028651 (4 TCs)<br>TC-028661 to TC-028663 (3 TCs)<br>TC-028665 to TC-028668 (4 TCs)<br>TC-028678 to TC-028680 (3 TCs)<br>TC-028682 to TC-028685 (4 TCs)<br>TC-028688, TC-028690, TC-028714, TC-028716, TC-028722, TC-028723<br>TC-028738, TC-028762, TC-028764, TC-028765, TC-028770, TC-028771<br>TC-028802, TC-028804, TC-028805, TC-028808, TC-028809, TC-028839<br>TC-028841, TC-028842, TC-028845, TC-028846, TC-028876, TC-028878<br>TC-028879, TC-028882, TC-028883, TC-028913, TC-028915, TC-028916<br>TC-028919, TC-028920<br>TC-028929 to TC-028938 (10 TCs)<br>TC-028940 to TC-028947 (8 TCs)<br>TC-028949 to TC-028955 (7 TCs)<br>TC-028957 to TC-028963 (7 TCs)<br>TC-028965 to TC-028971 (7 TCs)<br>TC-028973 to TC-028979 (7 TCs)<br>TC-028981 to TC-028983 (3 TCs)<br>TC-028985 to TC-028987 (3 TCs)<br>TC-028989, TC-028990, TC-028992, TC-028993, TC-028995, TC-028996<br>TC-028998, TC-028999, TC-029014, TC-029016, TC-029018, TC-029020<br>TC-029022, TC-029024<br>TC-029039 to TC-029044 (6 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`C-04`

</td>
<td align="left" valign="top">

**The test case accepts several response codes or leaves the expected code open.**<br><br>The definition accepts more than one Response Code (or none) for a step. Without a verified single code the test cannot fail for the right reason; the code must come from BUYPASS or a reference run.<br><br>**Action:** An operation-specific Response Code oracle<br><br>
**Recorded reviews:** `06a68a26`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Maestro_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 12](<Maestro_Direct_Debit_Defect_Demo_Sheet.md#d12>) · [easy-read card 4](<Maestro_Direct_Debit_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028717** (BR40_TS7_TC31)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved"*<br>**Goal:** Valid flow: Authorization Only → Purchase/Capture → Time-out Reversal<br>**File:** `TD-TC-028717.step1.auth-only.json`, `TD-TC-028717.step2.completion.json`, `TD-TC-028717.step3.timeout-reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Expected Response Code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-028717.step1.auth-only.json, TD-TC-028717.step2.completion.json, TD-TC-028717.step3.timeout-reversal.json. ⚠️<br><br>**Step 4: Action.** An operation-specific Response Code oracle

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r9"></a>9

</td>
<td align="left" valign="top">

**1 reviewed TC** (7 results)<br>TC-028582 → TD-TC-028582.step1.purchase.json, TD-TC-028582.step2.reversal.json (NEEDS_SME `adc19c89`, NEEDS_SME `dac08d07`, NEEDS_SME `4f78d27d`, NEEDS_SME `201ef65a`, NEEDS_SME `6873a5d6`, NEEDS_SME `17502d36`, NEEDS_SME `ac3bbf22`)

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
**Recorded reviews:** `adc19c89` · `dac08d07` · `4f78d27d` · `201ef65a` · `6873a5d6` · `17502d36` · `ac3bbf22`; **NEEDS_SME** 7; confidence `medium` 7<br>**Detailed report:** [technical sheet, AI review](<Maestro_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028582** (BR40_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Transaction Link Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Transaction Link Identifier) → Purchase Reversal sending Table 072 Transaction Link Identifier<br>**File:** `TD-TC-028582.step1.purchase.json`, `TD-TC-028582.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Request I-049/18; response K-034`<br><br>**Step 2: What the test data sends / setup.** `I-049=221Y; gating sub-table 18 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-028582.step1.purchase.json, TD-TC-028582.step2.reversal.json and its sidecar. The request lacks Table 049 sub-table 18, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Check a returned Table 034 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r10"></a>10

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-028590 → TD-TC-028590.json (NEEDS_SME `ab3182b5`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The Incremental Authorization transaction number is still a client / simulator value.**<br><br>Table 082 carries an awaited client value. A single original request with a provisional value cannot show that the number is unique per terminal or that it is repeated on every follow-on of the series.<br><br>**Action:** Unique TTN per open original IA; retained across its series<br><br>**Specification check:**<br>
**VARINFO-RULE-196** (compendium p.263) [AI review]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=263>)<br><br>
**Recorded reviews:** `ab3182b5`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Maestro_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028590** (BR40_TS1_TC11)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-028590.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 111 -> Table 082`<br><br>**Step 2: What the test data sends / setup.** `9070; awaiting_client_value` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-028590.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. ⚠️<br><br>**Step 4: Action.** Unique TTN per open original IA; retained across its series

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r11"></a>11

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-028724 → TD-TC-028724.step1.auth-only.json, TD-TC-028724.step2.completion.json, TD-TC-028724.step3.totals.json (NEEDS_SME `3d0b6f7d`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (5):**<br>TC-028772 → TD-TC-028772.step1.auth-only.json, TD-TC-028772.step2.completion.json, TD-TC-028772.step3.totals.json<br>TC-028810 → TD-TC-028810.step1.auth-only.json, TD-TC-028810.step2.completion.json, TD-TC-028810.step3.totals.json<br>TC-028847 → TD-TC-028847.step1.auth-only.json, TD-TC-028847.step2.completion.json, TD-TC-028847.step3.totals.json<br>TC-028884 → TD-TC-028884.step1.auth-only.json, TD-TC-028884.step2.completion.json, TD-TC-028884.step3.totals.json<br>TC-028921 → TD-TC-028921.step1.auth-only.json, TD-TC-028921.step2.completion.json, TD-TC-028921.step3.totals.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-02`

</td>
<td align="left" valign="top">

**The AO bucket after an Authorization Only flow is not settled.**<br><br>The grand total excludes the AO category, but the rules read do not settle a separate AO bucket after the flow; the arithmetic finding of the same flow is reviewed separately.<br><br>**Action:** Clarify the AO bucket treatment after the flow<br><br>**Specification check:**<br>
**CODE-RULE-053** (compendium p.292) [AI review]: "Grand total excludes AO, SV1, SV3, SV4, HD" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=292>)<br><br>
**Recorded reviews:** `3d0b6f7d`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Maestro_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 11](<Maestro_Direct_Debit_Defect_Demo_Sheet.md#d11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028724** (BR40_TS7_TC38)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-028724.step1.auth-only.json`, `TD-TC-028724.step2.completion.json`, `TD-TC-028724.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Segment 105 -> AO bucket`<br><br>**Step 2: What the test data sends / setup.** `DB  ` ⚠️<br><br>**Step 3: Conclusion.** Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-028724.step1.auth-only.json, TD-TC-028724.step2.completion.json, TD-TC-028724.step3.totals.json. ⚠️<br><br>**Step 4: Action.** Clarify the AO bucket treatment after the flow

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r12"></a>12

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-028717 → TD-TC-028717.step1.auth-only.json, TD-TC-028717.step2.completion.json, TD-TC-028717.step3.timeout-reversal.json (NEEDS_SME `d6ef589c`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (23):**<br>TC-028689 → TD-TC-028689.step1.auth-only.json, TD-TC-028689.step2.completion.json<br>TC-028691 → TD-TC-028691.step1.auth-only.json, TD-TC-028691.step2.completion.json<br>TC-028710 → TD-TC-028710.step1.auth-only.json, TD-TC-028710.step2.completion.json<br>TC-028711 → TD-TC-028711.step1.auth-only.json, TD-TC-028711.step2.completion.json<br>TC-028715 → TD-TC-028715.step1.auth-only.json, TD-TC-028715.step2.completion.json<br>TC-028716 → TD-TC-028716.step1.auth-only.json, TD-TC-028716.step2.completion.json, TD-TC-028716.step3.reversal.json<br>TC-028718 → TD-TC-028718.step1.auth-only.json, TD-TC-028718.step2.completion.json<br>TC-028719 → TD-TC-028719.step1.auth-only.json, TD-TC-028719.step2.completion.json<br>TC-028720 → TD-TC-028720.step1.auth-only.json, TD-TC-028720.step2.completion.json<br>TC-028721 → TD-TC-028721.step1.auth-only.json, TD-TC-028721.step2.completion.json<br>TC-028724 → TD-TC-028724.step1.auth-only.json, TD-TC-028724.step2.completion.json, TD-TC-028724.step3.totals.json<br>TC-028730 → TD-TC-028730.step1.auth-only.json, TD-TC-028730.step2.completion.json<br>TC-028757 → TD-TC-028757.step1.auth-only.json, TD-TC-028757.step2.completion.json<br>TC-028758 → TD-TC-028758.step1.auth-only.json, TD-TC-028758.step2.completion.json<br>TC-028763 → TD-TC-028763.step1.auth-only.json, TD-TC-028763.step2.completion.json<br>TC-028764 → TD-TC-028764.step1.auth-only.json, TD-TC-028764.step2.completion.json, TD-TC-028764.step3.reversal.json<br>TC-028765 → TD-TC-028765.step1.auth-only.json, TD-TC-028765.step2.completion.json, TD-TC-028765.step3.timeout-reversal.json<br>TC-028766 → TD-TC-028766.step1.auth-only.json, TD-TC-028766.step2.completion.json<br>TC-028767 → TD-TC-028767.step1.auth-only.json, TD-TC-028767.step2.completion.json<br>TC-028768 → TD-TC-028768.step1.auth-only.json, TD-TC-028768.step2.completion.json<br>TC-028769 → TD-TC-028769.step1.auth-only.json, TD-TC-028769.step2.completion.json<br>TC-028772 → TD-TC-028772.step1.auth-only.json, TD-TC-028772.step2.completion.json, TD-TC-028772.step3.totals.json<br>TC-028776 → TD-TC-028776.step1.auth-only.json, TD-TC-028776.step2.completion.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-05`

</td>
<td align="left" valign="top">

**Chip data on an EMV completion: the requirement is to be confirmed.**<br><br>The completion of an EMV authorization carries no chip-data segment; no compendium rule read decides this completion-specific requirement.<br><br>**Action:** BUYPASS-confirmed chip-data requirements for this EMV completion<br><br>
**Recorded reviews:** `d6ef589c`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Maestro_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 9](<Maestro_Direct_Debit_Defect_Demo_Sheet.md#d9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028717** (BR40_TS7_TC31)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved"*<br>**Goal:** Valid flow: Authorization Only → Purchase/Capture → Time-out Reversal<br>**File:** `TD-TC-028717.step1.auth-only.json`, `TD-TC-028717.step2.completion.json`, `TD-TC-028717.step3.timeout-reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Step 2 -> Segment 130`<br><br>**Step 2: What the test data sends / setup.** `(absent)` ⚠️<br><br>**Step 3: Conclusion.** Opened the original EMV request, the completion and their sidecars. The completion carries no chip-data segment; the worklist supplies no compendium basis that decides this completion-specific requirement. Files opened: TD-TC-028717.step1.auth-only.json, TD-TC-028717.step2.completion.json, TD-TC-028717.step3.timeout-reversal.json. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed chip-data requirements for this EMV completion

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r13"></a>13

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-028937 → TD-TC-028937.step1.return.json, TD-TC-028937.step2.totals.json (NEEDS_SME `6041bd2e`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (5):**<br>TC-028946 → TD-TC-028946.step1.return.json, TD-TC-028946.step2.totals.json<br>TC-028955 → TD-TC-028955.step1.return.json, TD-TC-028955.step2.totals.json<br>TC-028963 → TD-TC-028963.step1.return.json, TD-TC-028963.step2.totals.json<br>TC-028971 → TD-TC-028971.step1.return.json, TD-TC-028971.step2.totals.json<br>TC-028979 → TD-TC-028979.step1.return.json, TD-TC-028979.step2.totals.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-06`

</td>
<td align="left" valign="top">

**ATL105 does not define the sign of a negative totals amount after a return.**<br><br>A Merchandise Return reduces the dollar total; no signed representation of a negative amount is defined and the sidecars await the device totals.<br><br>**Action:** BUYPASS-confirmed encoding of a negative amount after the return<br><br>**Specification check:**<br>
**CODE-RULE-052** (compendium p.292) [AI review]: "Merchandise Return +count/−amount" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=292>)<br><br>
**Recorded reviews:** `6041bd2e`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Maestro_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 13](<Maestro_Direct_Debit_Defect_Demo_Sheet.md#d13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028937** (BR40_TS13_TC10)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-028937.step1.return.json`, `TD-TC-028937.step2.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Segment 105 -> totals`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-028937.step1.return.json, TD-TC-028937.step2.totals.json. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed encoding of a negative amount after the return

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r14"></a>14

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-029053 → TD-TC-029053.json (NEEDS_SME `a8b4836e`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`D-09`

</td>
<td align="left" valign="top">

**A chip-read balance inquiry sends no card data in a negative test.**<br><br>The intended violation is the oversized Account Number; the empty card data is a second violation only if a chip-read request must carry it in Element 12, which the rules read do not state.<br><br>**Action:** BUYPASS-confirmed card data for a chip-read balance inquiry whose Account Number is deliberately oversized<br><br>
**Recorded reviews:** `a8b4836e`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Maestro_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 1](<Maestro_Direct_Debit_Defect_Demo_Sheet.md#d1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029053** (BR40_TS20_TC1)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined"*<br>**Goal:** Account Number one byte over its documented maximum length (24)<br>**File:** `TD-TC-029053.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 100 -> CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `(empty); Table 005=071` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-029053.json and its sidecar. The negative objective is 'Account Number one byte over its documented maximum length (24)'; the empty Card Discretionary Block Data would be a second violation only if a chip-read request must carry card data in Element 12, which the compendium rules read here do not state for chip reads, so no rule is invented. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed card data for a chip-read balance inquiry whose Account Number is deliberately oversized

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r15"></a>15

</td>
<td align="left" valign="top">

**421 TCs** (validator rule `TERMINAL_PLACEHOLDER`)<br>TC-028582 to TC-028600 (19 TCs)<br>TC-028602 to TC-028618 (17 TCs)<br>TC-028620 to TC-028635 (16 TCs)<br>TC-028637 to TC-028652 (16 TCs)<br>TC-028654 to TC-028669 (16 TCs)<br>TC-028671 to TC-028686 (16 TCs)<br>TC-028688 to TC-028732 (45 TCs)<br>TC-028734 to TC-028778 (45 TCs)<br>TC-028780, TC-028781<br>TC-028783 to TC-028787 (5 TCs)<br>TC-028789 to TC-028792 (4 TCs)<br>TC-028796 to TC-028811 (16 TCs)<br>TC-028813 to TC-028815 (3 TCs)<br>TC-028818<br>TC-028820 to TC-028824 (5 TCs)<br>TC-028826 to TC-028829 (4 TCs)<br>TC-028833 to TC-028848 (16 TCs)<br>TC-028850 to TC-028852 (3 TCs)<br>TC-028855<br>TC-028857 to TC-028861 (5 TCs)<br>TC-028863 to TC-028866 (4 TCs)<br>TC-028870 to TC-028885 (16 TCs)<br>TC-028887 to TC-028889 (3 TCs)<br>TC-028892<br>TC-028894 to TC-028898 (5 TCs)<br>TC-028900 to TC-028903 (4 TCs)<br>TC-028907 to TC-028922 (16 TCs)<br>TC-028924 to TC-028926 (3 TCs)<br>TC-028929 to TC-028938 (10 TCs)<br>TC-028940 to TC-028947 (8 TCs)<br>TC-028949 to TC-028955 (7 TCs)<br>TC-028957 to TC-028963 (7 TCs)<br>TC-028965 to TC-028971 (7 TCs)<br>TC-028973 to TC-028979 (7 TCs)<br>TC-028981 to TC-028983 (3 TCs)<br>TC-028985 to TC-028987 (3 TCs)<br>TC-028989, TC-028990, TC-028992, TC-028993, TC-028995, TC-028996<br>TC-028998, TC-028999<br>TC-029001 to TC-029026 (26 TCs)<br>TC-029028, TC-029029, TC-029031, TC-029033, TC-029035, TC-029037<br>TC-029039 to TC-029051 (13 TCs)<br>TC-029053 to TC-029056 (4 TCs)<br>TC-029060, TC-029061<br>TC-029064 to TC-029066 (3 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Terminal Identifier is a generated placeholder)<br>`I-01`

</td>
<td align="left" valign="top">

**The Terminal Identifier is a generated placeholder, yet the test cases are marked ready.**<br><br>**What the validator reports:**<br>• The Terminal Identifier is a placeholder: The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.<br><br>**BA explanation:** *"Every request uses a made-up terminal. BUYPASS only accepts terminals it has set up, so these tests cannot run until the real Terminal ID is supplied - and they should not be 'ready' until then."*<br><br>**Expected:** Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.<br><br>**How to check:** merchant_provenance = placeholder; flags MERCHANT_PLACEHOLDER.<br><br>**Action:**<br>• Client / BUYPASS supply the real Terminal Identifier of the merchant's terminal; every step uses it and the Segment 100 length is recalculated.<br>• A test case with a placeholder terminal has a status other than 'ready'.<br>• A regression check flags 'ready' test cases whose merchant is a placeholder.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "The Terminal Identifier must be assigned by and set up at BUYPASS." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code)." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br><br>
**Detailed report:** [technical sheet, Defect 4](<Maestro_Direct_Debit_Defect_Demo_Sheet.md#d4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028582** (BR40_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Transaction Link Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Transaction Link Identifier) → Purchase Reversal sending Table 072 Transaction Link Identifier<br>**File:** `TD-TC-028582.step1.purchase.json`, `TD-TC-028582.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-028582.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5560854323293366`**<br>• **Card Discretionary Block Data** = **`27112011643810565110`**<br>• **Encrypted PIN Block Data** = `6AF7F5…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`** ⚠️<br>• **Variable Information Data Segment (Segment 111)**, Length **`052`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0101000004`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`221Y`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-028582.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5560854323293366`**<br>• **Card Discretionary Block Data** = **`2711`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`M4VH09`**<br>• **Terminal Identifier** = **`JX41894821001`** ⚠️<br>• **Variable Information Data Segment (Segment 111)**, Length **`054`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `072` **Transaction Link Identifier**: Length = **`022`**, Data = **`5GTJF7MQILJ4UAOJ3HYJ5E`**<br><br>**What is awaited.** The Terminal Identifier is a placeholder ⚠️<br>• **Where** = `Standard Message Data Segment -> TerminalIdentifier (every step)`<br>• **Actual** = `JX41894821001` ⚠️<br>• **Expected** = Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location.<br><br>**Why:** The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r16"></a>16

</td>
<td align="left" valign="top">

**175 TCs** (validator rules: `EMV_CA_CHECKSUM_SAMPLE` 175, `EMV_PLACEHOLDER_CRYPTO` 175, `EMV_CONTACTLESS_TEMPLATE` 83)<br>TC-028582 to TC-028600 (19 TCs)<br>TC-028602 to TC-028618 (17 TCs)<br>TC-028688 to TC-028732 (45 TCs)<br>TC-028734 to TC-028736 (3 TCs)<br>TC-028738 to TC-028778 (41 TCs)<br>TC-028780<br>TC-028929 to TC-028938 (10 TCs)<br>TC-028940 to TC-028947 (8 TCs)<br>TC-028981 to TC-028983 (3 TCs)<br>TC-028985 to TC-028987 (3 TCs)<br>TC-029001, TC-029002, TC-029007, TC-029008<br>TC-029013 to TC-029016 (4 TCs)<br>TC-029025, TC-029026, TC-029028, TC-029029, TC-029039, TC-029040<br>TC-029045, TC-029046, TC-029051, TC-029053, TC-029054, TC-029056<br>TC-029059 to TC-029061 (3 TCs)<br>TC-029064, TC-029065<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(EMV chip data is generated, not from a card / simulator)<br>`I-04`

</td>
<td align="left" valign="top">

**EMV chip data is generated, not captured from a card or simulator.**<br><br>**What the validator reports:**<br>• The CA Public Key File Checksum is a sample value: The format is right (25 digits), but the value must be the checksum received in the device's last CA Public Key File Load; the test case marks it as a configured test-data value.<br>• Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders: ATL105 requires the exact values from the card-to-terminal interface; generated values cannot be authenticated by the issuer.<br>• Contactless chip data reuses the contact tag set: The contactless request carries the same tags as the contact requests and no contactless-specific tag (9F6E, 9F6D, 9F7C, 9F66). ATL105 Appendix R lists an example only, so this cannot be decided from the spec.<br><br>**BA explanation:** *"Cryptogram, counters and terminal results in the chip data are generated values. The issuer cannot validate them, so the test needs chip data from the client's test card or simulator."*<br><br>**Expected:** Confirm the checksum of the host's current CA Public Key file before execution. Produce the chip data with a card simulator / HSM before execution.<br><br>**How to check:** See the EMV finding text in the guide / sheet.<br><br>**Action:**<br>• Element 190 comes from the client's test card or simulator; the CA Public Key checksum comes from the current key load.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.470** (printed 13-137), Element 187 CA Public Key File Checksum (Chapter 13): "Once received, the checksum must be used for all subsequent EMV transaction requests from this device." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=470>)<br>
**ATL105 2026-3, PDF p.471** (printed 13-138), Element 190 EMV Chip Data (Chapter 13): "All data elements must contain the exact values that were present on the card to terminal interface." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=471>)<br>
**ATL105 2026-3, PDF p.690** (printed Appendix R-1), Appendix R. EMV Chip Data Example: "The below table does not contain complete list of tags." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=690>)<br><br>
**Detailed report:** [technical sheet, Defect 7](<Maestro_Direct_Debit_Defect_Demo_Sheet.md#d7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028582** (BR40_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Transaction Link Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Transaction Link Identifier) → Purchase Reversal sending Table 072 Transaction Link Identifier<br>**File:** `TD-TC-028582.step1.purchase.json`, `TD-TC-028582.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-028582.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5560854323293366`**<br>• **Card Discretionary Block Data** = **`27112011643810565110`**<br>• **Encrypted PIN Block Data** = `6AF7F5…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`052`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0101000004`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`221Y`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`** ⚠️<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-028582.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5560854323293366`**<br>• **Card Discretionary Block Data** = **`2711`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`M4VH09`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`054`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `072` **Transaction Link Identifier**: Length = **`022`**, Data = **`5GTJF7MQILJ4UAOJ3HYJ5E`**<br><br>**What is awaited.** The CA Public Key File Checksum is a sample value ⚠️<br>• **Where** = `EMV Request Data Segment -> CAPublicKeyFileChecksum (every EMV request)`<br>• **Actual** = `2012091700000100000102171` ⚠️<br>• **Expected** = Confirm the checksum of the host's current CA Public Key file before execution.<br><br>**Why:** The format is right (25 digits), but the value must be the checksum received in the device's last CA Public Key File Load; the test case marks it as a configured test-data value.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r17"></a>17

</td>
<td align="left" valign="top">

**48 TCs** (validator rule `TOTALS_VERSION_PLACEHOLDER`)<br>TC-028598, TC-028599, TC-028616, TC-028617, TC-028634, TC-028635<br>TC-028651, TC-028652, TC-028668, TC-028669, TC-028685, TC-028686<br>TC-028723 to TC-028725 (3 TCs)<br>TC-028771 to TC-028773 (3 TCs)<br>TC-028809 to TC-028811 (3 TCs)<br>TC-028846 to TC-028848 (3 TCs)<br>TC-028883 to TC-028885 (3 TCs)<br>TC-028920 to TC-028922 (3 TCs)<br>TC-028936, TC-028937, TC-028945, TC-028946, TC-028954, TC-028955<br>TC-028962, TC-028963, TC-028970, TC-028971, TC-028978, TC-028979<br>TC-028982, TC-028986, TC-028990, TC-028993, TC-028996, TC-028999<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Totals Request device versions are generated placeholders)<br>`I-05`

</td>
<td align="left" valign="top">

**Totals Request device versions are generated placeholders.**<br><br>**What the validator reports:**<br>• The device version fields of the Totals Request are generated values: ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.<br><br>**Expected:** Use the versions of the certified device that runs the test.<br><br>**How to check:** Hardware/Software/Firmware Version hold random strings.<br><br>**Action:**<br>• Client to supply the versions of the certified device.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.379** (printed 13-46), Element 43 Hardware Version (Chapter 13): "Fixed length of four or eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=379>)<br>
**ATL105 2026-3, PDF p.407** (printed 13-74), Element 96 Software Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=407>)<br>
**ATL105 2026-3, PDF p.377** (printed 13-44), Element 39 Firmware Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=377>)<br><br>
**Detailed report:** [technical sheet, Defect 10](<Maestro_Direct_Debit_Defect_Demo_Sheet.md#d10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028598** (BR40_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-028598.step1.purchase.json`, `TD-TC-028598.step2.reversal.json`, `TD-TC-028598.step3.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-028598.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5532633370197281`**<br>• **Card Discretionary Block Data** = **`27122014326214878910`**<br>• **Encrypted PIN Block Data** = `4D3E27…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-028598.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5532633370197281`**<br>• **Card Discretionary Block Data** = **`2712`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`6ZURUH`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-028598.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`084`** ⚠️<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br><br>**What is awaited.** The device version fields of the Totals Request are generated values ⚠️<br>• **Where** = `TD-TC-028598.step3.totals.json -> Totals Data Segment`<br>• **Actual** = `RP1DU03C, XDM562N3, E5I12Q2M` ⚠️<br>• **Expected** = Use the versions of the certified device that runs the test.<br><br>**Why:** ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r18"></a>18

</td>
<td align="left" valign="top">

**423 TCs** (validator rule `KB_DECLARED_STAND_IN`)<br>Reviewed by the AI: TC-028582 (CONFIRMED `13f3b314`), TC-028585 (CONFIRMED `5207bc23`)<br>TC-028582 to TC-028600 (19 TCs)<br>TC-028602 to TC-028618 (17 TCs)<br>TC-028620 to TC-028635 (16 TCs)<br>TC-028637 to TC-028652 (16 TCs)<br>TC-028654 to TC-028669 (16 TCs)<br>TC-028671 to TC-028686 (16 TCs)<br>TC-028688 to TC-028732 (45 TCs)<br>TC-028734 to TC-028778 (45 TCs)<br>TC-028780, TC-028781<br>TC-028783 to TC-028787 (5 TCs)<br>TC-028789 to TC-028792 (4 TCs)<br>TC-028796 to TC-028811 (16 TCs)<br>TC-028813 to TC-028815 (3 TCs)<br>TC-028818<br>TC-028820 to TC-028824 (5 TCs)<br>TC-028826 to TC-028829 (4 TCs)<br>TC-028833 to TC-028848 (16 TCs)<br>TC-028850 to TC-028852 (3 TCs)<br>TC-028855<br>TC-028857 to TC-028861 (5 TCs)<br>TC-028863 to TC-028866 (4 TCs)<br>TC-028870 to TC-028885 (16 TCs)<br>TC-028887 to TC-028889 (3 TCs)<br>TC-028892<br>TC-028894 to TC-028898 (5 TCs)<br>TC-028900 to TC-028903 (4 TCs)<br>TC-028907 to TC-028922 (16 TCs)<br>TC-028924 to TC-028926 (3 TCs)<br>TC-028929 to TC-028938 (10 TCs)<br>TC-028940 to TC-028947 (8 TCs)<br>TC-028949 to TC-028955 (7 TCs)<br>TC-028957 to TC-028963 (7 TCs)<br>TC-028965 to TC-028971 (7 TCs)<br>TC-028973 to TC-028979 (7 TCs)<br>TC-028981 to TC-028983 (3 TCs)<br>TC-028985 to TC-028987 (3 TCs)<br>TC-028989, TC-028990, TC-028992, TC-028993, TC-028995, TC-028996<br>TC-028998, TC-028999<br>TC-029001 to TC-029026 (26 TCs)<br>TC-029028, TC-029029, TC-029031, TC-029033, TC-029035, TC-029037<br>TC-029039 to TC-029051 (13 TCs)<br>TC-029053 to TC-029056 (4 TCs)<br>TC-029058 to TC-029061 (4 TCs)<br>TC-029064 to TC-029066 (3 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value))<br>`I-12`

</td>
<td align="left" valign="top">

**Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value).**<br><br>**What the validator reports:**<br>• Declared stand-in (awaiting_client_value): Account Number: Declared stand-in: test_data_meta/TD-TC-028582.step1.purchase.meta.json lists AccountNumber = '5560854323293366' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560854323293366'.<br><br>**Why it matters:** Declared stand-in: test_data_meta/TD-TC-029053.meta.json lists EncryptedPINBlockData = '05C5E4F09FC9F33BDF8FBDCEB76B65C52BFA' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '05C5E4F09FC9F33BDF8FBDCEB76B65C52BFA'.<br><br>**Expected:** Client to supply the value; recalculate the segment length when it is filled in.<br><br>**How to check:** Open the step's test_data_meta/&lt;file&gt;.meta.json: valueSubstitutions lists the field with kind awaiting_client_value; the test case lists it in awaiting_inputs.<br><br>**Action:**<br>• Client to supply the value; recalculate the segment length when it is filled in.<br><br>**AI review:** **CONFIRMED** for TC-028582 (`13f3b314`): Opened TD-TC-028582.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.; **CONFIRMED** for TC-028585 (`5207bc23`): Opened TD-TC-028585.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.<br><br>
**Detailed report:** [technical sheet, Defect 8](<Maestro_Direct_Debit_Defect_Demo_Sheet.md#d8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028582** (BR40_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Transaction Link Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Transaction Link Identifier) → Purchase Reversal sending Table 072 Transaction Link Identifier<br>**File:** `TD-TC-028582.step1.purchase.json`, `TD-TC-028582.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-028582.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5560854323293366`** ⚠️<br>• **Card Discretionary Block Data** = **`27112011643810565110`**<br>• **Encrypted PIN Block Data** = `6AF7F5…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`052`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0101000004`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`221Y`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-028582.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5560854323293366`**<br>• **Card Discretionary Block Data** = **`2711`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`M4VH09`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`054`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `072` **Transaction Link Identifier**: Length = **`022`**, Data = **`5GTJF7MQILJ4UAOJ3HYJ5E`**<br><br>**What is awaited.** Declared stand-in (awaiting_client_value): Account Number ⚠️<br>• **Where** = `TD-TC-028582.step1.purchase.json -> Standard Message Data Segment -> AccountNumber`<br>• **Actual** = `5560854323293366` ⚠️<br>• **Expected** = Client to supply the value; recalculate the segment length when it is filled in.<br><br>**Why:** Declared stand-in: test_data_meta/TD-TC-028582.step1.purchase.meta.json lists AccountNumber = '5560854323293366' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560854323293366'.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r19"></a>19

</td>
<td align="left" valign="top">

**All 424 TCs** by status (`status` field in `test_cases.jsonl`):<br>• **`pending_sme`**: **246**<br>• **`needs_client_input`**: **142**<br>• **`requires_review`**: **35**<br>• **`ready`**: **1** (TC-029057)<br><br>Scenario mapping (`requirements_scenarios\business_scenarios.json`): `unconfirmed` 88, `valid` 44; open SME questions: 18<br><br>Validator result: BLOCKED 397 · FAIL 26 · REVIEW 1

</td>
<td align="left" valign="top">

**Execution readiness blocker**

</td>
<td align="left" valign="top">

**Only 1 of 424 test cases is marked ready to run.**<br><br>The generator gives every TC a **status**:<br>• **`pending_sme`** (246): the TC's scenario is not confirmed (`scenario_status` = `unconfirmed` on 246 TCs, `requires_sme` = true on 246). The generator's mapping of this BR's dimension pairs waits for an SME answer: `open_pair_questions.json` lists **18** questions (`txn_category-entry_mode` 14, `program-entry_mode` 4).<br>• **`needs_client_input`** (142): waiting for client values (rows 15-18).<br>• **`requires_review`** (35): a reviewer must check the TC before it runs.<br>• **`ready`** (1): TC-029057.<br><br>**Client inputs named in the TCs** (`awaiting_inputs`, TCs that name them):<br>• Segment 100 Account Number - awaiting a client-supplied value: 422<br>• Segment 100 Card Discretionary Block Data - data read from the card (p.371) of the client's test card, together with its Account Number: 422<br>• Segment 100 Encrypted PIN Block Data - DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105): 420<br>• Terminal Identifier registered with BUYPASS (the merchant is a placeholder): 375<br>• Segment 123 SME decision: SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized' (MasterCard Token / DSRP / Visa TAVV), making Segment 123 re…: 62<br>• Segment 102 client capability: Is the merchant a fuel merchant?: 46<br><br>**Effect:** the run set is generated and validated, but almost none of it can be executed yet.<br><br>**Action:** the SME answers the open mapping questions (unblocks the `pending_sme` TCs), the client supplies the awaited values (rows 15-18), and the generator rechecks the blocked TCs.

</td>
<td align="left" valign="top">

**Test case:** **TC-029057** (BR40_TS2_TC1), the BR's only `ready` TC<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture required Standard Message Data Segment omitted → declined"*<br>**Goal:** required segment 100 Standard Message Data Segment omitted<br>**File:** `TD-TC-029057.json`, status `ready`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 3: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Why it is ready.**<br>• `status` = `ready` ✅ - the only status that can run as delivered<br>• Test type: `Single rule broken`, polarity `Negative`; `scenario_status` = `valid`<br>• `awaiting_inputs`: none - no client value to wait for ✅<br>• Contrast: the BR's first happy path TC-028582 is `needs_client_input`, awaiting *"Terminal Identifier of merchant M01 registered with the host (merchants.json terminal_id); JX41894821001 is a same-layout generated value"* ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r20"></a>20

</td>
<td align="left" valign="top">

**7 TCs** affected; **7 findings** (no test-data change for the rejected examples)<br>Validator rule → findings / TCs:<br>• `FIELD_105_13` (D-11) → 6 / 6<br>• `X_NEG_PREMISE` (C-02) → 1 / 1

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(rules written for MasterCard Credit)

</td>
<td align="left" valign="top">

**The validator applies MasterCard Credit rules to this debit BR, so these findings do not fit the card family under test.**<br><br>Validator result of this BR: FAIL 26 of 424 TCs (MasterCard Credit itself: FAIL 34 of 839). The rules concerned:<br>• **`FIELD_105_13`** expects the CC (MasterCard / Visa) bucket on every Totals Request (row 21)<br>• **`X_NEG_PREMISE`** checks the 'not supported' premise of negative tests against the credit card list (row 23)<br><br>**Review:** the AI review rejected the reviewed example of each rule (rows named above). The other findings of the same rules were not reviewed one by one; they stay listed in the easy-read sheet. This is a validator limitation, not proof that every listed request is correct.<br><br>**Action (framework owners):** make these rules network-aware before the next run. **Don't raise them as test-data defects** without checking the card family's own rules.

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** network-specific validation<br><br>**Step 1: Which rules?** The 2 validator rules in column 2. ⚠️<br><br>**Step 2: What was checked.** One reviewed example per rule, rejected with the evidence in its own row.<br><br>**Step 3: What is missing.** The other findings of those rules were not reviewed one by one.<br><br>**Step 4: Action.** Read the rows named in the description, then check the remaining TCs of a rule only if the rule is made network-aware.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r21"></a>21

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-028725 → TD-TC-028725.step1.auth-only.json, TD-TC-028725.step2.totals.json (REJECTED `b5fcfeee`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (5):**<br>TC-028773 → TD-TC-028773.step1.auth-only.json, TD-TC-028773.step2.totals.json<br>TC-028811 → TD-TC-028811.step1.auth-only.json, TD-TC-028811.step2.totals.json<br>TC-028848 → TD-TC-028848.step1.auth-only.json, TD-TC-028848.step2.totals.json<br>TC-028885 → TD-TC-028885.step1.auth-only.json, TD-TC-028885.step2.totals.json<br>TC-028922 → TD-TC-028922.step1.auth-only.json, TD-TC-028922.step2.totals.json

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-11`

</td>
<td align="left" valign="top">

**The totals card label matches this card family; the CC bucket does not apply.**<br><br>The validator expects the CC bucket of a MasterCard Credit card on every Totals Request; Section 9.2 lists the category that the reviewed label names (AO, TE, DS, DB, FL, PR, CK, EF).<br><br>**Conclusion:** 'AO' (Section 9.2 category of this flow), as sent<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.69** (printed 9-7) [AI review]: "AO Authorization only" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=69>)<br><br>
**Recorded reviews:** `b5fcfeee`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<Maestro_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 5](<Maestro_Direct_Debit_Defect_Demo_Sheet.md#d5>) · [easy-read card 3](<Maestro_Direct_Debit_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028725** (BR40_TS7_TC39)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only approved → Totals Request<br>**File:** `TD-TC-028725.step1.auth-only.json`, `TD-TC-028725.step2.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 105 -> CardLabel`<br><br>**Step 2: What the test data sends / setup.** `'AO'` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-028725.step1.auth-only.json, TD-TC-028725.step2.totals.json. The totals request (line 20) uses the 'AO' category and every financial step is an Authorization Only, which Section 9.2 groups under 'AO'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** 'AO' (Section 9.2 category of this flow), as sent

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r22"></a>22

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-029057 → TD-TC-029057.json (REJECTED `ccf32a8a`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (32):**<br>TC-028586, TC-028589, TC-028604, TC-028607, TC-028622, TC-028625<br>TC-028639, TC-028642, TC-028656, TC-028659, TC-028673, TC-028676<br>TC-028709, TC-028711, TC-028756, TC-028758, TC-028797, TC-028799<br>TC-028834, TC-028836, TC-028871, TC-028873, TC-028908, TC-028910<br>TC-028933, TC-028942, TC-028951, TC-028959, TC-028967, TC-028975<br>TC-029058, TC-029059<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`C-07`

</td>
<td align="left" valign="top">

**The 'different terminal' is an environment value, not a test-data defect.**<br><br>The second terminal of a different-terminal test is generated; the recorded BA/dev decision classes it as an environment value assigned by BUYPASS. Where Segment 100 is deliberately omitted there is no terminal at all.<br><br>**Conclusion:** Do not infer a different generated terminal from an omitted segment<br><br>
**Recorded reviews:** `ccf32a8a`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<Maestro_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 6](<Maestro_Direct_Debit_Defect_Demo_Sheet.md#d6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029057** (BR40_TS2_TC1)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture required Standard Message Data Segment omitted → declined"*<br>**Goal:** required segment 100 Standard Message Data Segment omitted<br>**File:** `TD-TC-029057.json`, status `ready`<br><br>**Step 1: What the TC carries.** `Segment 100 -> TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `Segment 100 omitted; no TerminalIdentifier` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened TD-TC-029057.json. The negative objective (required segment 100 Standard Message Data Segment omitted) omits Segment 100; the finding's empty value comes from that design, not from an unregistered terminal. The recorded C-07 filter also treats the generated terminal as an environment value, not a test-data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** Do not infer a different generated terminal from an omitted segment

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r23"></a>23

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-028737 → TD-TC-028737.json (REJECTED `ae676d7c`)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`C-02`

</td>
<td align="left" valign="top">

**The 'not supported' premise of the negative test is grounded for this card family.**<br><br>The validator checks the premise against the credit card list of Section 10.1.2; the card family's own list of supported transactions does not include the transaction under test.<br><br>**Conclusion:** Keep the negative test: Mail/Phone Reversal is not a supported debit card transaction<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.95** (printed 10-18) [AI review]: "The following point-of-sale transactions are supported for debit card processing:" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=95>)<br><br>
**Recorded reviews:** `ae676d7c`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<Maestro_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 3](<Maestro_Direct_Debit_Defect_Demo_Sheet.md#d3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028737** (BR40_TS7_TC50)<br>**Name:** *"BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Maestro Direct Debit card (transaction not supported) → declined<br>**File:** `TD-TC-028737.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Test objective (negative premise)`<br><br>**Step 2: What the test data sends / setup.** `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Maestro Direct Debit card (transaction not supported) -` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened TD-TC-028737.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of Maestro Direct Debit: the debit card list of supported transactions does not include Mail/Phone Reversal, so the negative premise is grounded.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** Keep the negative test: Mail/Phone Reversal is not a supported debit card transaction

</td>
</tr>
</tbody>
</table>
