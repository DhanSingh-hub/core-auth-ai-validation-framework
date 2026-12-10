# Run Set 27-11-2026: Defect Sheet (BR26 NYCE Debit, ATL105 2026-4)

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

[`65_BR_dump_27_11\nyce_debit\test_cases\test_cases.jsonl`](<../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl>) (412 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

[`65_BR_dump_27_11\nyce_debit\test_data`](<../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data>) (714 files)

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

`atl105-full-generated-f5ecd1d761` (business requirement **BR26**, Debit card family; generator run `20261127T140204857886Z`, state `CANDIDATE`, dimension mapping `candidate`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

[NYCE_Debit_Defect_Demo_Sheet.md](<NYCE_Debit_Defect_Demo_Sheet.md>) (technical sheet) · [NYCE_Debit_Defect_Sheet_Easy_Read.md](<NYCE_Debit_Defect_Sheet_Easy_Read.md>) (easy-read sheet)

</td>
</tr>
<tr>
<td align="left" valign="top">

Validation

</td>
<td align="left" valign="top">

`atl105_kb.py validate-run`, run key `nyce_debit:main:20261130-171355-743b39`: FAIL 411 · REVIEW 1; AI review: 18 recorded results (COMPLIANT 5 · NEEDS_SME 5 · REJECTED 5 · CONFIRMED 3); `finalize` citation problems: 0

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

8-17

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

18-22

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

**Coverage of the main report:** every section of [NYCE_Debit_Defect_Demo_Sheet.md](<NYCE_Debit_Defect_Demo_Sheet.md>) and every card of [NYCE_Debit_Defect_Sheet_Easy_Read.md](<NYCE_Debit_Defect_Sheet_Easy_Read.md>) has a row here.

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

§ Purpose and scope: readiness of the 412 TCs (242 `pending_sme`, 137 `needs_client_input`, 32 `requires_review`, 1 `ready`)

</td>
<td align="left" valign="top">

17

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

16

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 1: Other negative tests that break a second rule besides the one under test (`D-09`; 115 TCs)

</td>
<td align="left" valign="top">

2, 19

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

22

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 4: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready (`I-01`; 409 TCs)

</td>
<td align="left" valign="top">

13

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 5: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) (`D-11`; 296 TCs)

</td>
<td align="left" valign="top">

19-20

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 6: 'Different terminal' negative tests use a terminal BUYPASS does not know (`C-07`; 33 TCs)

</td>
<td align="left" valign="top">

21

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 7: EMV chip data is generated, not captured from a card or simulator (`I-04`; 167 TCs)

</td>
<td align="left" valign="top">

14

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 8: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (`I-12`; 411 TCs)

</td>
<td align="left" valign="top">

16

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 9: Other points to confirm (`S-05`; 23 TCs)

</td>
<td align="left" valign="top">

11

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 10: Totals Request device versions are generated placeholders (`I-05`; 48 TCs)

</td>
<td align="left" valign="top">

15

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 11: Totals: Authorization Only (AO) bucket after the flow (`S-02`; 6 TCs)

</td>
<td align="left" valign="top">

10

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 12: Expected Response Code not stated for a step, or several codes accepted (`C-04`; 146 TCs)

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

12

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 14: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (`Q-03`; 32 TCs)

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

No defect row: 1 × Information, 4 × Intended violation of a negative test (correct) in the sheet's examples; validator groups `INFO` 215 TC findings, `N-01` 74 TC findings (N-01 = intended violation of a negative test, INFO = information, V-01 = rule not applicable)

</td>
</tr>
<tr>
<td align="left" valign="top">

§ AI review (Copilot): 18 recorded results

</td>
<td align="left" valign="top">

COMPLIANT 5 (no defect; listed in the technical sheet); NEEDS_SME 5 (rows 8-12); REJECTED 5 (rows 19-22); CONFIRMED 3 (rows 1, 16)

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

Easy-read card 2: Prompt Code is not valid (Other negative tests that break a second rule besides the one under test) (`D-09`)

</td>
<td align="left" valign="top">

19

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 3: The card data is empty (Card Discretionary Block Data) (Other negative tests that break a second rule besides the one under test) (`D-09`)

</td>
<td align="left" valign="top">

2

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 4: Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

19

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 5: Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

20

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 6: Expected Response Code not stated for a step, or several codes accepted (`C-04`)

</td>
<td align="left" valign="top">

8

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 7: The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context) (`Q-03`)

</td>
<td align="left" valign="top">

3

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 8: The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context) (`Q-04`)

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

17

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

