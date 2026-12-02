# Run Set 27-11-2026: Defect Sheet (BR10 STAR Debit, ATL105 2026-4)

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

[`65_BR_dump_27_11\star_debit\test_cases\test_cases.jsonl`](<../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl>) (447 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

[`65_BR_dump_27_11\star_debit\test_data`](<../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data>) (767 files)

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

`atl105-full-generated-1f7559092f` (business requirement **BR10**, Debit card family; generator run `20261127T140204857886Z`, state `CANDIDATE`, dimension mapping `candidate`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

[STAR_Debit_Defect_Demo_Sheet.md](<STAR_Debit_Defect_Demo_Sheet.md>) (technical sheet) · [STAR_Debit_Defect_Sheet_Easy_Read.md](<STAR_Debit_Defect_Sheet_Easy_Read.md>) (easy-read sheet)

</td>
</tr>
<tr>
<td align="left" valign="top">

Validation

</td>
<td align="left" valign="top">

`atl105_kb.py validate-run`, run key `star_debit:main:20261130-171110-313cc6`: FAIL 446 · REVIEW 1; AI review: 20 recorded results (NEEDS_SME 8 · REJECTED 7 · CONFIRMED 4 · COMPLIANT 1); `finalize` citation problems: 0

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

4-5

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

9-20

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

21-26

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

**Coverage of the main report:** every section of [STAR_Debit_Defect_Demo_Sheet.md](<STAR_Debit_Defect_Demo_Sheet.md>) and every card of [STAR_Debit_Defect_Sheet_Easy_Read.md](<STAR_Debit_Defect_Sheet_Easy_Read.md>) has a row here.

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

§ Purpose and scope: readiness of the 447 TCs (240 `pending_sme`, 172 `needs_client_input`, 34 `requires_review`, 1 `ready`)

</td>
<td align="left" valign="top">

20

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

19

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 1: Other negative tests that break a second rule besides the one under test (`D-09`; 127 TCs)

</td>
<td align="left" valign="top">

2-3, 22, 24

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

26

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 4: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready (`I-01`; 444 TCs)

</td>
<td align="left" valign="top">

16

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 5: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) (`D-11`; 319 TCs)

</td>
<td align="left" valign="top">

22-24

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 6: 'Different terminal' negative tests use a terminal BUYPASS does not know (`C-07`; 35 TCs)

</td>
<td align="left" valign="top">

25

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 7: EMV chip data is generated, not captured from a card or simulator (`I-04`; 170 TCs)

</td>
<td align="left" valign="top">

17

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 8: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (`I-12`; 446 TCs)

</td>
<td align="left" valign="top">

19

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 9: Expiry format for stored credentials (entry mode 10) not stated (`S-01`; 36 TCs)

</td>
<td align="left" valign="top">

12

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 10: Other points to confirm (`S-05`; 23 TCs)

</td>
<td align="left" valign="top">

14

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 11: Totals Request device versions are generated placeholders (`I-05`; 50 TCs)

</td>
<td align="left" valign="top">

18

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 12: Totals: Authorization Only (AO) bucket after the flow (`S-02`; 6 TCs)

</td>
<td align="left" valign="top">

13

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 13: Expected Response Code not stated for a step, or several codes accepted (`C-04`; 153 TCs)

</td>
<td align="left" valign="top">

9

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 14: Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts (`S-06`; 6 TCs)

</td>
<td align="left" valign="top">

15

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 15: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (`Q-03`; 37 TCs)

</td>
<td align="left" valign="top">

4-5

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Not defects (shown so they are not raised again)

</td>
<td align="left" valign="top">

No defect row: 1 × Information, 3 × Intended violation of a negative test (correct) in the sheet's examples; validator groups `INFO` 231 TC findings, `N-01` 83 TC findings (N-01 = intended violation of a negative test, INFO = information, V-01 = rule not applicable)

</td>
</tr>
<tr>
<td align="left" valign="top">

§ AI review (Copilot): 20 recorded results

</td>
<td align="left" valign="top">

NEEDS_SME 8 (rows 9-15); REJECTED 7 (rows 22-26); CONFIRMED 4 (rows 1-2, 19); COMPLIANT 1 (no defect; listed in the technical sheet)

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

Easy-read card 3: Prompt Code is not valid (Other negative tests that break a second rule besides the one under test) (`D-09`)

</td>
<td align="left" valign="top">

22

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 4: The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test) (`D-09`)

</td>
<td align="left" valign="top">

24

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 5: The card data is empty (Account Number and Card Discretionary Block Data) (Other negative tests that break a second rule besides the one under test) (`D-09`)

</td>
<td align="left" valign="top">

3

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 6: Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

22

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 7: Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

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

Easy-read card 9: Expected Response Code not stated for a step, or several codes accepted (`C-04`)

</td>
<td align="left" valign="top">

9

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 10: The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context) (`Q-03`)

</td>
<td align="left" valign="top">

4

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 11: The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context) (`Q-04`)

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

20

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