**18 TCs**<br>TC-023129 → TD-TC-023129.step1.auth-only.json, TD-TC-023129.step2.completion.json, TD-TC-023129.step3.totals.json<br>TC-023130 → TD-TC-023130.step1.auth-only.json, TD-TC-023130.step2.totals.json<br>TC-023175 → TD-TC-023175.step1.auth-only.json, TD-TC-023175.step2.completion.json, TD-TC-023175.step3.totals.json<br>TC-023176 → TD-TC-023176.step1.auth-only.json, TD-TC-023176.step2.totals.json<br>TC-023211 → TD-TC-023211.step1.auth-only.json, TD-TC-023211.step2.completion.json, TD-TC-023211.step3.totals.json<br>TC-023212 → TD-TC-023212.step1.auth-only.json, TD-TC-023212.step2.totals.json<br>TC-023246 → TD-TC-023246.step1.auth-only.json, TD-TC-023246.step2.completion.json, TD-TC-023246.step3.totals.json<br>TC-023247 → TD-TC-023247.step1.auth-only.json, TD-TC-023247.step2.totals.json<br>TC-023281 → TD-TC-023281.step1.auth-only.json, TD-TC-023281.step2.completion.json, TD-TC-023281.step3.totals.json<br>TC-023282 → TD-TC-023282.step1.auth-only.json, TD-TC-023282.step2.totals.json<br>TC-023316 → TD-TC-023316.step1.auth-only.json, TD-TC-023316.step2.completion.json, TD-TC-023316.step3.totals.json<br>TC-023317 → TD-TC-023317.step1.auth-only.json, TD-TC-023317.step2.totals.json<br>TC-023330 → TD-TC-023330.step1.return.json, TD-TC-023330.step2.void-return.json, TD-TC-023330.step3.totals.json<br>TC-023339 → TD-TC-023339.step1.return.json, TD-TC-023339.step2.void-return.json, TD-TC-023339.step3.totals.json<br>TC-023348 → TD-TC-023348.step1.return.json, TD-TC-023348.step2.void-return.json, TD-TC-023348.step3.totals.json<br>TC-023356 → TD-TC-023356.step1.return.json, TD-TC-023356.step2.void-return.json, TD-TC-023356.step3.totals.json<br>TC-023364 → TD-TC-023364.step1.return.json, TD-TC-023364.step2.void-return.json, TD-TC-023364.step3.totals.json<br>TC-023372 → TD-TC-023372.step1.return.json, TD-TC-023372.step2.void-return.json, TD-TC-023372.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(The final totals do not add up the approved transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**The final totals do not add up the approved transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Why (AI review):** Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation.<br><br>**Review:** ❌ confirmed by the AI review on TC-023129 (result `032a2b7a`, high confidence); the other 17 listed TCs carry the same validator finding and were not reviewed one by one.<br><br>**Fix:** count 00001, amount 00001500, grand total 00001500 for this flow<br><br>**Specification check:**<br>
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
**Detailed report:** [easy-read card 1](<NYCE_Debit_Defect_Sheet_Easy_Read.md#p1>) · [technical sheet, Defect 2](<NYCE_Debit_Defect_Demo_Sheet.md#d2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023129** (BR26_TS7_TC34)<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-023129.step1.auth-only.json`, `TD-TC-023129.step2.completion.json`, `TD-TC-023129.step3.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-023129.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5562154629473681`**<br>• **Card Discretionary Block Data** = **`30032012292030289210`**<br>• **Encrypted PIN Block Data** = `ABE553…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-023129.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5562154629473681`**<br>• **Card Discretionary Block Data** = **`3003`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`VBK4DJ`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-023129.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Card Label** = **`DB  `**<br>• **Card Type Total Count** = **`00001`** ✅ (matches the expected value)<br>• **Card Type Total Amount** = **`00000000`** ❌<br>• **Grand Total** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-023129.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step3.totals.json#L5) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r2"></a>2

</td>
<td align="left" valign="top">

**1 TC**<br>TC-023447 → TD-TC-023447.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(A negative test also sends empty card data)<br>`D-09`

</td>
<td align="left" valign="top">

**A negative test also sends empty card data.**<br><br>**What the checker reports:** This balance inquiry must carry the data read from the card (entry mode 07 = contactless chip read), but Card Discretionary Block Data is empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here.<br><br>**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "If the Account Number is obtained from a Track 2 card reader, instead of being manually keyed, the Account Number and Card Discretionary Block Data should consist of all data read from the card between, but not including, the Start Sentinel and End Sentinel." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=59)<br><br>
**Detailed report:** [easy-read card 3](<NYCE_Debit_Defect_Sheet_Easy_Read.md#p3>) · [technical sheet, Defect 1](<NYCE_Debit_Defect_Demo_Sheet.md#d1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023447** (BR26_TS20_TC1)<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined"*<br>**Goal:** Account Number one byte over its documented maximum length (24)<br>**File:** `TD-TC-023447.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `109`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `E` + `011`<br>• **Account Number** = **`AAAAAAAAAAAAAAAAAAAAAAAAA`**<br>• **Card Discretionary Block Data** = **empty** ⚠️<br>• **Encrypted PIN Block Data** = `22FDA2…` (36 characters)<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What the checker reports.** This balance inquiry must carry the data read from the card (entry mode 07 = contactless chip read), but Card Discretionary Block Data is empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Check by hand:** step 1, [TD-TC-023447.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023447.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r3"></a>3

</td>
<td align="left" valign="top">

**31 TCs**<br>TC-023100, TC-023107, TC-023108, TC-023118, TC-023145, TC-023152<br>TC-023153, TC-023163, TC-023184, TC-023192, TC-023202, TC-023219<br>TC-023227, TC-023237, TC-023254, TC-023262, TC-023272, TC-023289<br>TC-023297, TC-023307, TC-023445<br>TC-023447 to TC-023450 (4 TCs)<br>TC-023452 to TC-023455 (4 TCs)<br>TC-023458, TC-023459<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 quote cited in the test case is not word for word on its page)<br>`Q-03`

</td>
<td align="left" valign="top">

**The ATL105 quote cited in the test case is not word for word on its page.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [easy-read card 7](<NYCE_Debit_Defect_Sheet_Easy_Read.md#p7>) · [technical sheet, Defect 14](<NYCE_Debit_Defect_Demo_Sheet.md#d14>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023100** (BR26_TS7_TC5)<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Authorization Only with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Authorization Only sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-023100.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5532340920045172`**<br>• **Card Discretionary Block Data** = **`31092011997473358510`**<br>• **Encrypted PIN Block Data** = `7D4740…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What the checker reports.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 103](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L103)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r4"></a>4

</td>
<td align="left" valign="top">

**1 TC**<br>TC-023460 → TD-TC-023460.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 rule exists, but the cited page does not state it)<br>`Q-04`

</td>
<td align="left" valign="top">

**The ATL105 rule exists, but the cited page does not state it.**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.77 (printed 9-13) does not say so.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203)<br><br>
**Detailed report:** [easy-read card 8](<NYCE_Debit_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023460** (BR26_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-023460.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5562862322277106`**<br>• **Card Discretionary Block Data** = **`27122010458764398010`**<br>• **Encrypted PIN Block Data** = `21E12B…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**What the checker reports.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 412](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L412)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r5"></a>5

</td>
<td align="left" valign="top">

**No TC exists** for these codes<br>Source: `nyce_debit\test_cases\coverage_report.json` →<br>• `dimension_codes.transaction_type.missing` = `4`, `5`<br>• `dimension_codes.card_type.missing` = `012`, `013`<br>• `dimension_codes.entry_mode.missing` = `86`, `95`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(spec values never tested)

</td>
<td align="left" valign="top">

**Transaction types `4`, `5` and card types `012`, `013` and POS entry modes `86`, `95` are expected but never used by a positive test case.**<br><br>The generator's own coverage report lists, per dimension, the codes it **expects** for this BR and the codes that appear **in a positive** test:<br>• **Transaction types** (Appendix G, compendium p.276): expects 6, positive tests use 4; missing: **`4`** = *Customer-activated Purchase/Capture Customer-activated purchase completion*; **`5`** = *Customer-activated Authorization Only Customer-activated authorization only (no draft capture)*<br>• **Card types** (Appendix E-2b, compendium p.274): expects 3, positive tests use 1; missing: **`012`** = *Debit saving Debit*; **`013`** = *Debit ACH Debit*<br>• **POS entry modes** (Appendix J, compendium p.280): expects 9, positive tests use 7; missing: **`86`** = *Dual interface contactless chip to contact chip*; **`95`** = *ICC read – CVV data unreliable*<br><br>**Effect:** if the host mishandles these values, no positive test of this BR would catch it.<br><br>**Fix:** add at least one happy-path TC per missing code, or record an SME decision that the code is out of scope for this BR.

</td>
<td align="left" valign="top">

**Reference test case:** **TC-022992** (BR26_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Why this one:** it is the BR's first happy path; a test for a missing code would be this message with only that code changed.<br>**File:** `TD-TC-022992.step1.purchase.json`, `TD-TC-022992.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-022992.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5561745866316011`**<br>• **Card Discretionary Block Data** = **`32082018711565783910`**<br>• **Encrypted PIN Block Data** = `4069A7…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`049`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-022992.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5561745866316011`**<br>• **Card Discretionary Block Data** = **`3208`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`1Z7VC2`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br><br>**What is missing.** no positive TC uses transaction types `4`, `5` (coverage report `in_a_positive` = `0`, `3`, `7`, `E`); no positive TC uses card types `012`, `013` (coverage report `in_a_positive` = `011`); no positive TC uses POS entry modes `86`, `95` (coverage report `in_a_positive` = `02`, `05`, `07`, `80`, `82`, `90`, `91`) ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r6"></a>6

</td>
<td align="left" valign="top">

**72 scenarios with no test cases** (no TD files exist)<br>• 24 × `@SUPERMARKET-ATTENDED`<br>• 24 × `@MAIL_ORDER-ATTENDED`<br>• 24 × `@UTILITIES-ATTENDED`<br>Source: `nyce_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`; `skips_by_reason`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(scenarios deferred / skipped)

</td>
<td align="left" valign="top">

**72 of the 132 planned scenarios (55%) produced no test cases.**<br><br>A **scenario** is a combination of card program, transaction, entry mode and merchant context. The generator planned **132** for this BR and built test cases for **60**.<br><br>**Why the others are missing:**<br>• **24 scenarios**: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **24 scenarios**: *"deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **24 scenarios**: *"deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br><br>**Effect:** whole merchant contexts are untested until the SME decides.<br><br>**Fix:** get the SME decision on the deferred contexts, then regenerate.

</td>
<td align="left" valign="top">

**Example scenario (no test data):** **`TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED`**<br><br>**Step 1: Is there a TC?** No. The coverage report lists it under `scenarios.without_test_cases`, so no `TD-TC-…json` file exists.<br><br>**Step 2: Why not?** The coverage report gives the reason: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*.<br><br>**Step 3: Action.** The SME decides on the context → the generator regenerates → TCs and TDs are created.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r7"></a>7

</td>
<td align="left" valign="top">

**All 412 TCs** (rules are only checked inside other tests)<br>Source: `nyce_debit\test_cases\coverage_report.json` → `rules`:<br>• `linked_request_rules` = **402**<br>• `tested_by_own_test_case` = **0**<br>• `referenced_on_happy_paths` = **402**<br>• `response_check_rules` = **14**

</td>
<td align="left" valign="top">

**Coverage gap**<br>(no dedicated test per spec rule)

</td>
<td align="left" valign="top">

**None of the 402 request rules has its own dedicated test case.**<br><br>The generator linked **402** spec rules to the request messages of this BR. `referenced_on_happy_paths` = 402: they are checked as side conditions inside happy-path tests, and `tested_by_own_test_case` = **0**. This BR has 116 negative / boundary TCs (`negative_share` = 0.282).<br><br>**Effect:** a happy path proves that a correct message is accepted; it does not prove that a wrong one is rejected.<br><br>**Fix:** treat the rule coverage as indirect only, and add focused negative TCs for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry), each breaking **one** rule.

</td>
<td align="left" valign="top">

**Example test case:** **TC-022992** (BR26_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**File:** `TD-TC-022992.step1.purchase.json`, `TD-TC-022992.step2.reversal.json`<br><br>**Step 1: What the TC carries.** **15 `rule_checks`**, for example:<br>• **`LEG-TXN-TYPE`**: Prompt Code positions 1-1 must be in `0` (*Appendix G Transaction Type of the leg (element 78 p.400-401)*); sent `0` ✅<br>• **`LEG-CARD-TYPE`**: Prompt Code positions 2-4 must be in `011` (*Appendix E card type (element 78 p.400-401)*); sent `011` ✅<br>• **`LEG-ENTRY-MODE`**: Table 005 positions 1-2 must be in `05` (*Appendix J PAN Entry Mode (Table 005 positions 1-2, p.638; follow-on 90 → 02)*); sent `05` ✅<br><br>**Step 2: What this proves.** Only that a **correct** value is accepted.<br><br>**Step 3: What is missing.** The coverage report counts `tested_by_own_test_case` = 0: no TC was built to break one of these rules on its own and expect the decline.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r8"></a>8

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-022992 → TD-TC-022992.step1.purchase.json, TD-TC-022992.step2.reversal.json (NEEDS_SME `31cbe82f`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (145):**<br>TC-023000 to TC-023002 (3 TCs)<br>TC-023004 to TC-023007 (4 TCs)<br>TC-023018 to TC-023020 (3 TCs)<br>TC-023022 to TC-023025 (4 TCs)<br>TC-023036 to TC-023038 (3 TCs)<br>TC-023040 to TC-023043 (4 TCs)<br>TC-023053 to TC-023055 (3 TCs)<br>TC-023057 to TC-023060 (4 TCs)<br>TC-023070 to TC-023072 (3 TCs)<br>TC-023074 to TC-023077 (4 TCs)<br>TC-023087 to TC-023089 (3 TCs)<br>TC-023091 to TC-023094 (4 TCs)<br>TC-023097, TC-023119, TC-023121, TC-023122, TC-023127, TC-023128<br>TC-023143, TC-023165, TC-023167, TC-023168, TC-023173, TC-023174<br>TC-023203, TC-023205, TC-023206, TC-023209, TC-023210, TC-023238<br>TC-023240, TC-023241, TC-023244, TC-023245, TC-023273, TC-023275<br>TC-023276, TC-023279, TC-023280, TC-023308, TC-023310, TC-023311<br>TC-023314, TC-023315<br>TC-023324 to TC-023332 (9 TCs)<br>TC-023334 to TC-023341 (8 TCs)<br>TC-023343 to TC-023349 (7 TCs)<br>TC-023351 to TC-023357 (7 TCs)<br>TC-023359 to TC-023365 (7 TCs)<br>TC-023367 to TC-023373 (7 TCs)<br>TC-023375 to TC-023377 (3 TCs)<br>TC-023379 to TC-023381 (3 TCs)<br>TC-023383, TC-023384, TC-023386, TC-023387, TC-023389, TC-023390<br>TC-023392, TC-023393, TC-023408, TC-023410, TC-023412, TC-023414<br>TC-023416, TC-023418<br>TC-023433 to TC-023438 (6 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`C-04`

</td>
<td align="left" valign="top">

**The test case accepts several response codes or leaves the expected code open.**<br><br>The definition accepts more than one Response Code (or none) for a step. Without a verified single code the test cannot fail for the right reason; the code must come from BUYPASS or a reference run.<br><br>**Action:** An operation-specific Response Code oracle<br><br>
**Recorded reviews:** `31cbe82f`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<NYCE_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 12](<NYCE_Debit_Defect_Demo_Sheet.md#d12>) · [easy-read card 6](<NYCE_Debit_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022992** (BR26_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-022992.step1.purchase.json`, `TD-TC-022992.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Expected Response Code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-022992.step1.purchase.json, TD-TC-022992.step2.reversal.json. ⚠️<br><br>**Step 4: Action.** An operation-specific Response Code oracle

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r9"></a>9

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-022999 → TD-TC-022999.json (NEEDS_SME `2e329bb7`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The Incremental Authorization transaction number is still a client / simulator value.**<br><br>Table 082 carries an awaited client value. A single original request with a provisional value cannot show that the number is unique per terminal or that it is repeated on every follow-on of the series.<br><br>**Action:** Unique TTN per open original IA; retained across its series<br><br>**Specification check:**<br>
**VARINFO-RULE-196** (compendium p.263) [AI review]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=263>)<br><br>
**Recorded reviews:** `2e329bb7`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<NYCE_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022999** (BR26_TS1_TC10)<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-022999.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 111 -> Table 082`<br><br>**Step 2: What the test data sends / setup.** `4256; awaiting_client_value` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-022999.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. ⚠️<br><br>**Step 4: Action.** Unique TTN per open original IA; retained across its series

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r10"></a>10

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-023129 → TD-TC-023129.step1.auth-only.json, TD-TC-023129.step2.completion.json, TD-TC-023129.step3.totals.json (NEEDS_SME `6e536c40`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (5):**<br>TC-023175 → TD-TC-023175.step1.auth-only.json, TD-TC-023175.step2.completion.json, TD-TC-023175.step3.totals.json<br>TC-023211 → TD-TC-023211.step1.auth-only.json, TD-TC-023211.step2.completion.json, TD-TC-023211.step3.totals.json<br>TC-023246 → TD-TC-023246.step1.auth-only.json, TD-TC-023246.step2.completion.json, TD-TC-023246.step3.totals.json<br>TC-023281 → TD-TC-023281.step1.auth-only.json, TD-TC-023281.step2.completion.json, TD-TC-023281.step3.totals.json<br>TC-023316 → TD-TC-023316.step1.auth-only.json, TD-TC-023316.step2.completion.json, TD-TC-023316.step3.totals.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-02`

</td>
<td align="left" valign="top">

**The AO bucket after an Authorization Only flow is not settled.**<br><br>The grand total excludes the AO category, but the rules read do not settle a separate AO bucket after the flow; the arithmetic finding of the same flow is reviewed separately.<br><br>**Action:** Clarify the AO bucket treatment after the flow<br><br>**Specification check:**<br>
**CODE-RULE-053** (compendium p.292) [AI review]: "Grand total excludes AO, SV1, SV3, SV4, HD" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=292>)<br><br>
**Recorded reviews:** `6e536c40`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<NYCE_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 11](<NYCE_Debit_Defect_Demo_Sheet.md#d11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023129** (BR26_TS7_TC34)<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-023129.step1.auth-only.json`, `TD-TC-023129.step2.completion.json`, `TD-TC-023129.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Segment 105 -> AO bucket`<br><br>**Step 2: What the test data sends / setup.** `DB  ` ⚠️<br><br>**Step 3: Conclusion.** Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-023129.step1.auth-only.json, TD-TC-023129.step2.completion.json, TD-TC-023129.step3.totals.json. ⚠️<br><br>**Step 4: Action.** Clarify the AO bucket treatment after the flow

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r11"></a>11

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-023129 → TD-TC-023129.step1.auth-only.json, TD-TC-023129.step2.completion.json, TD-TC-023129.step3.totals.json (NEEDS_SME `35f58be9`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (22):**<br>TC-023098 → TD-TC-023098.step1.auth-only.json, TD-TC-023098.step2.completion.json<br>TC-023116 → TD-TC-023116.step1.auth-only.json, TD-TC-023116.step2.completion.json<br>TC-023117 → TD-TC-023117.step1.auth-only.json, TD-TC-023117.step2.completion.json<br>TC-023120 → TD-TC-023120.step1.auth-only.json, TD-TC-023120.step2.completion.json<br>TC-023121 → TD-TC-023121.step1.auth-only.json, TD-TC-023121.step2.completion.json, TD-TC-023121.step3.reversal.json<br>TC-023122 → TD-TC-023122.step1.auth-only.json, TD-TC-023122.step2.completion.json, TD-TC-023122.step3.timeout-reversal.json<br>TC-023123 → TD-TC-023123.step1.auth-only.json, TD-TC-023123.step2.completion.json<br>TC-023124 → TD-TC-023124.step1.auth-only.json, TD-TC-023124.step2.completion.json<br>TC-023125 → TD-TC-023125.step1.auth-only.json, TD-TC-023125.step2.completion.json<br>TC-023126 → TD-TC-023126.step1.auth-only.json, TD-TC-023126.step2.completion.json<br>TC-023135 → TD-TC-023135.step1.auth-only.json, TD-TC-023135.step2.completion.json<br>TC-023161 → TD-TC-023161.step1.auth-only.json, TD-TC-023161.step2.completion.json<br>TC-023162 → TD-TC-023162.step1.auth-only.json, TD-TC-023162.step2.completion.json<br>TC-023166 → TD-TC-023166.step1.auth-only.json, TD-TC-023166.step2.completion.json<br>TC-023167 → TD-TC-023167.step1.auth-only.json, TD-TC-023167.step2.completion.json, TD-TC-023167.step3.reversal.json<br>TC-023168 → TD-TC-023168.step1.auth-only.json, TD-TC-023168.step2.completion.json, TD-TC-023168.step3.timeout-reversal.json<br>TC-023169 → TD-TC-023169.step1.auth-only.json, TD-TC-023169.step2.completion.json<br>TC-023170 → TD-TC-023170.step1.auth-only.json, TD-TC-023170.step2.completion.json<br>TC-023171 → TD-TC-023171.step1.auth-only.json, TD-TC-023171.step2.completion.json<br>TC-023172 → TD-TC-023172.step1.auth-only.json, TD-TC-023172.step2.completion.json<br>TC-023175 → TD-TC-023175.step1.auth-only.json, TD-TC-023175.step2.completion.json, TD-TC-023175.step3.totals.json<br>TC-023179 → TD-TC-023179.step1.auth-only.json, TD-TC-023179.step2.completion.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-05`

</td>
<td align="left" valign="top">

**Chip data on an EMV completion: the requirement is to be confirmed.**<br><br>The completion of an EMV authorization carries no chip-data segment; no compendium rule read decides this completion-specific requirement.<br><br>**Action:** BUYPASS-confirmed chip-data requirements for this EMV completion<br><br>
**Recorded reviews:** `35f58be9`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<NYCE_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 9](<NYCE_Debit_Defect_Demo_Sheet.md#d9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023129** (BR26_TS7_TC34)<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-023129.step1.auth-only.json`, `TD-TC-023129.step2.completion.json`, `TD-TC-023129.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Step 2 -> Segment 130`<br><br>**Step 2: What the test data sends / setup.** `(absent)` ⚠️<br><br>**Step 3: Conclusion.** Opened the original EMV request, the completion and their sidecars. The completion carries no chip-data segment; the worklist supplies no compendium basis that decides this completion-specific requirement. Files opened: TD-TC-023129.step1.auth-only.json, TD-TC-023129.step2.completion.json, TD-TC-023129.step3.totals.json. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed chip-data requirements for this EMV completion

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r12"></a>12

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-023331 → TD-TC-023331.step1.return.json, TD-TC-023331.step2.totals.json (NEEDS_SME `e48ea832`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (5):**<br>TC-023340 → TD-TC-023340.step1.return.json, TD-TC-023340.step2.totals.json<br>TC-023349 → TD-TC-023349.step1.return.json, TD-TC-023349.step2.totals.json<br>TC-023357 → TD-TC-023357.step1.return.json, TD-TC-023357.step2.totals.json<br>TC-023365 → TD-TC-023365.step1.return.json, TD-TC-023365.step2.totals.json<br>TC-023373 → TD-TC-023373.step1.return.json, TD-TC-023373.step2.totals.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-06`

</td>
<td align="left" valign="top">

**ATL105 does not define the sign of a negative totals amount after a return.**<br><br>A Merchandise Return reduces the dollar total; no signed representation of a negative amount is defined and the sidecars await the device totals.<br><br>**Action:** BUYPASS-confirmed encoding of a negative amount after the return<br><br>**Specification check:**<br>
**CODE-RULE-052** (compendium p.292) [AI review]: "Merchandise Return +count/−amount" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=292>)<br><br>
**Recorded reviews:** `e48ea832`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<NYCE_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 13](<NYCE_Debit_Defect_Demo_Sheet.md#d13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023331** (BR26_TS13_TC9)<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-023331.step1.return.json`, `TD-TC-023331.step2.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Segment 105 -> totals`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-023331.step1.return.json, TD-TC-023331.step2.totals.json. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed encoding of a negative amount after the return

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r13"></a>13

</td>
<td align="left" valign="top">

**409 TCs** (validator rule `TERMINAL_PLACEHOLDER`)<br>TC-022992 to TC-023009 (18 TCs)<br>TC-023011 to TC-023027 (17 TCs)<br>TC-023029 to TC-023044 (16 TCs)<br>TC-023046 to TC-023061 (16 TCs)<br>TC-023063 to TC-023078 (16 TCs)<br>TC-023080 to TC-023095 (16 TCs)<br>TC-023097 to TC-023137 (41 TCs)<br>TC-023139 to TC-023181 (43 TCs)<br>TC-023183, TC-023184<br>TC-023186 to TC-023190 (5 TCs)<br>TC-023192 to TC-023195 (4 TCs)<br>TC-023198 to TC-023212 (15 TCs)<br>TC-023214 to TC-023216 (3 TCs)<br>TC-023219<br>TC-023221 to TC-023225 (5 TCs)<br>TC-023227 to TC-023230 (4 TCs)<br>TC-023233 to TC-023247 (15 TCs)<br>TC-023249 to TC-023251 (3 TCs)<br>TC-023254<br>TC-023256 to TC-023260 (5 TCs)<br>TC-023262 to TC-023265 (4 TCs)<br>TC-023268 to TC-023282 (15 TCs)<br>TC-023284 to TC-023286 (3 TCs)<br>TC-023289<br>TC-023291 to TC-023295 (5 TCs)<br>TC-023297 to TC-023300 (4 TCs)<br>TC-023303 to TC-023317 (15 TCs)<br>TC-023319 to TC-023321 (3 TCs)<br>TC-023324 to TC-023332 (9 TCs)<br>TC-023334 to TC-023341 (8 TCs)<br>TC-023343 to TC-023349 (7 TCs)<br>TC-023351 to TC-023357 (7 TCs)<br>TC-023359 to TC-023365 (7 TCs)<br>TC-023367 to TC-023373 (7 TCs)<br>TC-023375 to TC-023377 (3 TCs)<br>TC-023379 to TC-023381 (3 TCs)<br>TC-023383, TC-023384, TC-023386, TC-023387, TC-023389, TC-023390<br>TC-023392, TC-023393<br>TC-023395 to TC-023420 (26 TCs)<br>TC-023422, TC-023423, TC-023425, TC-023427, TC-023429, TC-023431<br>TC-023433 to TC-023445 (13 TCs)<br>TC-023447 to TC-023450 (4 TCs)<br>TC-023454, TC-023455<br>TC-023458 to TC-023460 (3 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Terminal Identifier is a generated placeholder)<br>`I-01`

</td>
<td align="left" valign="top">

**The Terminal Identifier is a generated placeholder, yet the test cases are marked ready.**<br><br>**What the validator reports:**<br>• The Terminal Identifier is a placeholder: The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.<br><br>**BA explanation:** *"Every request uses a made-up terminal. BUYPASS only accepts terminals it has set up, so these tests cannot run until the real Terminal ID is supplied - and they should not be 'ready' until then."*<br><br>**Expected:** Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.<br><br>**How to check:** merchant_provenance = placeholder; flags MERCHANT_PLACEHOLDER.<br><br>**Action:**<br>• Client / BUYPASS supply the real Terminal Identifier of the merchant's terminal; every step uses it and the Segment 100 length is recalculated.<br>• A test case with a placeholder terminal has a status other than 'ready'.<br>• A regression check flags 'ready' test cases whose merchant is a placeholder.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "The Terminal Identifier must be assigned by and set up at BUYPASS." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code)." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br><br>
**Detailed report:** [technical sheet, Defect 4](<NYCE_Debit_Defect_Demo_Sheet.md#d4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022992** (BR26_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-022992.step1.purchase.json`, `TD-TC-022992.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-022992.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5561745866316011`**<br>• **Card Discretionary Block Data** = **`32082018711565783910`**<br>• **Encrypted PIN Block Data** = `4069A7…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`** ⚠️<br>• **Variable Information Data Segment (Segment 111)**, Length **`049`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-022992.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5561745866316011`**<br>• **Card Discretionary Block Data** = **`3208`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`1Z7VC2`**<br>• **Terminal Identifier** = **`JX41894821001`** ⚠️<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br><br>**What is awaited.** The Terminal Identifier is a placeholder ⚠️<br>• **Where** = `Standard Message Data Segment -> TerminalIdentifier (every step)`<br>• **Actual** = `JX41894821001` ⚠️<br>• **Expected** = Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location.<br><br>**Why:** The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r14"></a>14

</td>
<td align="left" valign="top">

**167 TCs** (validator rules: `EMV_CA_CHECKSUM_SAMPLE` 167, `EMV_PLACEHOLDER_CRYPTO` 167, `EMV_CONTACTLESS_TEMPLATE` 81)<br>TC-022992 to TC-023009 (18 TCs)<br>TC-023011 to TC-023027 (17 TCs)<br>TC-023097 to TC-023137 (41 TCs)<br>TC-023139 to TC-023141 (3 TCs)<br>TC-023143 to TC-023181 (39 TCs)<br>TC-023183<br>TC-023324 to TC-023332 (9 TCs)<br>TC-023334 to TC-023341 (8 TCs)<br>TC-023375 to TC-023377 (3 TCs)<br>TC-023379 to TC-023381 (3 TCs)<br>TC-023395, TC-023396, TC-023401, TC-023402<br>TC-023407 to TC-023410 (4 TCs)<br>TC-023419, TC-023420, TC-023422, TC-023423, TC-023433, TC-023434<br>TC-023439, TC-023440, TC-023445, TC-023447, TC-023448, TC-023450<br>TC-023453 to TC-023455 (3 TCs)<br>TC-023458, TC-023459<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(EMV chip data is generated, not from a card / simulator)<br>`I-04`

</td>
<td align="left" valign="top">

**EMV chip data is generated, not captured from a card or simulator.**<br><br>**What the validator reports:**<br>• The CA Public Key File Checksum is a sample value: The format is right (25 digits), but the value must be the checksum received in the device's last CA Public Key File Load; the test case marks it as a configured test-data value.<br>• Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders: ATL105 requires the exact values from the card-to-terminal interface; generated values cannot be authenticated by the issuer.<br>• Contactless chip data reuses the contact tag set: The contactless request carries the same tags as the contact requests and no contactless-specific tag (9F6E, 9F6D, 9F7C, 9F66). ATL105 Appendix R lists an example only, so this cannot be decided from the spec.<br><br>**BA explanation:** *"Cryptogram, counters and terminal results in the chip data are generated values. The issuer cannot validate them, so the test needs chip data from the client's test card or simulator."*<br><br>**Expected:** Confirm the checksum of the host's current CA Public Key file before execution. Produce the chip data with a card simulator / HSM before execution.<br><br>**How to check:** See the EMV finding text in the guide / sheet.<br><br>**Action:**<br>• Element 190 comes from the client's test card or simulator; the CA Public Key checksum comes from the current key load.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.470** (printed 13-137), Element 187 CA Public Key File Checksum (Chapter 13): "Once received, the checksum must be used for all subsequent EMV transaction requests from this device." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=470>)<br>
**ATL105 2026-3, PDF p.471** (printed 13-138), Element 190 EMV Chip Data (Chapter 13): "All data elements must contain the exact values that were present on the card to terminal interface." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=471>)<br>
**ATL105 2026-3, PDF p.690** (printed Appendix R-1), Appendix R. EMV Chip Data Example: "The below table does not contain complete list of tags." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=690>)<br><br>
**Detailed report:** [technical sheet, Defect 7](<NYCE_Debit_Defect_Demo_Sheet.md#d7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022992** (BR26_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-022992.step1.purchase.json`, `TD-TC-022992.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-022992.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5561745866316011`**<br>• **Card Discretionary Block Data** = **`32082018711565783910`**<br>• **Encrypted PIN Block Data** = `4069A7…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`049`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`** ⚠️<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-022992.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5561745866316011`**<br>• **Card Discretionary Block Data** = **`3208`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`1Z7VC2`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br><br>**What is awaited.** The CA Public Key File Checksum is a sample value ⚠️<br>• **Where** = `EMV Request Data Segment -> CAPublicKeyFileChecksum (every EMV request)`<br>• **Actual** = `2012091700000100000102171` ⚠️<br>• **Expected** = Confirm the checksum of the host's current CA Public Key file before execution.<br><br>**Why:** The format is right (25 digits), but the value must be the checksum received in the device's last CA Public Key File Load; the test case marks it as a configured test-data value.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r15"></a>15

</td>
<td align="left" valign="top">

**48 TCs** (validator rule `TOTALS_VERSION_PLACEHOLDER`)<br>TC-023007, TC-023008, TC-023025, TC-023026, TC-023043, TC-023044<br>TC-023060, TC-023061, TC-023077, TC-023078, TC-023094, TC-023095<br>TC-023128 to TC-023130 (3 TCs)<br>TC-023174 to TC-023176 (3 TCs)<br>TC-023210 to TC-023212 (3 TCs)<br>TC-023245 to TC-023247 (3 TCs)<br>TC-023280 to TC-023282 (3 TCs)<br>TC-023315 to TC-023317 (3 TCs)<br>TC-023330, TC-023331, TC-023339, TC-023340, TC-023348, TC-023349<br>TC-023356, TC-023357, TC-023364, TC-023365, TC-023372, TC-023373<br>TC-023376, TC-023380, TC-023384, TC-023387, TC-023390, TC-023393<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Totals Request device versions are generated placeholders)<br>`I-05`

</td>
<td align="left" valign="top">

**Totals Request device versions are generated placeholders.**<br><br>**What the validator reports:**<br>• The device version fields of the Totals Request are generated values: ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.<br><br>**Expected:** Use the versions of the certified device that runs the test.<br><br>**How to check:** Hardware/Software/Firmware Version hold random strings.<br><br>**Action:**<br>• Client to supply the versions of the certified device.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.379** (printed 13-46), Element 43 Hardware Version (Chapter 13): "Fixed length of four or eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=379>)<br>
**ATL105 2026-3, PDF p.407** (printed 13-74), Element 96 Software Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=407>)<br>
**ATL105 2026-3, PDF p.377** (printed 13-44), Element 39 Firmware Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=377>)<br><br>
**Detailed report:** [technical sheet, Defect 10](<NYCE_Debit_Defect_Demo_Sheet.md#d10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023007** (BR26_TS1_TC18)<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-023007.step1.purchase.json`, `TD-TC-023007.step2.reversal.json`, `TD-TC-023007.step3.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-023007.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5569722364067109`**<br>• **Card Discretionary Block Data** = **`27042018558718867610`**<br>• **Encrypted PIN Block Data** = `C94914…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-023007.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5569722364067109`**<br>• **Card Discretionary Block Data** = **`2704`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`FFBSCL`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-023007.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`084`** ⚠️<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br><br>**What is awaited.** The device version fields of the Totals Request are generated values ⚠️<br>• **Where** = `TD-TC-023007.step3.totals.json -> Totals Data Segment`<br>• **Actual** = `PYXDBP98, OXBIOMUS, CWLBAYZI` ⚠️<br>• **Expected** = Use the versions of the certified device that runs the test.<br><br>**Why:** ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r16"></a>16

</td>
<td align="left" valign="top">

**411 TCs** (validator rule `KB_DECLARED_STAND_IN`)<br>Reviewed by the AI: TC-022992 (CONFIRMED `3ae355fd`), TC-022994 (CONFIRMED `76e6703c`)<br>TC-022992 to TC-023009 (18 TCs)<br>TC-023011 to TC-023027 (17 TCs)<br>TC-023029 to TC-023044 (16 TCs)<br>TC-023046 to TC-023061 (16 TCs)<br>TC-023063 to TC-023078 (16 TCs)<br>TC-023080 to TC-023095 (16 TCs)<br>TC-023097 to TC-023137 (41 TCs)<br>TC-023139 to TC-023181 (43 TCs)<br>TC-023183, TC-023184<br>TC-023186 to TC-023190 (5 TCs)<br>TC-023192 to TC-023195 (4 TCs)<br>TC-023198 to TC-023212 (15 TCs)<br>TC-023214 to TC-023216 (3 TCs)<br>TC-023219<br>TC-023221 to TC-023225 (5 TCs)<br>TC-023227 to TC-023230 (4 TCs)<br>TC-023233 to TC-023247 (15 TCs)<br>TC-023249 to TC-023251 (3 TCs)<br>TC-023254<br>TC-023256 to TC-023260 (5 TCs)<br>TC-023262 to TC-023265 (4 TCs)<br>TC-023268 to TC-023282 (15 TCs)<br>TC-023284 to TC-023286 (3 TCs)<br>TC-023289<br>TC-023291 to TC-023295 (5 TCs)<br>TC-023297 to TC-023300 (4 TCs)<br>TC-023303 to TC-023317 (15 TCs)<br>TC-023319 to TC-023321 (3 TCs)<br>TC-023324 to TC-023332 (9 TCs)<br>TC-023334 to TC-023341 (8 TCs)<br>TC-023343 to TC-023349 (7 TCs)<br>TC-023351 to TC-023357 (7 TCs)<br>TC-023359 to TC-023365 (7 TCs)<br>TC-023367 to TC-023373 (7 TCs)<br>TC-023375 to TC-023377 (3 TCs)<br>TC-023379 to TC-023381 (3 TCs)<br>TC-023383, TC-023384, TC-023386, TC-023387, TC-023389, TC-023390<br>TC-023392, TC-023393<br>TC-023395 to TC-023420 (26 TCs)<br>TC-023422, TC-023423, TC-023425, TC-023427, TC-023429, TC-023431<br>TC-023433 to TC-023445 (13 TCs)<br>TC-023447 to TC-023450 (4 TCs)<br>TC-023452 to TC-023455 (4 TCs)<br>TC-023458 to TC-023460 (3 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value))<br>`I-12`

</td>
<td align="left" valign="top">

**Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value).**<br><br>**What the validator reports:**<br>• Declared stand-in (awaiting_client_value): Account Number: Declared stand-in: test_data_meta/TD-TC-022992.step1.purchase.meta.json lists AccountNumber = '5561745866316011' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5561745866316011'.<br><br>**Why it matters:** Declared stand-in: test_data_meta/TD-TC-022994.step1.purchase.meta.json lists AccountNumber = '5568384829235713' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5568384829235713'.<br><br>**Expected:** Client to supply the value; recalculate the segment length when it is filled in.<br><br>**How to check:** Open the step's test_data_meta/&lt;file&gt;.meta.json: valueSubstitutions lists the field with kind awaiting_client_value; the test case lists it in awaiting_inputs.<br><br>**Action:**<br>• Client to supply the value; recalculate the segment length when it is filled in.<br><br>**AI review:** **CONFIRMED** for TC-022992 (`3ae355fd`): Opened TD-TC-022992.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.; **CONFIRMED** for TC-022994 (`76e6703c`): Opened TD-TC-022994.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.<br><br>
**Detailed report:** [technical sheet, Defect 8](<NYCE_Debit_Defect_Demo_Sheet.md#d8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022992** (BR26_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-022992.step1.purchase.json`, `TD-TC-022992.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-022992.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5561745866316011`** ⚠️<br>• **Card Discretionary Block Data** = **`32082018711565783910`**<br>• **Encrypted PIN Block Data** = `4069A7…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`049`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-022992.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5561745866316011`**<br>• **Card Discretionary Block Data** = **`3208`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`1Z7VC2`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br><br>**What is awaited.** Declared stand-in (awaiting_client_value): Account Number ⚠️<br>• **Where** = `TD-TC-022992.step1.purchase.json -> Standard Message Data Segment -> AccountNumber`<br>• **Actual** = `5561745866316011` ⚠️<br>• **Expected** = Client to supply the value; recalculate the segment length when it is filled in.<br><br>**Why:** Declared stand-in: test_data_meta/TD-TC-022992.step1.purchase.meta.json lists AccountNumber = '5561745866316011' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5561745866316011'.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r17"></a>17

</td>
<td align="left" valign="top">

**All 412 TCs** by status (`status` field in `test_cases.jsonl`):<br>• **`pending_sme`**: **242**<br>• **`needs_client_input`**: **137**<br>• **`requires_review`**: **32**<br>• **`ready`**: **1** (TC-023451)<br><br>Scenario mapping (`requirements_scenarios\business_scenarios.json`): `unconfirmed` 88, `valid` 44; open SME questions: 18<br><br>Validator result: FAIL 411 · REVIEW 1

</td>
<td align="left" valign="top">

**Execution readiness blocker**

</td>
<td align="left" valign="top">

**Only 1 of 412 test cases is marked ready to run.**<br><br>The generator gives every TC a **status**:<br>• **`pending_sme`** (242): the TC's scenario is not confirmed (`scenario_status` = `unconfirmed` on 242 TCs, `requires_sme` = true on 242). The generator's mapping of this BR's dimension pairs waits for an SME answer: `open_pair_questions.json` lists **18** questions (`txn_category-entry_mode` 14, `program-entry_mode` 4).<br>• **`needs_client_input`** (137): waiting for client values (rows 13-16).<br>• **`requires_review`** (32): a reviewer must check the TC before it runs.<br>• **`ready`** (1): TC-023451.<br><br>**Client inputs named in the TCs** (`awaiting_inputs`, TCs that name them):<br>• Segment 100 Account Number - awaiting a client-supplied value: 410<br>• Segment 100 Card Discretionary Block Data - data read from the card (p.371) of the client's test card, together with its Account Number: 410<br>• Segment 100 Encrypted PIN Block Data - DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105): 408<br>• Terminal Identifier registered with BUYPASS (the merchant is a placeholder): 363<br>• Segment 123 SME decision: SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized' (MasterCard Token / DSRP / Visa TAVV), making Segment 123 re…: 61<br>• Segment 102 client capability: Is the merchant a fuel merchant?: 46<br><br>**SME notes in the TCs** (`conformance_notes`): *"EMV AID for NYCE DEBIT pending SME (SME-EMV-01)"* (168 TCs)<br><br>**Effect:** the run set is generated and validated, but almost none of it can be executed yet.<br><br>**Action:** the SME answers the open mapping questions (unblocks the `pending_sme` TCs), the client supplies the awaited values (rows 13-16), and the generator rechecks the blocked TCs.

</td>
<td align="left" valign="top">

**Test case:** **TC-023451** (BR26_TS2_TC1), the BR's only `ready` TC<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture required Standard Message Data Segment omitted → declined"*<br>**Goal:** required segment 100 Standard Message Data Segment omitted<br>**File:** `TD-TC-023451.json`, status `ready`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 3: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Why it is ready.**<br>• `status` = `ready` ✅ - the only status that can run as delivered<br>• Test type: `Single rule broken`, polarity `Negative`; `scenario_status` = `valid`<br>• `awaiting_inputs`: none - no client value to wait for ✅<br>• Contrast: the BR's first happy path TC-022992 is `needs_client_input`, awaiting *"Terminal Identifier of merchant M01 registered with the host (merchants.json terminal_id); JX41894821001 is a same-layout generated value"* ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r18"></a>18

</td>
<td align="left" valign="top">

**411 TCs** affected; **702 findings** (no test-data change for the rejected examples)<br>Validator rule → findings / TCs:<br>• `FIELD_78` (D-09/D-11) → 665 / 411<br>• `FIELD_105_13` (D-11) → 36 / 36<br>• `X_NEG_PREMISE` (C-02) → 1 / 1

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(rules written for MasterCard Credit)

</td>
<td align="left" valign="top">

**The validator applies MasterCard Credit rules to this debit BR, so these findings do not fit the card family under test.**<br><br>Validator result of this BR: FAIL 411 of 412 TCs (MasterCard Credit itself: FAIL 34 of 839). The rules concerned:<br>• **`FIELD_78`** expects Prompt Code card type 020 (Credit) on every request (row 19)<br>• **`FIELD_105_13`** expects the CC (MasterCard / Visa) bucket on every Totals Request (row 20)<br>• **`X_NEG_PREMISE`** checks the 'not supported' premise of negative tests against the credit card list (row 22)<br><br>**Review:** the AI review rejected the reviewed example of each rule (rows named above). The other findings of the same rules were not reviewed one by one; they stay listed in the easy-read sheet. This is a validator limitation, not proof that every listed request is correct.<br><br>**Action (framework owners):** make these rules network-aware before the next run. **Don't raise them as test-data defects** without checking the card family's own rules.

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** network-specific validation<br><br>**Step 1: Which rules?** The 3 validator rules in column 2. ⚠️<br><br>**Step 2: What was checked.** One reviewed example per rule, rejected with the evidence in its own row.<br><br>**Step 3: What is missing.** The other findings of those rules were not reviewed one by one.<br><br>**Step 4: Action.** Read the rows named in the description, then check the remaining TCs of a rule only if the rule is made network-aware.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r19"></a>19

</td>
<td align="left" valign="top">

**2 reviewed TCs**<br>TC-022994 → TD-TC-022994.step1.purchase.json, TD-TC-022994.step2.reversal.json (REJECTED `1ad1c10c`)<br>TC-022992 → TD-TC-022992.step1.purchase.json, TD-TC-022992.step2.reversal.json (REJECTED `511b6b5c`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (409):**<br>TC-022993<br>TC-022995 to TC-023009 (15 TCs)<br>TC-023011 to TC-023027 (17 TCs)<br>TC-023029 to TC-023044 (16 TCs)<br>TC-023046 to TC-023061 (16 TCs)<br>TC-023063 to TC-023078 (16 TCs)<br>TC-023080 to TC-023095 (16 TCs)<br>TC-023097 to TC-023137 (41 TCs)<br>TC-023139 to TC-023181 (43 TCs)<br>TC-023183, TC-023184<br>TC-023186 to TC-023190 (5 TCs)<br>TC-023192 to TC-023195 (4 TCs)<br>TC-023198 to TC-023212 (15 TCs)<br>TC-023214 to TC-023216 (3 TCs)<br>TC-023219<br>TC-023221 to TC-023225 (5 TCs)<br>TC-023227 to TC-023230 (4 TCs)<br>TC-023233 to TC-023247 (15 TCs)<br>TC-023249 to TC-023251 (3 TCs)<br>TC-023254<br>TC-023256 to TC-023260 (5 TCs)<br>TC-023262 to TC-023265 (4 TCs)<br>TC-023268 to TC-023282 (15 TCs)<br>TC-023284 to TC-023286 (3 TCs)<br>TC-023289<br>TC-023291 to TC-023295 (5 TCs)<br>TC-023297 to TC-023300 (4 TCs)<br>TC-023303 to TC-023317 (15 TCs)<br>TC-023319 to TC-023321 (3 TCs)<br>TC-023324 to TC-023332 (9 TCs)<br>TC-023334 to TC-023341 (8 TCs)<br>TC-023343 to TC-023349 (7 TCs)<br>TC-023351 to TC-023357 (7 TCs)<br>TC-023359 to TC-023365 (7 TCs)<br>TC-023367 to TC-023373 (7 TCs)<br>TC-023375 to TC-023377 (3 TCs)<br>TC-023379 to TC-023381 (3 TCs)<br>TC-023383, TC-023384, TC-023386, TC-023387, TC-023389, TC-023390<br>TC-023392, TC-023393<br>TC-023395 to TC-023420 (26 TCs)<br>TC-023422, TC-023423, TC-023425, TC-023427, TC-023429, TC-023431<br>TC-023433 to TC-023445 (13 TCs)<br>TC-023447 to TC-023450 (4 TCs)<br>TC-023452 to TC-023455 (4 TCs)<br>TC-023458 to TC-023460 (3 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-09`, `D-11`

</td>
<td align="left" valign="top">

**The card type belongs to this card family; 020 Credit is not required.**<br><br>The validator expects Prompt Code card type 020 (Credit) on every request; Appendix E-2b lists the sent card type in the network's own card family (debit, EBT, fleet, proprietary, stored value, check, loyalty).<br><br>**Conclusion:** An Appendix E-2b financial card type of the debit card family (011 is listed as '011 Debit checking Debit'); not 020 Credit<br><br>**Specification check:**<br>
**compendium p.274** [AI review]: "011 Debit checking Debit" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=274>)<br><br>
**Recorded reviews:** `1ad1c10c` · `511b6b5c`; **REJECTED** 2; confidence `high` 2<br>**Detailed report:** [technical sheet, AI review](<NYCE_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 1](<NYCE_Debit_Defect_Demo_Sheet.md#d1>) · [technical sheet, Defect 5](<NYCE_Debit_Defect_Demo_Sheet.md#d5>) · [easy-read card 2](<NYCE_Debit_Defect_Sheet_Easy_Read.md#p2>) · [easy-read card 4](<NYCE_Debit_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022994** (BR26_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-022994.step1.purchase.json`, `TD-TC-022994.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 100 -> PromptCode -> CardType`<br><br>**Step 2: What the test data sends / setup.** `0011 (card type 011)` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-022994.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a NYCE Debit test and Appendix E-2b lists 011 as a financial Prompt Code card type of the debit card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** An Appendix E-2b financial card type of the debit card family (011 is listed as '011 Debit checking Debit'); not 020 Credit

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r20"></a>20

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-023008 → TD-TC-023008.step1.purchase.json, TD-TC-023008.step2.totals.json (REJECTED `50a3f000`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (35):**<br>TC-023026, TC-023044, TC-023061, TC-023078, TC-023095, TC-023129<br>TC-023130, TC-023175, TC-023176, TC-023211, TC-023212, TC-023246<br>TC-023247, TC-023281, TC-023282, TC-023316, TC-023317, TC-023330<br>TC-023331, TC-023339, TC-023340, TC-023348, TC-023349, TC-023356<br>TC-023357, TC-023364, TC-023365, TC-023372, TC-023373, TC-023376<br>TC-023380, TC-023384, TC-023387, TC-023390, TC-023393<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-11`

</td>
<td align="left" valign="top">

**The totals card label matches this card family; the CC bucket does not apply.**<br><br>The validator expects the CC bucket of a MasterCard Credit card on every Totals Request; Section 9.2 lists the category that the reviewed label names (AO, TE, DS, DB, FL, PR, CK, EF).<br><br>**Conclusion:** 'DB' (Section 9.2 category of this flow), as sent<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.69** (printed 9-7) [AI review]: "DB Debit" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=69>)<br><br>
**Recorded reviews:** `50a3f000`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<NYCE_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 5](<NYCE_Debit_Defect_Demo_Sheet.md#d5>) · [easy-read card 5](<NYCE_Debit_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023008** (BR26_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-023008.step1.purchase.json`, `TD-TC-023008.step2.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 105 -> CardLabel`<br><br>**Step 2: What the test data sends / setup.** `'DB'` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-023008.step1.purchase.json, TD-TC-023008.step2.totals.json. The totals request (line 20) uses the 'DB' category and debit card transactions, which Section 9.2 groups under 'DB'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** 'DB' (Section 9.2 category of this flow), as sent

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r21"></a>21

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-023451 → TD-TC-023451.json (REJECTED `7c0cb073`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (32):**<br>TC-022995, TC-022998, TC-023013, TC-023016, TC-023031, TC-023034<br>TC-023048, TC-023051, TC-023065, TC-023068, TC-023082, TC-023085<br>TC-023115, TC-023117, TC-023160, TC-023162, TC-023199, TC-023201<br>TC-023234, TC-023236, TC-023269, TC-023271, TC-023304, TC-023306<br>TC-023327, TC-023336, TC-023345, TC-023353, TC-023361, TC-023369<br>TC-023452, TC-023453<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`C-07`

</td>
<td align="left" valign="top">

**The 'different terminal' is an environment value, not a test-data defect.**<br><br>The second terminal of a different-terminal test is generated; the recorded BA/dev decision classes it as an environment value assigned by BUYPASS. Where Segment 100 is deliberately omitted there is no terminal at all.<br><br>**Conclusion:** Do not infer a different generated terminal from an omitted segment<br><br>
**Recorded reviews:** `7c0cb073`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<NYCE_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 6](<NYCE_Debit_Defect_Demo_Sheet.md#d6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023451** (BR26_TS2_TC1)<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture required Standard Message Data Segment omitted → declined"*<br>**Goal:** required segment 100 Standard Message Data Segment omitted<br>**File:** `TD-TC-023451.json`, status `ready`<br><br>**Step 1: What the TC carries.** `Segment 100 -> TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `Segment 100 omitted; no TerminalIdentifier` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened TD-TC-023451.json. The negative objective (required segment 100 Standard Message Data Segment omitted) omits Segment 100; the finding's empty value comes from that design, not from an unregistered terminal. The recorded C-07 filter also treats the generated terminal as an environment value, not a test-data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** Do not infer a different generated terminal from an omitted segment

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r22"></a>22

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-023142 → TD-TC-023142.json (REJECTED `d73751f7`)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`C-02`

</td>
<td align="left" valign="top">

**The 'not supported' premise of the negative test is grounded for this card family.**<br><br>The validator checks the premise against the credit card list of Section 10.1.2; the card family's own list of supported transactions does not include the transaction under test.<br><br>**Conclusion:** Keep the negative test: Mail/Phone Reversal is not a supported debit card transaction<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.95** (printed 10-18) [AI review]: "The following point-of-sale transactions are supported for debit card processing:" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=95>)<br><br>
**Recorded reviews:** `d73751f7`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<NYCE_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 3](<NYCE_Debit_Defect_Demo_Sheet.md#d3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023142** (BR26_TS7_TC46)<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 NYCE Debit card (transaction not supported) → declined<br>**File:** `TD-TC-023142.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Test objective (negative premise)`<br><br>**Step 2: What the test data sends / setup.** `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 NYCE Debit card (transaction not supported) -> declined` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened TD-TC-023142.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of NYCE Debit: the debit card list of supported transactions does not include Mail/Phone Reversal, so the negative premise is grounded.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** Keep the negative test: Mail/Phone Reversal is not a supported debit card transaction

</td>
</tr>
</tbody>
</table>