**18 TCs**<br>TC-015850 → TD-TC-015850.step1.auth-only.json, TD-TC-015850.step2.completion.json, TD-TC-015850.step3.totals.json<br>TC-015851 → TD-TC-015851.step1.auth-only.json, TD-TC-015851.step2.totals.json<br>TC-015871 → TD-TC-015871.step1.auth-only.json, TD-TC-015871.step2.completion.json, TD-TC-015871.step3.totals.json<br>TC-015872 → TD-TC-015872.step1.auth-only.json, TD-TC-015872.step2.totals.json<br>TC-015889 → TD-TC-015889.step1.auth-only.json, TD-TC-015889.step2.completion.json, TD-TC-015889.step3.totals.json<br>TC-015890 → TD-TC-015890.step1.auth-only.json, TD-TC-015890.step2.totals.json<br>TC-015906 → TD-TC-015906.step1.auth-only.json, TD-TC-015906.step2.completion.json, TD-TC-015906.step3.totals.json<br>TC-015907 → TD-TC-015907.step1.auth-only.json, TD-TC-015907.step2.totals.json<br>TC-015923 → TD-TC-015923.step1.auth-only.json, TD-TC-015923.step2.completion.json, TD-TC-015923.step3.totals.json<br>TC-015924 → TD-TC-015924.step1.auth-only.json, TD-TC-015924.step2.totals.json<br>TC-015940 → TD-TC-015940.step1.auth-only.json, TD-TC-015940.step2.completion.json, TD-TC-015940.step3.totals.json<br>TC-015941 → TD-TC-015941.step1.auth-only.json, TD-TC-015941.step2.totals.json<br>TC-015950 → TD-TC-015950.step1.return.json, TD-TC-015950.step2.void-return.json, TD-TC-015950.step3.totals.json<br>TC-015960 → TD-TC-015960.step1.return.json, TD-TC-015960.step2.void-return.json, TD-TC-015960.step3.totals.json<br>TC-015969 → TD-TC-015969.step1.return.json, TD-TC-015969.step2.void-return.json, TD-TC-015969.step3.totals.json<br>TC-015977 → TD-TC-015977.step1.return.json, TD-TC-015977.step2.void-return.json, TD-TC-015977.step3.totals.json<br>TC-015985 → TD-TC-015985.step1.return.json, TD-TC-015985.step2.void-return.json, TD-TC-015985.step3.totals.json<br>TC-015993 → TD-TC-015993.step1.return.json, TD-TC-015993.step2.void-return.json, TD-TC-015993.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(The final totals do not add up the approved transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**The final totals do not add up the approved transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Why (AI review):** Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation.<br><br>**Review:** ❌ confirmed by the AI review on TC-015850 (result `a142e1b4`, high confidence); the other 17 listed TCs carry the same validator finding and were not reviewed one by one.<br><br>**Fix:** count 00001, amount 00001500, grand total 00001500 for this flow<br><br>**Specification check:**<br>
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
**Detailed report:** [easy-read card 2](<STAR_Debit_Defect_Sheet_Easy_Read.md#p2>) · [technical sheet, Defect 2](<STAR_Debit_Defect_Demo_Sheet.md#d2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015850** (BR10_TS8_TC19)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-015850.step1.auth-only.json`, `TD-TC-015850.step2.completion.json`, `TD-TC-015850.step3.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-015850.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5533718868105000`**<br>• **Card Discretionary Block Data** = **`29072010457911223210`**<br>• **Encrypted PIN Block Data** = `FB0F5B…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-015850.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5533718868105000`**<br>• **Card Discretionary Block Data** = **`2907`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`MR95Q3`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-015850.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Card Label** = **`DB  `**<br>• **Card Type Total Count** = **`00001`** ✅ (matches the expected value)<br>• **Card Type Total Amount** = **`00000000`** ❌<br>• **Grand Total** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-015850.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step3.totals.json#L5) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r2"></a>2

</td>
<td align="left" valign="top">

**4 TCs**<br>TC-016067 → TD-TC-016067.json<br>TC-016069 → TD-TC-016069.json<br>TC-016071 → TD-TC-016071.json<br>TC-016075 → TD-TC-016075.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(A negative test also leaves out Table 030, a second violation)<br>`D-09`

</td>
<td align="left" valign="top">

**A negative test also leaves out Table 030, a second violation.**<br><br>This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions.<br><br>**Why (AI review):** Opened TD-TC-016067.json and its sidecar. The step is a credential-on-file transaction (entry mode 10) and sends no Table 030; the negative objective ('Required field Sequence Number omitted') targets another rule, so the missing table is a second violation.<br><br>**Review:** ❌ confirmed by the AI review on TC-016067 (result `10f97c73`, high confidence); the other 3 listed TCs carry the same validator finding and were not reviewed one by one.<br><br>**Fix:** Table 030 (10 characters) for the certified terminal<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.561** (printed Appendix I-19), Appendix I. Variable Information Data Layouts - POS Condition Code (Table 030): "Required for all EMV transactions, all internet based transactions (Ex: Mobile Commerce, ecommerce and In App), and all Credential on File transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=561)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)<br>
**ATL105 2026-3, PDF p.561** (printed Appendix I-19): definition of Table 030 POS Condition Code (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=561)<br>
**VARINFO-RULE-044** (compendium p.258) [AI review]: "EMV, internet (mCommerce, eCommerce, In-App) or COF txn → Table 030 present, 10 chars" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=258)<br>
**VARINFO-RULE-044** (compendium p.258): "EMV, internet (mCommerce, eCommerce, In-App) or COF txn → Table 030 present, 10 chars pI-19" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=258)<br>
**Compendium p.232**: Table 030 POS Condition Code, the table in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=232)<br><br>
**Detailed report:** [easy-read card 1](<STAR_Debit_Defect_Sheet_Easy_Read.md#p1>) · [technical sheet, Defect 1](<STAR_Debit_Defect_Demo_Sheet.md#d1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016067** (BR10_TS6_TC1)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Sequence Number omitted → declined"*<br>**Goal:** Required field Sequence Number omitted<br>**File:** `TD-TC-016067.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `102`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5567516176026085`**<br>• **Card Discretionary Block Data** = **`1032`**<br>• **Encrypted PIN Block Data** = `171E2C…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ❌<br>• **Actual** = `tables sent: 005, 031` ❌<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-016067.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016067.json#L27) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r3"></a>3

</td>
<td align="left" valign="top">

**2 TCs**<br>TC-016069 → TD-TC-016069.json<br>TC-016070 → TD-TC-016070.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(A negative test also sends empty card data)<br>`D-09`

</td>
<td align="left" valign="top">

**A negative test also sends empty card data.**<br><br>**What the checker reports:** This purchase must carry the Account Number and the expiry as MMYY, but Account Number and Card Discretionary Block Data are empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here.<br><br>**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Fill in the Account Number and the expiry as MMYY from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357)<br>
**ATL105 2026-3, PDF p.365** (printed 13-32), Element 12 Card Discretionary Block Data (Chapter 13): "For a card whose number has been manually entered, the expiration date is in MMYY format" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365)<br>
**ATL105 2026-3, PDF p.365** (printed 13-32), Element 12 Card Discretionary Block Data (Chapter 13): "Note: For all authorizations, merchants must send a value even for expired cards." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365)<br>
**ATL105 2026-3, PDF p.356** (printed 13-23): definition of Element 2 Account Number (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=356)<br>
**Compendium p.56**: Element 2 Account Number, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=56)<br><br>
**Detailed report:** [easy-read card 5](<STAR_Debit_Defect_Sheet_Easy_Read.md#p5>) · [technical sheet, Defect 1](<STAR_Debit_Defect_Demo_Sheet.md#d1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016069** (BR10_TS6_TC2)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Account Number omitted → declined"*<br>**Goal:** Required field Account Number omitted<br>**File:** `TD-TC-016069.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.** ⚠️<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `011`<br>• **Encrypted PIN Block Data** = `FE5D3B…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What the checker reports.** This purchase must carry the Account Number and the expiry as MMYY, but Account Number and Card Discretionary Block Data are empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Fill in the Account Number and the expiry as MMYY from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Check by hand:** step 1, [TD-TC-016069.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016069.json#L14) → Standard Message Data Segment (Segment 100) → `AccountNumber, CardDiscretionaryBlockData`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r4"></a>4

</td>
<td align="left" valign="top">

**36 TCs**<br>TC-015576, TC-015583, TC-015584, TC-015595, TC-015619, TC-015626<br>TC-015627, TC-015638, TC-015656, TC-015664, TC-015675, TC-015691<br>TC-015699, TC-015710, TC-015726, TC-015734, TC-015745, TC-015761<br>TC-015769, TC-015780, TC-015798, TC-015806, TC-015817<br>TC-016067 to TC-016073 (7 TCs)<br>TC-016075 to TC-016080 (6 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 quote cited in the test case is not word for word on its page)<br>`Q-03`

</td>
<td align="left" valign="top">

**The ATL105 quote cited in the test case is not word for word on its page.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [easy-read card 10](<STAR_Debit_Defect_Sheet_Easy_Read.md#p10>) · [technical sheet, Defect 15](<STAR_Debit_Defect_Demo_Sheet.md#d15>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015576** (BR10_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-015576.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5563530815396084`**<br>• **Card Discretionary Block Data** = **`30112010694027480210`**<br>• **Encrypted PIN Block Data** = `250107…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What the checker reports.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 3](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L3)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r5"></a>5

</td>
<td align="left" valign="top">

**1 TC**<br>TC-016081 → TD-TC-016081.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 rule exists, but the cited page does not state it)<br>`Q-04`

</td>
<td align="left" valign="top">

**The ATL105 rule exists, but the cited page does not state it.**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.77 (printed 9-13) does not say so.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203)<br><br>
**Detailed report:** [easy-read card 11](<STAR_Debit_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016081** (BR10_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-016081.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5533115135442367`**<br>• **Card Discretionary Block Data** = **`32112010123822452910`**<br>• **Encrypted PIN Block Data** = `6D2449…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**What the checker reports.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 447](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L447)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r6"></a>6

</td>
<td align="left" valign="top">

**No TC exists** for these codes<br>Source: `star_debit\test_cases\coverage_report.json` →<br>• `dimension_codes.transaction_type.missing` = `4`, `5`<br>• `dimension_codes.card_type.missing` = `012`, `013`<br>• `dimension_codes.entry_mode.missing` = `86`, `95`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(spec values never tested)

</td>
<td align="left" valign="top">

**Transaction types `4`, `5` and card types `012`, `013` and POS entry modes `86`, `95` are expected but never used by a positive test case.**<br><br>The generator's own coverage report lists, per dimension, the codes it **expects** for this BR and the codes that appear **in a positive** test:<br>• **Transaction types** (Appendix G, compendium p.276): expects 6, positive tests use 4; missing: **`4`** = *Customer-activated Purchase/Capture Customer-activated purchase completion*; **`5`** = *Customer-activated Authorization Only Customer-activated authorization only (no draft capture)*<br>• **Card types** (Appendix E-2b, compendium p.274): expects 3, positive tests use 1; missing: **`012`** = *Debit saving Debit*; **`013`** = *Debit ACH Debit*<br>• **POS entry modes** (Appendix J, compendium p.280): expects 10, positive tests use 8; missing: **`86`** = *Dual interface contactless chip to contact chip*; **`95`** = *ICC read – CVV data unreliable*<br><br>**Effect:** if the host mishandles these values, no positive test of this BR would catch it.<br><br>**Fix:** add at least one happy-path TC per missing code, or record an SME decision that the code is out of scope for this BR.

</td>
<td align="left" valign="top">

**Reference test case:** **TC-015574** (BR10_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Why this one:** it is the BR's first happy path; a test for a missing code would be this message with only that code changed.<br>**File:** `TD-TC-015574.step1.purchase.json`, `TD-TC-015574.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-015574.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5532468240184361`**<br>• **Card Discretionary Block Data** = **`30092013410432271010`**<br>• **Encrypted PIN Block Data** = `BFEDCA…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`049`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-015574.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5532468240184361`**<br>• **Card Discretionary Block Data** = **`3009`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`S85BMN`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br><br>**What is missing.** no positive TC uses transaction types `4`, `5` (coverage report `in_a_positive` = `0`, `3`, `7`, `E`); no positive TC uses card types `012`, `013` (coverage report `in_a_positive` = `011`); no positive TC uses POS entry modes `86`, `95` (coverage report `in_a_positive` = `02`, `05`, `07`, `10`, `80`, `82`, `90`, `91`) ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r7"></a>7

</td>
<td align="left" valign="top">

**72 scenarios with no test cases** (no TD files exist)<br>• 24 × `@SUPERMARKET-ATTENDED`<br>• 24 × `@MAIL_ORDER-ATTENDED`<br>• 24 × `@UTILITIES-ATTENDED`<br>Source: `star_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`; `skips_by_reason`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(scenarios deferred / skipped)

</td>
<td align="left" valign="top">

**72 of the 133 planned scenarios (54%) produced no test cases.**<br><br>A **scenario** is a combination of card program, transaction, entry mode and merchant context. The generator planned **133** for this BR and built test cases for **61**.<br><br>**Why the others are missing:**<br>• **24 scenarios**: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **24 scenarios**: *"deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **24 scenarios**: *"deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br><br>**Effect:** whole merchant contexts are untested until the SME decides.<br><br>**Fix:** get the SME decision on the deferred contexts, then regenerate.

</td>
<td align="left" valign="top">

**Example scenario (no test data):** **`TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED`**<br><br>**Step 1: Is there a TC?** No. The coverage report lists it under `scenarios.without_test_cases`, so no `TD-TC-…json` file exists.<br><br>**Step 2: Why not?** The coverage report gives the reason: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*.<br><br>**Step 3: Action.** The SME decides on the context → the generator regenerates → TCs and TDs are created.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r8"></a>8

</td>
<td align="left" valign="top">

**All 447 TCs** (rules are only checked inside other tests)<br>Source: `star_debit\test_cases\coverage_report.json` → `rules`:<br>• `linked_request_rules` = **436**<br>• `tested_by_own_test_case` = **0**<br>• `referenced_on_happy_paths` = **436**<br>• `response_check_rules` = **15**

</td>
<td align="left" valign="top">

**Coverage gap**<br>(no dedicated test per spec rule)

</td>
<td align="left" valign="top">

**None of the 436 request rules has its own dedicated test case.**<br><br>The generator linked **436** spec rules to the request messages of this BR. `referenced_on_happy_paths` = 436: they are checked as side conditions inside happy-path tests, and `tested_by_own_test_case` = **0**. This BR has 128 negative / boundary TCs (`negative_share` = 0.286).<br><br>**Effect:** a happy path proves that a correct message is accepted; it does not prove that a wrong one is rejected.<br><br>**Fix:** treat the rule coverage as indirect only, and add focused negative TCs for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry), each breaking **one** rule.

</td>
<td align="left" valign="top">

**Example test case:** **TC-015574** (BR10_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**File:** `TD-TC-015574.step1.purchase.json`, `TD-TC-015574.step2.reversal.json`<br><br>**Step 1: What the TC carries.** **15 `rule_checks`**, for example:<br>• **`LEG-TXN-TYPE`**: Prompt Code positions 1-1 must be in `0` (*Appendix G Transaction Type of the leg (element 78 p.400-401)*); sent `0` ✅<br>• **`LEG-CARD-TYPE`**: Prompt Code positions 2-4 must be in `011` (*Appendix E card type (element 78 p.400-401)*); sent `011` ✅<br>• **`LEG-ENTRY-MODE`**: Table 005 positions 1-2 must be in `05` (*Appendix J PAN Entry Mode (Table 005 positions 1-2, p.638; follow-on 90 → 02)*); sent `05` ✅<br><br>**Step 2: What this proves.** Only that a **correct** value is accepted.<br><br>**Step 3: What is missing.** The coverage report counts `tested_by_own_test_case` = 0: no TC was built to break one of these rules on its own and expect the decline.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r9"></a>9

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-015574 → TD-TC-015574.step1.purchase.json, TD-TC-015574.step2.reversal.json (NEEDS_SME `05a20ece`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (152):**<br>TC-015597 to TC-015599 (3 TCs)<br>TC-015601 to TC-015604 (4 TCs)<br>TC-015617<br>TC-015641 to TC-015643 (3 TCs)<br>TC-015645 to TC-015648 (4 TCs)<br>TC-015677 to TC-015679 (3 TCs)<br>TC-015681 to TC-015684 (4 TCs)<br>TC-015712 to TC-015714 (3 TCs)<br>TC-015716 to TC-015719 (4 TCs)<br>TC-015747 to TC-015749 (3 TCs)<br>TC-015751 to TC-015754 (4 TCs)<br>TC-015782 to TC-015784 (3 TCs)<br>TC-015786 to TC-015789 (4 TCs)<br>TC-015819 to TC-015821 (3 TCs)<br>TC-015823 to TC-015826 (4 TCs)<br>TC-015833, TC-015840, TC-015842, TC-015843, TC-015848, TC-015849<br>TC-015861, TC-015863, TC-015864, TC-015869, TC-015870, TC-015881<br>TC-015883, TC-015884, TC-015887, TC-015888, TC-015898, TC-015900<br>TC-015901, TC-015904, TC-015905, TC-015915, TC-015917, TC-015918<br>TC-015921, TC-015922, TC-015932, TC-015934, TC-015935, TC-015938<br>TC-015939<br>TC-015944 to TC-015952 (9 TCs)<br>TC-015955 to TC-015962 (8 TCs)<br>TC-015964 to TC-015970 (7 TCs)<br>TC-015972 to TC-015978 (7 TCs)<br>TC-015980 to TC-015986 (7 TCs)<br>TC-015988 to TC-015994 (7 TCs)<br>TC-015996 to TC-015998 (3 TCs)<br>TC-016001 to TC-016003 (3 TCs)<br>TC-016005, TC-016006, TC-016008, TC-016009, TC-016011, TC-016012<br>TC-016014, TC-016015, TC-016030, TC-016033, TC-016036, TC-016038<br>TC-016040, TC-016042<br>TC-016055 to TC-016060 (6 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`C-04`

</td>
<td align="left" valign="top">

**The test case accepts several response codes or leaves the expected code open.**<br><br>The definition accepts more than one Response Code (or none) for a step. Without a verified single code the test cannot fail for the right reason; the code must come from BUYPASS or a reference run.<br><br>**Action:** An operation-specific Response Code oracle<br><br>
**Recorded reviews:** `05a20ece`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<STAR_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 13](<STAR_Debit_Defect_Demo_Sheet.md#d13>) · [easy-read card 9](<STAR_Debit_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015574** (BR10_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-015574.step1.purchase.json`, `TD-TC-015574.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Expected Response Code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-015574.step1.purchase.json, TD-TC-015574.step2.reversal.json. ⚠️<br><br>**Step 4: Action.** An operation-specific Response Code oracle

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r10"></a>10

</td>
<td align="left" valign="top">

**1 reviewed TC** (2 results)<br>TC-015761 → TD-TC-015761.json (NEEDS_SME `551deee1`, NEEDS_SME `130d49b5`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Response tables that depend on a request flag cannot be checked from the request alone.**<br><br>These v2026-5 rules describe tables the host returns (K-034, K-038, K-039, K-044, K-045, K-046, K-047) only when the request sets the matching Table 049 sub-table. The opened requests were checked for the flag, but no captured host response is delivered, so the returned table's presence, value and length cannot be certified from the test data.<br><br>**Action:** Check each returned table against its request flag once a captured host response is available<br><br>**Specification check:**<br>
**ADDINFO-RULE-058** (compendium p.265) [AI review]: "Table 039 returned only when request had I-049/26" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=265>)<br>
**ADDINFO-RULE-061** (compendium p.265) [AI review]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=265>)<br><br>
**Recorded reviews:** `551deee1` · `130d49b5`; **NEEDS_SME** 2; confidence `medium` 2<br>**Detailed report:** [technical sheet, AI review](<STAR_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015761** (BR10_TS6_TC5)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-015761.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Request I-049/26; response K-039`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; gating sub-table 26 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-015761.json and its sidecar. The request lacks Table 049 sub-table 26, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Check a returned Table 039 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r11"></a>11

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-015596 → TD-TC-015596.json (NEEDS_SME `28c87418`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The Incremental Authorization transaction number is still a client / simulator value.**<br><br>Table 082 carries an awaited client value. A single original request with a provisional value cannot show that the number is unique per terminal or that it is repeated on every follow-on of the series.<br><br>**Action:** Unique TTN per open original IA; retained across its series<br><br>**Specification check:**<br>
**VARINFO-RULE-196** (compendium p.263) [AI review]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=263>)<br><br>
**Recorded reviews:** `28c87418`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<STAR_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015596** (BR10_TS1_TC25)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-015596.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 111 -> Table 082`<br><br>**Step 2: What the test data sends / setup.** `9469; awaiting_client_value` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-015596.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. ⚠️<br><br>**Step 4: Action.** Unique TTN per open original IA; retained across its series

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r12"></a>12

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-015761 → TD-TC-015761.json (NEEDS_SME `1f760afa`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (35):**<br>TC-015763 to TC-015767 (5 TCs)<br>TC-015769 to TC-015772 (4 TCs)<br>TC-015775 to TC-015792 (18 TCs)<br>TC-015796, TC-015797, TC-015855, TC-015954, TC-016000, TC-016067<br>TC-016071, TC-016075<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-01`

</td>
<td align="left" valign="top">

**The expiry format for stored credentials (entry mode 10) is not stated in ATL105.**<br><br>The requests use stored-credential entry mode 10. The only expiry-format rule read (MMYY) is for manually keyed cards and cannot decide the stored-credential layout.<br><br>**Action:** Clarify the expiry format for stored credentials<br><br>**Specification check:**<br>
**ELEM-A-RULE-036** (compendium p.80) [AI review]: "Manually keyed card → expiration date MMYY in No. 12" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=80>)<br><br>
**Recorded reviews:** `1f760afa`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<STAR_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 9](<STAR_Debit_Defect_Demo_Sheet.md#d9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015761** (BR10_TS6_TC5)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-015761.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 100 -> CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0828` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-015761.json. The opened request uses stored-credential entry mode 10, not manual entry. The cited MMYY rule is conditional on manually keyed cards and cannot decide the stored-credential layout. ⚠️<br><br>**Step 4: Action.** Clarify the expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r13"></a>13

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-015850 → TD-TC-015850.step1.auth-only.json, TD-TC-015850.step2.completion.json, TD-TC-015850.step3.totals.json (NEEDS_SME `2c72959f`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (5):**<br>TC-015871 → TD-TC-015871.step1.auth-only.json, TD-TC-015871.step2.completion.json, TD-TC-015871.step3.totals.json<br>TC-015889 → TD-TC-015889.step1.auth-only.json, TD-TC-015889.step2.completion.json, TD-TC-015889.step3.totals.json<br>TC-015906 → TD-TC-015906.step1.auth-only.json, TD-TC-015906.step2.completion.json, TD-TC-015906.step3.totals.json<br>TC-015923 → TD-TC-015923.step1.auth-only.json, TD-TC-015923.step2.completion.json, TD-TC-015923.step3.totals.json<br>TC-015940 → TD-TC-015940.step1.auth-only.json, TD-TC-015940.step2.completion.json, TD-TC-015940.step3.totals.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-02`

</td>
<td align="left" valign="top">

**The AO bucket after an Authorization Only flow is not settled.**<br><br>The grand total excludes the AO category, but the rules read do not settle a separate AO bucket after the flow; the arithmetic finding of the same flow is reviewed separately.<br><br>**Action:** Clarify the AO bucket treatment after the flow<br><br>**Specification check:**<br>
**CODE-RULE-053** (compendium p.292) [AI review]: "Grand total excludes AO, SV1, SV3, SV4, HD" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=292>)<br><br>
**Recorded reviews:** `2c72959f`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<STAR_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 12](<STAR_Debit_Defect_Demo_Sheet.md#d12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015850** (BR10_TS8_TC19)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-015850.step1.auth-only.json`, `TD-TC-015850.step2.completion.json`, `TD-TC-015850.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Segment 105 -> AO bucket`<br><br>**Step 2: What the test data sends / setup.** `DB  ` ⚠️<br><br>**Step 3: Conclusion.** Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-015850.step1.auth-only.json, TD-TC-015850.step2.completion.json, TD-TC-015850.step3.totals.json. ⚠️<br><br>**Step 4: Action.** Clarify the AO bucket treatment after the flow

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r14"></a>14

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-015850 → TD-TC-015850.step1.auth-only.json, TD-TC-015850.step2.completion.json, TD-TC-015850.step3.totals.json (NEEDS_SME `43cb09ab`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (22):**<br>TC-015834 → TD-TC-015834.step1.auth-only.json, TD-TC-015834.step2.completion.json<br>TC-015838 → TD-TC-015838.step1.auth-only.json, TD-TC-015838.step2.completion.json<br>TC-015839 → TD-TC-015839.step1.auth-only.json, TD-TC-015839.step2.completion.json<br>TC-015841 → TD-TC-015841.step1.auth-only.json, TD-TC-015841.step2.completion.json<br>TC-015842 → TD-TC-015842.step1.auth-only.json, TD-TC-015842.step2.completion.json, TD-TC-015842.step3.reversal.json<br>TC-015843 → TD-TC-015843.step1.auth-only.json, TD-TC-015843.step2.completion.json, TD-TC-015843.step3.timeout-reversal.json<br>TC-015844 → TD-TC-015844.step1.auth-only.json, TD-TC-015844.step2.completion.json<br>TC-015845 → TD-TC-015845.step1.auth-only.json, TD-TC-015845.step2.completion.json<br>TC-015846 → TD-TC-015846.step1.auth-only.json, TD-TC-015846.step2.completion.json<br>TC-015847 → TD-TC-015847.step1.auth-only.json, TD-TC-015847.step2.completion.json<br>TC-015853 → TD-TC-015853.step1.auth-only.json, TD-TC-015853.step2.completion.json<br>TC-015859 → TD-TC-015859.step1.auth-only.json, TD-TC-015859.step2.completion.json<br>TC-015860 → TD-TC-015860.step1.auth-only.json, TD-TC-015860.step2.completion.json<br>TC-015862 → TD-TC-015862.step1.auth-only.json, TD-TC-015862.step2.completion.json<br>TC-015863 → TD-TC-015863.step1.auth-only.json, TD-TC-015863.step2.completion.json, TD-TC-015863.step3.reversal.json<br>TC-015864 → TD-TC-015864.step1.auth-only.json, TD-TC-015864.step2.completion.json, TD-TC-015864.step3.timeout-reversal.json<br>TC-015865 → TD-TC-015865.step1.auth-only.json, TD-TC-015865.step2.completion.json<br>TC-015866 → TD-TC-015866.step1.auth-only.json, TD-TC-015866.step2.completion.json<br>TC-015867 → TD-TC-015867.step1.auth-only.json, TD-TC-015867.step2.completion.json<br>TC-015868 → TD-TC-015868.step1.auth-only.json, TD-TC-015868.step2.completion.json<br>TC-015871 → TD-TC-015871.step1.auth-only.json, TD-TC-015871.step2.completion.json, TD-TC-015871.step3.totals.json<br>TC-015874 → TD-TC-015874.step1.auth-only.json, TD-TC-015874.step2.completion.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-05`

</td>
<td align="left" valign="top">

**Chip data on an EMV completion: the requirement is to be confirmed.**<br><br>The completion of an EMV authorization carries no chip-data segment; no compendium rule read decides this completion-specific requirement.<br><br>**Action:** BUYPASS-confirmed chip-data requirements for this EMV completion<br><br>
**Recorded reviews:** `43cb09ab`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<STAR_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 10](<STAR_Debit_Defect_Demo_Sheet.md#d10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015850** (BR10_TS8_TC19)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-015850.step1.auth-only.json`, `TD-TC-015850.step2.completion.json`, `TD-TC-015850.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Step 2 -> Segment 130`<br><br>**Step 2: What the test data sends / setup.** `(absent)` ⚠️<br><br>**Step 3: Conclusion.** Opened the original EMV request, the completion and their sidecars. The completion carries no chip-data segment; the worklist supplies no compendium basis that decides this completion-specific requirement. Files opened: TD-TC-015850.step1.auth-only.json, TD-TC-015850.step2.completion.json, TD-TC-015850.step3.totals.json. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed chip-data requirements for this EMV completion

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r15"></a>15

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-015951 → TD-TC-015951.step1.return.json, TD-TC-015951.step2.totals.json (NEEDS_SME `d85bdf89`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (5):**<br>TC-015961 → TD-TC-015961.step1.return.json, TD-TC-015961.step2.totals.json<br>TC-015970 → TD-TC-015970.step1.return.json, TD-TC-015970.step2.totals.json<br>TC-015978 → TD-TC-015978.step1.return.json, TD-TC-015978.step2.totals.json<br>TC-015986 → TD-TC-015986.step1.return.json, TD-TC-015986.step2.totals.json<br>TC-015994 → TD-TC-015994.step1.return.json, TD-TC-015994.step2.totals.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-06`

</td>
<td align="left" valign="top">

**ATL105 does not define the sign of a negative totals amount after a return.**<br><br>A Merchandise Return reduces the dollar total; no signed representation of a negative amount is defined and the sidecars await the device totals.<br><br>**Action:** BUYPASS-confirmed encoding of a negative amount after the return<br><br>**Specification check:**<br>
**CODE-RULE-052** (compendium p.292) [AI review]: "Merchandise Return +count/−amount" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=292>)<br><br>
**Recorded reviews:** `d85bdf89`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<STAR_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 14](<STAR_Debit_Defect_Demo_Sheet.md#d14>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015951** (BR10_TS14_TC9)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-015951.step1.return.json`, `TD-TC-015951.step2.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Segment 105 -> totals`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-015951.step1.return.json, TD-TC-015951.step2.totals.json. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed encoding of a negative amount after the return

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r16"></a>16

</td>
<td align="left" valign="top">

**444 TCs** (validator rule `TERMINAL_PLACEHOLDER`)<br>TC-015574 to TC-015611 (38 TCs)<br>TC-015613 to TC-015653 (41 TCs)<br>TC-015655, TC-015656<br>TC-015658 to TC-015662 (5 TCs)<br>TC-015664 to TC-015667 (4 TCs)<br>TC-015670 to TC-015685 (16 TCs)<br>TC-015687, TC-015688, TC-015691<br>TC-015693 to TC-015697 (5 TCs)<br>TC-015699 to TC-015702 (4 TCs)<br>TC-015705 to TC-015720 (16 TCs)<br>TC-015722, TC-015723, TC-015726<br>TC-015728 to TC-015732 (5 TCs)<br>TC-015734 to TC-015737 (4 TCs)<br>TC-015740 to TC-015755 (16 TCs)<br>TC-015757, TC-015758, TC-015761<br>TC-015763 to TC-015767 (5 TCs)<br>TC-015769 to TC-015772 (4 TCs)<br>TC-015775 to TC-015792 (18 TCs)<br>TC-015796 to TC-015798 (3 TCs)<br>TC-015800 to TC-015804 (5 TCs)<br>TC-015806 to TC-015809 (4 TCs)<br>TC-015812 to TC-015827 (16 TCs)<br>TC-015829, TC-015830<br>TC-015833 to TC-015853 (21 TCs)<br>TC-015855 to TC-015874 (20 TCs)<br>TC-015876 to TC-015891 (16 TCs)<br>TC-015893 to TC-015908 (16 TCs)<br>TC-015910 to TC-015925 (16 TCs)<br>TC-015927 to TC-015942 (16 TCs)<br>TC-015944 to TC-015952 (9 TCs)<br>TC-015954 to TC-015962 (9 TCs)<br>TC-015964 to TC-015970 (7 TCs)<br>TC-015972 to TC-015978 (7 TCs)<br>TC-015980 to TC-015986 (7 TCs)<br>TC-015988 to TC-015994 (7 TCs)<br>TC-015996 to TC-015998 (3 TCs)<br>TC-016000 to TC-016003 (4 TCs)<br>TC-016005, TC-016006, TC-016008, TC-016009, TC-016011, TC-016012<br>TC-016014, TC-016015<br>TC-016017 to TC-016043 (27 TCs)<br>TC-016045, TC-016047, TC-016049, TC-016051, TC-016053<br>TC-016055 to TC-016073 (19 TCs)<br>TC-016077 to TC-016081 (5 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Terminal Identifier is a generated placeholder)<br>`I-01`

</td>
<td align="left" valign="top">

**The Terminal Identifier is a generated placeholder, yet the test cases are marked ready.**<br><br>**What the validator reports:**<br>• The Terminal Identifier is a placeholder: The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.<br><br>**BA explanation:** *"Every request uses a made-up terminal. BUYPASS only accepts terminals it has set up, so these tests cannot run until the real Terminal ID is supplied - and they should not be 'ready' until then."*<br><br>**Expected:** Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.<br><br>**How to check:** merchant_provenance = placeholder; flags MERCHANT_PLACEHOLDER.<br><br>**Action:**<br>• Client / BUYPASS supply the real Terminal Identifier of the merchant's terminal; every step uses it and the Segment 100 length is recalculated.<br>• A test case with a placeholder terminal has a status other than 'ready'.<br>• A regression check flags 'ready' test cases whose merchant is a placeholder.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "The Terminal Identifier must be assigned by and set up at BUYPASS." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code)." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br><br>
**Detailed report:** [technical sheet, Defect 4](<STAR_Debit_Defect_Demo_Sheet.md#d4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015574** (BR10_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-015574.step1.purchase.json`, `TD-TC-015574.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-015574.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5532468240184361`**<br>• **Card Discretionary Block Data** = **`30092013410432271010`**<br>• **Encrypted PIN Block Data** = `BFEDCA…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`** ⚠️<br>• **Variable Information Data Segment (Segment 111)**, Length **`049`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-015574.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5532468240184361`**<br>• **Card Discretionary Block Data** = **`3009`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`S85BMN`**<br>• **Terminal Identifier** = **`JX41894821001`** ⚠️<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br><br>**What is awaited.** The Terminal Identifier is a placeholder ⚠️<br>• **Where** = `Standard Message Data Segment -> TerminalIdentifier (every step)`<br>• **Actual** = `JX41894821001` ⚠️<br>• **Expected** = Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location.<br><br>**Why:** The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r17"></a>17

</td>
<td align="left" valign="top">

**170 TCs** (validator rules: `EMV_CA_CHECKSUM_SAMPLE` 170, `EMV_PLACEHOLDER_CRYPTO` 170, `EMV_CONTACTLESS_TEMPLATE` 81)<br>TC-015574 to TC-015611 (38 TCs)<br>TC-015613 to TC-015615 (3 TCs)<br>TC-015617 to TC-015653 (37 TCs)<br>TC-015655<br>TC-015833 to TC-015853 (21 TCs)<br>TC-015855 to TC-015874 (20 TCs)<br>TC-015944 to TC-015952 (9 TCs)<br>TC-015954 to TC-015962 (9 TCs)<br>TC-015996 to TC-015998 (3 TCs)<br>TC-016000 to TC-016003 (4 TCs)<br>TC-016017, TC-016018, TC-016023, TC-016024<br>TC-016029 to TC-016034 (6 TCs)<br>TC-016043, TC-016045, TC-016055, TC-016056, TC-016061, TC-016062<br>TC-016068, TC-016070, TC-016072, TC-016073<br>TC-016076 to TC-016080 (5 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(EMV chip data is generated, not from a card / simulator)<br>`I-04`

</td>
<td align="left" valign="top">

**EMV chip data is generated, not captured from a card or simulator.**<br><br>**What the validator reports:**<br>• The CA Public Key File Checksum is a sample value: The format is right (25 digits), but the value must be the checksum received in the device's last CA Public Key File Load; the test case marks it as a configured test-data value.<br>• Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders: ATL105 requires the exact values from the card-to-terminal interface; generated values cannot be authenticated by the issuer.<br>• Contactless chip data reuses the contact tag set: The contactless request carries the same tags as the contact requests and no contactless-specific tag (9F6E, 9F6D, 9F7C, 9F66). ATL105 Appendix R lists an example only, so this cannot be decided from the spec.<br><br>**BA explanation:** *"Cryptogram, counters and terminal results in the chip data are generated values. The issuer cannot validate them, so the test needs chip data from the client's test card or simulator."*<br><br>**Expected:** Confirm the checksum of the host's current CA Public Key file before execution. Produce the chip data with a card simulator / HSM before execution.<br><br>**How to check:** See the EMV finding text in the guide / sheet.<br><br>**Action:**<br>• Element 190 comes from the client's test card or simulator; the CA Public Key checksum comes from the current key load.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.470** (printed 13-137), Element 187 CA Public Key File Checksum (Chapter 13): "Once received, the checksum must be used for all subsequent EMV transaction requests from this device." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=470>)<br>
**ATL105 2026-3, PDF p.471** (printed 13-138), Element 190 EMV Chip Data (Chapter 13): "All data elements must contain the exact values that were present on the card to terminal interface." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=471>)<br>
**ATL105 2026-3, PDF p.690** (printed Appendix R-1), Appendix R. EMV Chip Data Example: "The below table does not contain complete list of tags." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=690>)<br><br>
**Detailed report:** [technical sheet, Defect 7](<STAR_Debit_Defect_Demo_Sheet.md#d7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015574** (BR10_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-015574.step1.purchase.json`, `TD-TC-015574.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-015574.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5532468240184361`**<br>• **Card Discretionary Block Data** = **`30092013410432271010`**<br>• **Encrypted PIN Block Data** = `BFEDCA…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`049`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`** ⚠️<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-015574.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5532468240184361`**<br>• **Card Discretionary Block Data** = **`3009`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`S85BMN`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br><br>**What is awaited.** The CA Public Key File Checksum is a sample value ⚠️<br>• **Where** = `EMV Request Data Segment -> CAPublicKeyFileChecksum (every EMV request)`<br>• **Actual** = `2012091700000100000102171` ⚠️<br>• **Expected** = Confirm the checksum of the host's current CA Public Key file before execution.<br><br>**Why:** The format is right (25 digits), but the value must be the checksum received in the device's last CA Public Key File Load; the test case marks it as a configured test-data value.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r18"></a>18

</td>
<td align="left" valign="top">

**50 TCs** (validator rule `TOTALS_VERSION_PLACEHOLDER`)<br>TC-015604, TC-015605, TC-015648, TC-015649, TC-015684, TC-015685<br>TC-015719, TC-015720, TC-015754, TC-015755, TC-015789, TC-015790<br>TC-015826, TC-015827<br>TC-015849 to TC-015851 (3 TCs)<br>TC-015870 to TC-015872 (3 TCs)<br>TC-015888 to TC-015890 (3 TCs)<br>TC-015905 to TC-015907 (3 TCs)<br>TC-015922 to TC-015924 (3 TCs)<br>TC-015939 to TC-015941 (3 TCs)<br>TC-015950, TC-015951, TC-015960, TC-015961, TC-015969, TC-015970<br>TC-015977, TC-015978, TC-015985, TC-015986, TC-015993, TC-015994<br>TC-015997, TC-016002, TC-016006, TC-016009, TC-016012, TC-016015<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Totals Request device versions are generated placeholders)<br>`I-05`

</td>
<td align="left" valign="top">

**Totals Request device versions are generated placeholders.**<br><br>**What the validator reports:**<br>• The device version fields of the Totals Request are generated values: ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.<br><br>**Expected:** Use the versions of the certified device that runs the test.<br><br>**How to check:** Hardware/Software/Firmware Version hold random strings.<br><br>**Action:**<br>• Client to supply the versions of the certified device.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.379** (printed 13-46), Element 43 Hardware Version (Chapter 13): "Fixed length of four or eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=379>)<br>
**ATL105 2026-3, PDF p.407** (printed 13-74), Element 96 Software Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=407>)<br>
**ATL105 2026-3, PDF p.377** (printed 13-44), Element 39 Firmware Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=377>)<br><br>
**Detailed report:** [technical sheet, Defect 11](<STAR_Debit_Defect_Demo_Sheet.md#d11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015604** (BR10_TS1_TC33)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-015604.step1.purchase.json`, `TD-TC-015604.step2.reversal.json`, `TD-TC-015604.step3.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-015604.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5567434386985886`**<br>• **Card Discretionary Block Data** = **`30082012522695048310`**<br>• **Encrypted PIN Block Data** = `7CD1B0…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-015604.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5567434386985886`**<br>• **Card Discretionary Block Data** = **`3008`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`VS2ULF`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-015604.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`084`** ⚠️<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br><br>**What is awaited.** The device version fields of the Totals Request are generated values ⚠️<br>• **Where** = `TD-TC-015604.step3.totals.json -> Totals Data Segment`<br>• **Actual** = `XYM0M47R, P5HUVFY2, 31C67A62` ⚠️<br>• **Expected** = Use the versions of the certified device that runs the test.<br><br>**Why:** ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r19"></a>19

</td>
<td align="left" valign="top">

**446 TCs** (validator rule `KB_DECLARED_STAND_IN`)<br>Reviewed by the AI: TC-015574 (CONFIRMED `62493934`), TC-015590 (CONFIRMED `d3be4fa2`)<br>TC-015574 to TC-015611 (38 TCs)<br>TC-015613 to TC-015653 (41 TCs)<br>TC-015655, TC-015656<br>TC-015658 to TC-015662 (5 TCs)<br>TC-015664 to TC-015667 (4 TCs)<br>TC-015670 to TC-015685 (16 TCs)<br>TC-015687, TC-015688, TC-015691<br>TC-015693 to TC-015697 (5 TCs)<br>TC-015699 to TC-015702 (4 TCs)<br>TC-015705 to TC-015720 (16 TCs)<br>TC-015722, TC-015723, TC-015726<br>TC-015728 to TC-015732 (5 TCs)<br>TC-015734 to TC-015737 (4 TCs)<br>TC-015740 to TC-015755 (16 TCs)<br>TC-015757, TC-015758, TC-015761<br>TC-015763 to TC-015767 (5 TCs)<br>TC-015769 to TC-015772 (4 TCs)<br>TC-015775 to TC-015792 (18 TCs)<br>TC-015796 to TC-015798 (3 TCs)<br>TC-015800 to TC-015804 (5 TCs)<br>TC-015806 to TC-015809 (4 TCs)<br>TC-015812 to TC-015827 (16 TCs)<br>TC-015829, TC-015830<br>TC-015833 to TC-015853 (21 TCs)<br>TC-015855 to TC-015874 (20 TCs)<br>TC-015876 to TC-015891 (16 TCs)<br>TC-015893 to TC-015908 (16 TCs)<br>TC-015910 to TC-015925 (16 TCs)<br>TC-015927 to TC-015942 (16 TCs)<br>TC-015944 to TC-015952 (9 TCs)<br>TC-015954 to TC-015962 (9 TCs)<br>TC-015964 to TC-015970 (7 TCs)<br>TC-015972 to TC-015978 (7 TCs)<br>TC-015980 to TC-015986 (7 TCs)<br>TC-015988 to TC-015994 (7 TCs)<br>TC-015996 to TC-015998 (3 TCs)<br>TC-016000 to TC-016003 (4 TCs)<br>TC-016005, TC-016006, TC-016008, TC-016009, TC-016011, TC-016012<br>TC-016014, TC-016015<br>TC-016017 to TC-016043 (27 TCs)<br>TC-016045, TC-016047, TC-016049, TC-016051, TC-016053<br>TC-016055 to TC-016073 (19 TCs)<br>TC-016075 to TC-016081 (7 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value))<br>`I-12`

</td>
<td align="left" valign="top">

**Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value).**<br><br>**What the validator reports:**<br>• Declared stand-in (awaiting_client_value): Account Number: Declared stand-in: test_data_meta/TD-TC-015574.step1.purchase.meta.json lists AccountNumber = '5532468240184361' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5532468240184361'.<br><br>**Why it matters:** Declared stand-in: test_data_meta/TD-TC-015590.step1.purchase.meta.json lists AccountNumber = '5569578306159267' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5569578306159267'.<br><br>**Expected:** Client to supply the value; recalculate the segment length when it is filled in.<br><br>**How to check:** Open the step's test_data_meta/&lt;file&gt;.meta.json: valueSubstitutions lists the field with kind awaiting_client_value; the test case lists it in awaiting_inputs.<br><br>**Action:**<br>• Client to supply the value; recalculate the segment length when it is filled in.<br><br>**AI review:** **CONFIRMED** for TC-015574 (`62493934`): Opened TD-TC-015574.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.; **CONFIRMED** for TC-015590 (`d3be4fa2`): Opened TD-TC-015590.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.<br><br>
**Detailed report:** [technical sheet, Defect 8](<STAR_Debit_Defect_Demo_Sheet.md#d8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015574** (BR10_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-015574.step1.purchase.json`, `TD-TC-015574.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-015574.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5532468240184361`** ⚠️<br>• **Card Discretionary Block Data** = **`30092013410432271010`**<br>• **Encrypted PIN Block Data** = `BFEDCA…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`049`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-015574.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5532468240184361`**<br>• **Card Discretionary Block Data** = **`3009`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`S85BMN`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br><br>**What is awaited.** Declared stand-in (awaiting_client_value): Account Number ⚠️<br>• **Where** = `TD-TC-015574.step1.purchase.json -> Standard Message Data Segment -> AccountNumber`<br>• **Actual** = `5532468240184361` ⚠️<br>• **Expected** = Client to supply the value; recalculate the segment length when it is filled in.<br><br>**Why:** Declared stand-in: test_data_meta/TD-TC-015574.step1.purchase.meta.json lists AccountNumber = '5532468240184361' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5532468240184361'.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r20"></a>20

</td>
<td align="left" valign="top">

**All 447 TCs** by status (`status` field in `test_cases.jsonl`):<br>• **`pending_sme`**: **240**<br>• **`needs_client_input`**: **172**<br>• **`requires_review`**: **34**<br>• **`ready`**: **1** (TC-016074)<br><br>Scenario mapping (`requirements_scenarios\business_scenarios.json`): `unconfirmed` 88, `valid` 44, `valid_conditional` 1; open SME questions: 18<br><br>Validator result: FAIL 446 · REVIEW 1

</td>
<td align="left" valign="top">

**Execution readiness blocker**

</td>
<td align="left" valign="top">

**Only 1 of 447 test cases is marked ready to run.**<br><br>The generator gives every TC a **status**:<br>• **`pending_sme`** (240): the TC's scenario is not confirmed (`scenario_status` = `unconfirmed` on 240 TCs, `requires_sme` = true on 240). The generator's mapping of this BR's dimension pairs waits for an SME answer: `open_pair_questions.json` lists **18** questions (`txn_category-entry_mode` 14, `program-entry_mode` 4).<br>• **`needs_client_input`** (172): waiting for client values (rows 16-19).<br>• **`requires_review`** (34): a reviewer must check the TC before it runs.<br>• **`ready`** (1): TC-016074.<br><br>**Client inputs named in the TCs** (`awaiting_inputs`, TCs that name them):<br>• Segment 100 Account Number - awaiting a client-supplied value: 444<br>• Segment 100 Card Discretionary Block Data - data read from the card (p.371) of the client's test card, together with its Account Number: 444<br>• Segment 100 Encrypted PIN Block Data - DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105): 443<br>• Terminal Identifier registered with BUYPASS (the merchant is a placeholder): 398<br>• Segment 123 SME decision: SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized' (MasterCard Token / DSRP / Visa TAVV), making Segment 123 re…: 60<br>• Segment 102 client capability: Is the merchant a fuel merchant?: 46<br><br>**SME notes in the TCs** (`conformance_notes`): *"EMV AID for STAR DEBIT pending SME (SME-EMV-01)"* (171 TCs)<br><br>**Effect:** the run set is generated and validated, but almost none of it can be executed yet.<br><br>**Action:** the SME answers the open mapping questions (unblocks the `pending_sme` TCs), the client supplies the awaited values (rows 16-19), and the generator rechecks the blocked TCs.

</td>
<td align="left" valign="top">

**Test case:** **TC-016074** (BR10_TS2_TC1), the BR's only `ready` TC<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture required Standard Message Data Segment omitted → declined"*<br>**Goal:** required segment 100 Standard Message Data Segment omitted<br>**File:** `TD-TC-016074.json`, status `ready`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 3: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Why it is ready.**<br>• `status` = `ready` ✅ - the only status that can run as delivered<br>• Test type: `Single rule broken`, polarity `Negative`; `scenario_status` = `valid`<br>• `awaiting_inputs`: none - no client value to wait for ✅<br>• Contrast: the BR's first happy path TC-015574 is `needs_client_input`, awaiting *"Terminal Identifier of merchant M01 registered with the host (merchants.json terminal_id); JX41894821001 is a same-layout generated value"* ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r21"></a>21

</td>
<td align="left" valign="top">

**446 TCs** affected; **807 findings** (no test-data change for the rejected examples)<br>Validator rule → findings / TCs:<br>• `FIELD_78` (D-09/D-11) → 716 / 446<br>• `FIELD_105_13` (D-11) → 37 / 37<br>• `COF_INDICATORS_MISSING` (D-09/D-11) → 53 / 37<br>• `X_NEG_PREMISE` (C-02) → 1 / 1

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(rules written for MasterCard Credit)

</td>
<td align="left" valign="top">

**The validator applies MasterCard Credit rules to this debit BR, so these findings do not fit the card family under test.**<br><br>Validator result of this BR: FAIL 446 of 447 TCs (MasterCard Credit itself: FAIL 34 of 839). The rules concerned:<br>• **`FIELD_78`** expects Prompt Code card type 020 (Credit) on every request (row 22)<br>• **`FIELD_105_13`** expects the CC (MasterCard / Visa) bucket on every Totals Request (row 23)<br>• **`COF_INDICATORS_MISSING`** expects the MasterCard MIT/CIT table (Table 056 sub-table 09) on credential-on-file requests (row 24)<br>• **`X_NEG_PREMISE`** checks the 'not supported' premise of negative tests against the credit card list (row 26)<br><br>**Review:** the AI review rejected the reviewed example of each rule (rows named above). The other findings of the same rules were not reviewed one by one; they stay listed in the easy-read sheet. This is a validator limitation, not proof that every listed request is correct.<br><br>**Action (framework owners):** make these rules network-aware before the next run. **Don't raise them as test-data defects** without checking the card family's own rules.

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** network-specific validation<br><br>**Step 1: Which rules?** The 4 validator rules in column 2. ⚠️<br><br>**Step 2: What was checked.** One reviewed example per rule, rejected with the evidence in its own row.<br><br>**Step 3: What is missing.** The other findings of those rules were not reviewed one by one.<br><br>**Step 4: Action.** Read the rows named in the description, then check the remaining TCs of a rule only if the rule is made network-aware.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r22"></a>22

</td>
<td align="left" valign="top">

**2 reviewed TCs**<br>TC-015590 → TD-TC-015590.step1.purchase.json, TD-TC-015590.step2.reversal.json (REJECTED `a8421afb`)<br>TC-015574 → TD-TC-015574.step1.purchase.json, TD-TC-015574.step2.reversal.json (REJECTED `114dbd2e`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (444):**<br>TC-015575 to TC-015589 (15 TCs)<br>TC-015591 to TC-015611 (21 TCs)<br>TC-015613 to TC-015653 (41 TCs)<br>TC-015655, TC-015656<br>TC-015658 to TC-015662 (5 TCs)<br>TC-015664 to TC-015667 (4 TCs)<br>TC-015670 to TC-015685 (16 TCs)<br>TC-015687, TC-015688, TC-015691<br>TC-015693 to TC-015697 (5 TCs)<br>TC-015699 to TC-015702 (4 TCs)<br>TC-015705 to TC-015720 (16 TCs)<br>TC-015722, TC-015723, TC-015726<br>TC-015728 to TC-015732 (5 TCs)<br>TC-015734 to TC-015737 (4 TCs)<br>TC-015740 to TC-015755 (16 TCs)<br>TC-015757, TC-015758, TC-015761<br>TC-015763 to TC-015767 (5 TCs)<br>TC-015769 to TC-015772 (4 TCs)<br>TC-015775 to TC-015792 (18 TCs)<br>TC-015796 to TC-015798 (3 TCs)<br>TC-015800 to TC-015804 (5 TCs)<br>TC-015806 to TC-015809 (4 TCs)<br>TC-015812 to TC-015827 (16 TCs)<br>TC-015829, TC-015830<br>TC-015833 to TC-015853 (21 TCs)<br>TC-015855 to TC-015874 (20 TCs)<br>TC-015876 to TC-015891 (16 TCs)<br>TC-015893 to TC-015908 (16 TCs)<br>TC-015910 to TC-015925 (16 TCs)<br>TC-015927 to TC-015942 (16 TCs)<br>TC-015944 to TC-015952 (9 TCs)<br>TC-015954 to TC-015962 (9 TCs)<br>TC-015964 to TC-015970 (7 TCs)<br>TC-015972 to TC-015978 (7 TCs)<br>TC-015980 to TC-015986 (7 TCs)<br>TC-015988 to TC-015994 (7 TCs)<br>TC-015996 to TC-015998 (3 TCs)<br>TC-016000 to TC-016003 (4 TCs)<br>TC-016005, TC-016006, TC-016008, TC-016009, TC-016011, TC-016012<br>TC-016014, TC-016015<br>TC-016017 to TC-016043 (27 TCs)<br>TC-016045, TC-016047, TC-016049, TC-016051, TC-016053<br>TC-016055 to TC-016073 (19 TCs)<br>TC-016075 to TC-016081 (7 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-09`, `D-11`

</td>
<td align="left" valign="top">

**The card type belongs to this card family; 020 Credit is not required.**<br><br>The validator expects Prompt Code card type 020 (Credit) on every request; Appendix E-2b lists the sent card type in the network's own card family (debit, EBT, fleet, proprietary, stored value, check, loyalty).<br><br>**Conclusion:** An Appendix E-2b financial card type of the debit card family (011 is listed as '011 Debit checking Debit'); not 020 Credit<br><br>**Specification check:**<br>
**compendium p.274** [AI review]: "011 Debit checking Debit" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=274>)<br><br>
**Recorded reviews:** `a8421afb` · `114dbd2e`; **REJECTED** 2; confidence `high` 2<br>**Detailed report:** [technical sheet, AI review](<STAR_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 1](<STAR_Debit_Defect_Demo_Sheet.md#d1>) · [technical sheet, Defect 5](<STAR_Debit_Defect_Demo_Sheet.md#d5>) · [easy-read card 3](<STAR_Debit_Defect_Sheet_Easy_Read.md#p3>) · [easy-read card 6](<STAR_Debit_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015590** (BR10_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-015590.step1.purchase.json`, `TD-TC-015590.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 100 -> PromptCode -> CardType`<br><br>**Step 2: What the test data sends / setup.** `0011 (card type 011)` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-015590.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a STAR Debit test and Appendix E-2b lists 011 as a financial Prompt Code card type of the debit card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** An Appendix E-2b financial card type of the debit card family (011 is listed as '011 Debit checking Debit'); not 020 Credit

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r23"></a>23

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-015605 → TD-TC-015605.step1.purchase.json, TD-TC-015605.step2.totals.json (REJECTED `8286640d`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (36):**<br>TC-015649, TC-015685, TC-015720, TC-015755, TC-015790, TC-015827<br>TC-015850, TC-015851, TC-015871, TC-015872, TC-015889, TC-015890<br>TC-015906, TC-015907, TC-015923, TC-015924, TC-015940, TC-015941<br>TC-015950, TC-015951, TC-015960, TC-015961, TC-015969, TC-015970<br>TC-015977, TC-015978, TC-015985, TC-015986, TC-015993, TC-015994<br>TC-015997, TC-016002, TC-016006, TC-016009, TC-016012, TC-016015<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-11`

</td>
<td align="left" valign="top">

**The totals card label matches this card family; the CC bucket does not apply.**<br><br>The validator expects the CC bucket of a MasterCard Credit card on every Totals Request; Section 9.2 lists the category that the reviewed label names (AO, TE, DS, DB, FL, PR, CK, EF).<br><br>**Conclusion:** 'DB' (Section 9.2 category of this flow), as sent<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.69** (printed 9-7) [AI review]: "DB Debit" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=69>)<br><br>
**Recorded reviews:** `8286640d`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<STAR_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 5](<STAR_Debit_Defect_Demo_Sheet.md#d5>) · [easy-read card 7](<STAR_Debit_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015605** (BR10_TS1_TC34)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-015605.step1.purchase.json`, `TD-TC-015605.step2.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 105 -> CardLabel`<br><br>**Step 2: What the test data sends / setup.** `'DB'` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-015605.step1.purchase.json, TD-TC-015605.step2.totals.json. The totals request (line 20) uses the 'DB' category and debit card transactions, which Section 9.2 groups under 'DB'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** 'DB' (Section 9.2 category of this flow), as sent

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r24"></a>24

</td>
<td align="left" valign="top">

**2 reviewed TCs**<br>TC-015775 → TD-TC-015775.step1.purchase.json, TD-TC-015775.step2.reversal.json (REJECTED `e86b3a30`)<br>TC-015761 → TD-TC-015761.json (REJECTED `2d68f97b`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (35):**<br>TC-015763 to TC-015767 (5 TCs)<br>TC-015769 to TC-015772 (4 TCs)<br>TC-015776 to TC-015792 (17 TCs)<br>TC-015796, TC-015797, TC-015855, TC-015954, TC-016000, TC-016067<br>TC-016069, TC-016071, TC-016075<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-09`, `D-11`

</td>
<td align="left" valign="top">

**The MasterCard MIT/CIT table is not required for this card brand.**<br><br>The credential-on-file requests already send Table 032/08 and Table 049/02; the only missing item the validator names is Table 056 sub-table 09, which ATL105 describes for the MasterCard card type.<br><br>**Conclusion:** No Table 056 sub-table 09 for a STAR Debit card; the COF indicators 032/08 and 049/02 are sent<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.142** (printed 10-65) [AI review]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=142>)<br><br>
**Recorded reviews:** `e86b3a30` · `2d68f97b`; **REJECTED** 2; confidence `high` 2<br>**Detailed report:** [technical sheet, AI review](<STAR_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 5](<STAR_Debit_Defect_Demo_Sheet.md#d5>) · [technical sheet, Defect 1](<STAR_Debit_Defect_Demo_Sheet.md#d1>) · [easy-read card 4](<STAR_Debit_Defect_Sheet_Easy_Read.md#p4>) · [easy-read card 8](<STAR_Debit_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015775** (BR10_TS6_TC15)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-015775.step1.purchase.json`, `TD-TC-015775.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Step 1 Segment 111 -> Table 056 sub-table 09`<br><br>**Step 2: What the test data sends / setup.** `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-015775.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a STAR Debit test.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** No Table 056 sub-table 09 for a STAR Debit card; the COF indicators 032/08 and 049/02 are sent

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r25"></a>25

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-016074 → TD-TC-016074.json (REJECTED `549014d3`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (34):**<br>TC-015591, TC-015594, TC-015634, TC-015637, TC-015671, TC-015674<br>TC-015706, TC-015709, TC-015741, TC-015744, TC-015776, TC-015779<br>TC-015813, TC-015816, TC-015837, TC-015839, TC-015858, TC-015860<br>TC-015878, TC-015880, TC-015895, TC-015897, TC-015912, TC-015914<br>TC-015929, TC-015931, TC-015947, TC-015957, TC-015966, TC-015974<br>TC-015982, TC-015990, TC-016075, TC-016076<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`C-07`

</td>
<td align="left" valign="top">

**The 'different terminal' is an environment value, not a test-data defect.**<br><br>The second terminal of a different-terminal test is generated; the recorded BA/dev decision classes it as an environment value assigned by BUYPASS. Where Segment 100 is deliberately omitted there is no terminal at all.<br><br>**Conclusion:** Do not infer a different generated terminal from an omitted segment<br><br>
**Recorded reviews:** `549014d3`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<STAR_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 6](<STAR_Debit_Defect_Demo_Sheet.md#d6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016074** (BR10_TS2_TC1)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture required Standard Message Data Segment omitted → declined"*<br>**Goal:** required segment 100 Standard Message Data Segment omitted<br>**File:** `TD-TC-016074.json`, status `ready`<br><br>**Step 1: What the TC carries.** `Segment 100 -> TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `Segment 100 omitted; no TerminalIdentifier` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened TD-TC-016074.json. The negative objective (required segment 100 Standard Message Data Segment omitted) omits Segment 100; the finding's empty value comes from that design, not from an unregistered terminal. The recorded C-07 filter also treats the generated terminal as an environment value, not a test-data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** Do not infer a different generated terminal from an omitted segment

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r26"></a>26

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-015616 → TD-TC-015616.json (REJECTED `923ef8fc`)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`C-02`

</td>
<td align="left" valign="top">

**The 'not supported' premise of the negative test is grounded for this card family.**<br><br>The validator checks the premise against the credit card list of Section 10.1.2; the card family's own list of supported transactions does not include the transaction under test.<br><br>**Conclusion:** Keep the negative test: Mail/Phone Reversal is not a supported debit card transaction<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.95** (printed 10-18) [AI review]: "The following point-of-sale transactions are supported for debit card processing:" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=95>)<br><br>
**Recorded reviews:** `923ef8fc`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<STAR_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 3](<STAR_Debit_Defect_Demo_Sheet.md#d3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015616** (BR10_TS1_TC44)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 STAR Debit card (transaction not supported) → declined<br>**File:** `TD-TC-015616.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Test objective (negative premise)`<br><br>**Step 2: What the test data sends / setup.** `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 STAR Debit card (transaction not supported) -> declined` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened TD-TC-015616.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of STAR Debit: the debit card list of supported transactions does not include Mail/Phone Reversal, so the negative premise is grounded.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** Keep the negative test: Mail/Phone Reversal is not a supported debit card transaction

</td>
</tr>
</tbody>
</table>
