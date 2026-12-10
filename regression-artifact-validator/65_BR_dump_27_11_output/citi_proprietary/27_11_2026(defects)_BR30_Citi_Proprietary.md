# Run Set 27-11-2026: Defect Sheet (BR30 Citi Proprietary, ATL105 2026-4)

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

[`65_BR_dump_27_11\citi_proprietary\test_cases\test_cases.jsonl`](<../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl>) (373 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

[`65_BR_dump_27_11\citi_proprietary\test_data`](<../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data>) (663 files)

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

`atl105-full-generated-73c07592f8` (business requirement **BR30**, Proprietary card family; generator run `20261127T140204857886Z`, state `CANDIDATE`, dimension mapping `candidate`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

[Citi_Proprietary_Defect_Demo_Sheet.md](<Citi_Proprietary_Defect_Demo_Sheet.md>) (technical sheet) · [Citi_Proprietary_Defect_Sheet_Easy_Read.md](<Citi_Proprietary_Defect_Sheet_Easy_Read.md>) (easy-read sheet)

</td>
</tr>
<tr>
<td align="left" valign="top">

Validation

</td>
<td align="left" valign="top">

`atl105_kb.py validate-run`, run key `citi_proprietary:main:20261130-172004-841fc3`: BLOCKED 1 · FAIL 372; AI review: 31 recorded results (NEEDS_SME 16 · REJECTED 6 · COMPLIANT 5 · CONFIRMED 4); `finalize` citation problems: 0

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

**Coverage of the main report:** every section of [Citi_Proprietary_Defect_Demo_Sheet.md](<Citi_Proprietary_Defect_Demo_Sheet.md>) and every card of [Citi_Proprietary_Defect_Sheet_Easy_Read.md](<Citi_Proprietary_Defect_Sheet_Easy_Read.md>) has a row here.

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

**22 TCs**<br>TC-024818 → TD-TC-024818.step1.auth-only.json, TD-TC-024818.step2.completion.json, TD-TC-024818.step3.totals.json<br>TC-024819 → TD-TC-024819.step1.auth-only.json, TD-TC-024819.step2.totals.json<br>TC-024831 → TD-TC-024831.step1.auth-only.json, TD-TC-024831.step2.completion.json, TD-TC-024831.step3.totals.json<br>TC-024832 → TD-TC-024832.step1.auth-only.json, TD-TC-024832.step2.totals.json<br>TC-024844 → TD-TC-024844.step1.auth-only.json, TD-TC-024844.step2.completion.json, TD-TC-024844.step3.totals.json<br>TC-024845 → TD-TC-024845.step1.auth-only.json, TD-TC-024845.step2.totals.json<br>TC-024857 → TD-TC-024857.step1.auth-only.json, TD-TC-024857.step2.completion.json, TD-TC-024857.step3.totals.json<br>TC-024858 → TD-TC-024858.step1.auth-only.json, TD-TC-024858.step2.totals.json<br>TC-024870 → TD-TC-024870.step1.auth-only.json, TD-TC-024870.step2.completion.json, TD-TC-024870.step3.totals.json<br>TC-024871 → TD-TC-024871.step1.auth-only.json, TD-TC-024871.step2.totals.json<br>TC-024882 → TD-TC-024882.step1.auth-only.json, TD-TC-024882.step2.completion.json, TD-TC-024882.step3.totals.json<br>TC-024883 → TD-TC-024883.step1.auth-only.json, TD-TC-024883.step2.totals.json<br>TC-024891 → TD-TC-024891.step1.moto-auth-only.json, TD-TC-024891.step2.completion.json, TD-TC-024891.step3.totals.json<br>TC-024892 → TD-TC-024892.step1.moto-auth-only.json, TD-TC-024892.step2.totals.json<br>TC-024904 → TD-TC-024904.step1.moto-auth-only.json, TD-TC-024904.step2.completion.json, TD-TC-024904.step3.totals.json<br>TC-024905 → TD-TC-024905.step1.moto-auth-only.json, TD-TC-024905.step2.totals.json<br>TC-024914 → TD-TC-024914.step1.return.json, TD-TC-024914.step2.void-return.json, TD-TC-024914.step3.totals.json<br>TC-024923 → TD-TC-024923.step1.return.json, TD-TC-024923.step2.void-return.json, TD-TC-024923.step3.totals.json<br>TC-024932 → TD-TC-024932.step1.return.json, TD-TC-024932.step2.void-return.json, TD-TC-024932.step3.totals.json<br>TC-024941 → TD-TC-024941.step1.return.json, TD-TC-024941.step2.void-return.json, TD-TC-024941.step3.totals.json<br>TC-024950 → TD-TC-024950.step1.return.json, TD-TC-024950.step2.void-return.json, TD-TC-024950.step3.totals.json<br>TC-024958 → TD-TC-024958.step1.return.json, TD-TC-024958.step2.void-return.json, TD-TC-024958.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(The final totals do not add up the approved transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**The final totals do not add up the approved transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Why (AI review):** Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation.<br><br>**Review:** ❌ confirmed by the AI review on TC-024818 (result `0076c2ea`, high confidence); the other 21 listed TCs carry the same validator finding and were not reviewed one by one.<br><br>**Fix:** count 00001, amount 00001500, grand total 00001500 for this flow<br><br>**Specification check:**<br>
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
**Detailed report:** [easy-read card 2](<Citi_Proprietary_Defect_Sheet_Easy_Read.md#p2>) · [technical sheet, Defect 3](<Citi_Proprietary_Defect_Demo_Sheet.md#d3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024818** (BR30_TS9_TC10)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-024818.step1.auth-only.json`, `TD-TC-024818.step2.completion.json`, `TD-TC-024818.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-024818.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `3` + `050`<br>• **Account Number** = **`5560892423770610`**<br>• **Card Discretionary Block Data** = **`29091013557543770710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-024818.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5560892423770610`**<br>• **Card Discretionary Block Data** = **`2909`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`20AU57`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-024818.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Card Label** = **`PR  `**<br>• **Card Type Total Count** = **`00001`** ✅ (matches the expected value)<br>• **Card Type Total Amount** = **`00000000`** ❌<br>• **Grand Total** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-024818.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step3.totals.json#L5) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r2"></a>2

</td>
<td align="left" valign="top">

**1 TC**<br>TC-025020 → TD-TC-025020.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(A negative test also leaves out Table 030, a second violation)<br>`D-09`

</td>
<td align="left" valign="top">

**A negative test also leaves out Table 030, a second violation.**<br><br>This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions.<br><br>**Why (AI review):** Opened TD-TC-025020.json and its sidecar. The step is a credential-on-file transaction (entry mode 10) and sends no Table 030; the negative objective ('Required field Sequence Number sent empty') targets another rule, so the missing table is a second violation.<br><br>**Review:** ❌ confirmed by the AI review on TC-025020 (result `317ed538`, high confidence).<br><br>**Fix:** Table 030 (10 characters) for the certified terminal<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.561** (printed Appendix I-19), Appendix I. Variable Information Data Layouts - POS Condition Code (Table 030): "Required for all EMV transactions, all internet based transactions (Ex: Mobile Commerce, ecommerce and In App), and all Credential on File transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=561)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)<br>
**ATL105 2026-3, PDF p.561** (printed Appendix I-19): definition of Table 030 POS Condition Code (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=561)<br>
**VARINFO-RULE-044** (compendium p.258) [AI review]: "EMV, internet (mCommerce, eCommerce, In-App) or COF txn → Table 030 present, 10 chars" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=258)<br>
**VARINFO-RULE-044** (compendium p.258): "EMV, internet (mCommerce, eCommerce, In-App) or COF txn → Table 030 present, 10 chars pI-19" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=258)<br>
**Compendium p.232**: Table 030 POS Condition Code, the table in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=232)<br><br>
**Detailed report:** [easy-read card 1](<Citi_Proprietary_Defect_Sheet_Easy_Read.md#p1>) · [technical sheet, Defect 2](<Citi_Proprietary_Defect_Demo_Sheet.md#d2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025020** (BR30_TS21_TC1)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Merchandise Return Required field Sequence Number sent empty → declined"*<br>**Goal:** Required field Sequence Number sent empty<br>**File:** `TD-TC-025020.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `066`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `7` + `050`<br>• **Account Number** = **`5533190472821200`**<br>• **Card Discretionary Block Data** = **`0430`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ❌<br>• **Actual** = `tables sent: 005, 031` ❌<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-025020.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025020.json#L27) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r3"></a>3

</td>
<td align="left" valign="top">

**3 TCs**<br>TC-024627 → TD-TC-024627.json<br>TC-025027 → TD-TC-025027.json<br>TC-025033 → TD-TC-025033.json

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
**Detailed report:** [easy-read card 10](<Citi_Proprietary_Defect_Sheet_Easy_Read.md#p10>) · [technical sheet, Defect 5](<Citi_Proprietary_Defect_Demo_Sheet.md#d5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024627** (BR30_TS1_TC29)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-024627.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `S` + `050`<br>• **Account Number** = **`5560960153971136`**<br>• **Card Discretionary Block Data** = **`2705`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **empty** ⚠️<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What the checker reports.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-024627.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024627.json#L23) → Standard Message Data Segment (Segment 100) → `ApprovalNumber`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r4"></a>4

</td>
<td align="left" valign="top">

**1 TC**<br>TC-025022 → TD-TC-025022.json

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
**Detailed report:** [easy-read card 6](<Citi_Proprietary_Defect_Sheet_Easy_Read.md#p6>) · [technical sheet, Defect 2](<Citi_Proprietary_Defect_Demo_Sheet.md#d2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025022** (BR30_TS89_TC1)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary SAMPLE Petroleum POS Magnetic Stripe Merchandise Return Required field Prompt Code omitted → declined"*<br>**Goal:** Required field Prompt Code omitted<br>**File:** `TD-TC-025022.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `084`.**<br>• **Information Byte** = **`0`**<br>• **Account Number** = **`5533051587532522`**<br>• **Card Discretionary Block Data** = **`32051012612993885310`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`KC47645707001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `026`.** ⚠️<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What the checker reports.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Check by hand:** step 1, [TD-TC-025022.json line 24](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025022.json#L24) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r5"></a>5

</td>
<td align="left" valign="top">

**22 TCs**<br>TC-024597 → TD-TC-024597.json<br>TC-024603 → TD-TC-024603.json<br>TC-024611 → TD-TC-024611.json<br>TC-024629 → TD-TC-024629.json<br>TC-024635 → TD-TC-024635.json<br>TC-024643 → TD-TC-024643.json<br>TC-024659 → TD-TC-024659.json<br>TC-024665 → TD-TC-024665.json<br>TC-024673 → TD-TC-024673.json<br>TC-024689 → TD-TC-024689.json<br>TC-024695 → TD-TC-024695.json<br>TC-024703 → TD-TC-024703.json<br>TC-024719 → TD-TC-024719.json<br>TC-024725 → TD-TC-024725.json<br>TC-024733 → TD-TC-024733.json<br>TC-024749 → TD-TC-024749.json<br>TC-024755 → TD-TC-024755.json<br>TC-024763 → TD-TC-024763.json<br>TC-025020 → TD-TC-025020.json<br>TC-025021 → TD-TC-025021.json<br>TC-025022 → TD-TC-025022.json<br>TC-025023 → TD-TC-025023.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 quote cited in the test case is not word for word on its page)<br>`Q-03`

</td>
<td align="left" valign="top">

**The ATL105 quote cited in the test case is not word for word on its page.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [easy-read card 12](<Citi_Proprietary_Defect_Sheet_Easy_Read.md#p12>) · [technical sheet, Defect 14](<Citi_Proprietary_Defect_Demo_Sheet.md#d14>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024597** (BR30_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-024597.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5532508503338707`**<br>• **Card Discretionary Block Data** = **`31091016961832528610`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What the checker reports.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L2)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r6"></a>6

</td>
<td align="left" valign="top">

**No TC exists** for these codes<br>Source: `citi_proprietary\test_cases\coverage_report.json` →<br>• `dimension_codes.transaction_type.missing` = `4`, `5`<br>• `dimension_codes.card_type.missing` = `051`, `052`, `055`, `056`, `057`, `058`, `061`, `064`, `072`, `075`, `077`, `084`, `085`, `090`<br>• `dimension_codes.entry_mode.missing` = `80`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(spec values never tested)

</td>
<td align="left" valign="top">

**Transaction types `4`, `5` and card types `051`, `052`, `055`, `056`, `057`, `058`, `061`, `064`, `072`, `075`, `077`, `084`, `085`, `090` and POS entry mode `80` are expected but never used by a positive test case.**<br><br>The generator's own coverage report lists, per dimension, the codes it **expects** for this BR and the codes that appear **in a positive** test:<br>• **Transaction types** (Appendix G, compendium p.276): expects 8, positive tests use 6; missing: **`4`** = *Customer-activated Purchase/Capture Customer-activated purchase completion*; **`5`** = *Customer-activated Authorization Only Customer-activated authorization only (no draft capture)*<br>• **Card types** (Appendix E-2b, compendium p.274): expects 15, positive tests use 1; missing: **`051`** = *Shell Proprietary*; **`052`** = *ExxonMobil Proprietary Proprietary*; **`055`** = *Valero UCC Proprietary*; **`056`** = *Generic proprietary Proprietary*; **`057`** = *Sohio/Gulf Proprietary*; **`058`** = *Cenex Proprietary*; **`061`** = *Car Care One Proprietary*; **`064`** = *Tesoro Petroleum Corporation Proprietary*; **`072`** = *Tesoro UCC Proprietary*; **`075`** = *Citgo fleet Proprietary*; **`077`** = *Unocal Proprietary*; **`084`** = *Sinclair® Proprietary*; **`085`** = *Sunoco Proprietary*; **`090`** = *Conoco Proprietary*<br>• **POS entry modes** (Appendix J, compendium p.280): expects 8, positive tests use 7; missing: **`80`** = *Chip card capable – unaltered track data read (contact EMV fallback to swiped)*<br><br>**Effect:** if the host mishandles these values, no positive test of this BR would catch it.<br><br>**Fix:** add at least one happy-path TC per missing code, or record an SME decision that the code is out of scope for this BR.

</td>
<td align="left" valign="top">

**Reference test case:** **TC-024596** (BR30_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Why this one:** it is the BR's first happy path; a test for a missing code would be this message with only that code changed.<br>**File:** `TD-TC-024596.step1.purchase.json`, `TD-TC-024596.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-024596.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5532731153382433`**<br>• **Card Discretionary Block Data** = **`31091013174212177710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`033`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br><br>**Step 2 file: `TD-TC-024596.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5532731153382433`**<br>• **Card Discretionary Block Data** = **`3109`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`VAU6P9`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br><br>**What is missing.** no positive TC uses transaction types `4`, `5` (coverage report `in_a_positive` = `0`, `3`, `6`, `7`, `A`, `B`); no positive TC uses card types `051`, `052`, `055`, `056`, `057`, `058`, `061`, `064`, `072`, `075`, `077`, `084`, `085`, `090` (coverage report `in_a_positive` = `050`); no positive TC uses POS entry modes `80` (coverage report `in_a_positive` = `01`, `02`, `10`, `79`, `82`, `90`, `91`) ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r7"></a>7

</td>
<td align="left" valign="top">

**40 scenarios with no test cases** (no TD files exist)<br>• 20 × `@SUPERMARKET-ATTENDED`<br>• 20 × `@UTILITIES-ATTENDED`<br>Source: `citi_proprietary\test_cases\coverage_report.json` → `scenarios.without_test_cases`; `skips_by_reason`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(scenarios deferred / skipped)

</td>
<td align="left" valign="top">

**40 of the 98 planned scenarios (41%) produced no test cases.**<br><br>A **scenario** is a combination of card program, transaction, entry mode and merchant context. The generator planned **98** for this BR and built test cases for **58**.<br><br>**Why the others are missing:**<br>• **20 scenarios**: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **20 scenarios**: *"deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br><br>**Effect:** whole merchant contexts are untested until the SME decides.<br><br>**Fix:** get the SME decision on the deferred contexts, then regenerate.

</td>
<td align="left" valign="top">

**Example scenario (no test data):** **`TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED`**<br><br>**Step 1: Is there a TC?** No. The coverage report lists it under `scenarios.without_test_cases`, so no `TD-TC-…json` file exists.<br><br>**Step 2: Why not?** The coverage report gives the reason: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*.<br><br>**Step 3: Action.** The SME decides on the context → the generator regenerates → TCs and TDs are created.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r8"></a>8

</td>
<td align="left" valign="top">

**All 373 TCs** (rules are only checked inside other tests)<br>Source: `citi_proprietary\test_cases\coverage_report.json` → `rules`:<br>• `linked_request_rules` = **179**<br>• `tested_by_own_test_case` = **0**<br>• `referenced_on_happy_paths` = **179**<br>• `response_check_rules` = **8**

</td>
<td align="left" valign="top">

**Coverage gap**<br>(no dedicated test per spec rule)

</td>
<td align="left" valign="top">

**None of the 179 request rules has its own dedicated test case.**<br><br>The generator linked **179** spec rules to the request messages of this BR. `referenced_on_happy_paths` = 179: they are checked as side conditions inside happy-path tests, and `tested_by_own_test_case` = **0**. This BR has 104 negative / boundary TCs (`negative_share` = 0.279).<br><br>**Effect:** a happy path proves that a correct message is accepted; it does not prove that a wrong one is rejected.<br><br>**Fix:** treat the rule coverage as indirect only, and add focused negative TCs for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry), each breaking **one** rule.

</td>
<td align="left" valign="top">

**Example test case:** **TC-024596** (BR30_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**File:** `TD-TC-024596.step1.purchase.json`, `TD-TC-024596.step2.reversal.json`<br><br>**Step 1: What the TC carries.** **13 `rule_checks`**, for example:<br>• **`LEG-TXN-TYPE`**: Prompt Code positions 1-1 must be in `0` (*Appendix G Transaction Type of the leg (element 78 p.400-401)*); sent `0` ✅<br>• **`LEG-CARD-TYPE`**: Prompt Code positions 2-4 must be in `050` (*Appendix E card type (element 78 p.400-401)*); sent `050` ✅<br>• **`LEG-ENTRY-MODE`**: Table 005 positions 1-2 must be in `90` (*Appendix J PAN Entry Mode (Table 005 positions 1-2, p.638; follow-on 90 → 02)*); sent `90` ✅<br><br>**Step 2: What this proves.** Only that a **correct** value is accepted.<br><br>**Step 3: What is missing.** The coverage report counts `tested_by_own_test_case` = 0: no TC was built to break one of these rules on its own and expect the decline.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r9"></a>9

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-024596 → TD-TC-024596.step1.purchase.json, TD-TC-024596.step2.reversal.json (NEEDS_SME `46d80966`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (135):**<br>TC-024615 to TC-024617 (3 TCs)<br>TC-024619 to TC-024622 (4 TCs)<br>TC-024627<br>TC-024647 to TC-024649 (3 TCs)<br>TC-024651 to TC-024654 (4 TCs)<br>TC-024677 to TC-024679 (3 TCs)<br>TC-024681 to TC-024684 (4 TCs)<br>TC-024707 to TC-024709 (3 TCs)<br>TC-024711 to TC-024714 (4 TCs)<br>TC-024735 to TC-024737 (3 TCs)<br>TC-024739 to TC-024742 (4 TCs)<br>TC-024767 to TC-024769 (3 TCs)<br>TC-024771 to TC-024774 (4 TCs)<br>TC-024779<br>TC-024786 to TC-024791 (6 TCs)<br>TC-024801 to TC-024806 (6 TCs)<br>TC-024814, TC-024815, TC-024827, TC-024828, TC-024840, TC-024841<br>TC-024853, TC-024854, TC-024866, TC-024867, TC-024878, TC-024879<br>TC-024908 to TC-024915 (8 TCs)<br>TC-024918 to TC-024924 (7 TCs)<br>TC-024927 to TC-024933 (7 TCs)<br>TC-024936 to TC-024942 (7 TCs)<br>TC-024945 to TC-024951 (7 TCs)<br>TC-024953 to TC-024959 (7 TCs)<br>TC-024962, TC-024963, TC-024966, TC-024967, TC-024970, TC-024971<br>TC-024974, TC-024975, TC-024978, TC-024979, TC-024981, TC-024982<br>TC-024991, TC-024994, TC-024997, TC-025000, TC-025003<br>TC-025015 to TC-025019 (5 TCs)<br>TC-025027, TC-025033<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`C-04`

</td>
<td align="left" valign="top">

**The test case accepts several response codes or leaves the expected code open.**<br><br>The definition accepts more than one Response Code (or none) for a step. Without a verified single code the test cannot fail for the right reason; the code must come from BUYPASS or a reference run.<br><br>**Action:** An operation-specific Response Code oracle<br><br>
**Recorded reviews:** `46d80966`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Citi_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 12](<Citi_Proprietary_Defect_Demo_Sheet.md#d12>) · [easy-read card 11](<Citi_Proprietary_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024596** (BR30_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-024596.step1.purchase.json`, `TD-TC-024596.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Expected Response Code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-024596.step1.purchase.json, TD-TC-024596.step2.reversal.json. ⚠️<br><br>**Step 4: Action.** An operation-specific Response Code oracle

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r10"></a>10

</td>
<td align="left" valign="top">

**1 reviewed TC** (2 results)<br>TC-024669 → TD-TC-024669.step1.purchase.json, TD-TC-024669.step2.reversal.json (NEEDS_SME `24360dc1`, NEEDS_SME `48df57dc`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (79):**<br>TC-024670 to TC-024672 (3 TCs)<br>TC-024677 to TC-024684 (8 TCs)<br>TC-024699 to TC-024702 (4 TCs)<br>TC-024707 to TC-024714 (8 TCs)<br>TC-024729 to TC-024732 (4 TCs)<br>TC-024735 to TC-024742 (8 TCs)<br>TC-024779<br>TC-024781 to TC-024784 (4 TCs)<br>TC-024786 to TC-024791 (6 TCs)<br>TC-024796 to TC-024799 (4 TCs)<br>TC-024801 to TC-024806 (6 TCs)<br>TC-024840, TC-024841, TC-024853, TC-024854, TC-024866, TC-024867<br>TC-024928 to TC-024932 (5 TCs)<br>TC-024937 to TC-024941 (5 TCs)<br>TC-024946 to TC-024950 (5 TCs)<br>TC-024997, TC-025000<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`D-16`

</td>
<td align="left" valign="top">

**The follow-on expiry format is stated only for credit, debit and stored value cards.**<br><br>The follow-on step repeats the keyed MMYY expiry, which read as YYMM is not a valid month. ATL105 states the YYMM follow-on format for credit, debit and stored value processing, but not for these card families; the statement is not generalized.<br><br>**Action:** BUYPASS-confirmed follow-on card data format for Citi Proprietary (if YYMM as for credit, debit and stored value: 3207)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15) [AI review]: "followed by the 4 digit Expiration Date (Storage format – YYMM)" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br><br>
**Recorded reviews:** `24360dc1` · `48df57dc`; **NEEDS_SME** 2; confidence `medium` 2<br>**Detailed report:** [technical sheet, AI review](<Citi_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 1](<Citi_Proprietary_Defect_Demo_Sheet.md#d1>) · [easy-read card 3](<Citi_Proprietary_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024669** (BR30_TS3_TC10)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-024669.step1.purchase.json`, `TD-TC-024669.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 -> CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0732 (step 1 keyed MMYY 0732; Table 005=011)` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-024669.step1.purchase.json and TD-TC-024669.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0732) and repeats 0732, which read in the storage format YYMM is month 32 - not a valid month. ATL105 states the YYMM follow-on storage format for credit, debit and stored value processing, but not for proprietary card processing; that statement is not generalized to Citi Proprietary. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed follow-on card data format for Citi Proprietary (if YYMM as for credit, debit and stored value: 3207)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r11"></a>11

</td>
<td align="left" valign="top">

**1 reviewed TC** (7 results)<br>TC-024719 → TD-TC-024719.json (NEEDS_SME `b1cebdb4`, NEEDS_SME `5e31856f`, NEEDS_SME `c5aaeee2`, NEEDS_SME `b50c688a`, NEEDS_SME `e917fdfb`, NEEDS_SME `f53e8445`, NEEDS_SME `0ea356df`)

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
**Recorded reviews:** `b1cebdb4` · `5e31856f` · `c5aaeee2` · `b50c688a` · `e917fdfb` · `f53e8445` · `0ea356df`; **NEEDS_SME** 7; confidence `medium` 7<br>**Detailed report:** [technical sheet, AI review](<Citi_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024719** (BR30_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-024719.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/18; response K-034`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; gating sub-table 18 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-024719.json and its sidecar. The request lacks Table 049 sub-table 18, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Check a returned Table 034 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r12"></a>12

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-024614 → TD-TC-024614.json (NEEDS_SME `6fe5b465`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The Incremental Authorization transaction number is still a client / simulator value.**<br><br>Table 082 carries an awaited client value. A single original request with a provisional value cannot show that the number is unique per terminal or that it is repeated on every follow-on of the series.<br><br>**Action:** Unique TTN per open original IA; retained across its series<br><br>**Specification check:**<br>
**VARINFO-RULE-196** (compendium p.263) [AI review]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=263>)<br><br>
**Recorded reviews:** `6fe5b465`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Citi_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024614** (BR30_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-024614.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 -> Table 082`<br><br>**Step 2: What the test data sends / setup.** `0138; awaiting_client_value` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-024614.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. ⚠️<br><br>**Step 4: Action.** Unique TTN per open original IA; retained across its series

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r13"></a>13

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-024719 → TD-TC-024719.json (NEEDS_SME `ea005f97`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (67):**<br>TC-024720 to TC-024723 (4 TCs)<br>TC-024725 to TC-024745 (21 TCs)<br>TC-024748<br>TC-024795 to TC-024807 (13 TCs)<br>TC-024862 to TC-024872 (11 TCs)<br>TC-024900 to TC-024906 (7 TCs)<br>TC-024945 to TC-024951 (7 TCs)<br>TC-024978, TC-024979, TC-025020<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-01`

</td>
<td align="left" valign="top">

**The expiry format for stored credentials (entry mode 10) is not stated in ATL105.**<br><br>The requests use stored-credential entry mode 10. The only expiry-format rule read (MMYY) is for manually keyed cards and cannot decide the stored-credential layout.<br><br>**Action:** Clarify the expiry format for stored credentials<br><br>**Specification check:**<br>
**ELEM-A-RULE-036** (compendium p.80) [AI review]: "Manually keyed card → expiration date MMYY in No. 12" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=80>)<br><br>
**Recorded reviews:** `ea005f97`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Citi_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 9](<Citi_Proprietary_Defect_Demo_Sheet.md#d9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024719** (BR30_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-024719.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 -> CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0427` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-024719.json. The opened request uses stored-credential entry mode 10, not manual entry. The cited MMYY rule is conditional on manually keyed cards and cannot decide the stored-credential layout. ⚠️<br><br>**Step 4: Action.** Clarify the expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r14"></a>14

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-024818 → TD-TC-024818.step1.auth-only.json, TD-TC-024818.step2.completion.json, TD-TC-024818.step3.totals.json (NEEDS_SME `fe0d1208`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (7):**<br>TC-024831 → TD-TC-024831.step1.auth-only.json, TD-TC-024831.step2.completion.json, TD-TC-024831.step3.totals.json<br>TC-024844 → TD-TC-024844.step1.auth-only.json, TD-TC-024844.step2.completion.json, TD-TC-024844.step3.totals.json<br>TC-024857 → TD-TC-024857.step1.auth-only.json, TD-TC-024857.step2.completion.json, TD-TC-024857.step3.totals.json<br>TC-024870 → TD-TC-024870.step1.auth-only.json, TD-TC-024870.step2.completion.json, TD-TC-024870.step3.totals.json<br>TC-024882 → TD-TC-024882.step1.auth-only.json, TD-TC-024882.step2.completion.json, TD-TC-024882.step3.totals.json<br>TC-024891 → TD-TC-024891.step1.moto-auth-only.json, TD-TC-024891.step2.completion.json, TD-TC-024891.step3.totals.json<br>TC-024904 → TD-TC-024904.step1.moto-auth-only.json, TD-TC-024904.step2.completion.json, TD-TC-024904.step3.totals.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-02`

</td>
<td align="left" valign="top">

**The AO bucket after an Authorization Only flow is not settled.**<br><br>The grand total excludes the AO category, but the rules read do not settle a separate AO bucket after the flow; the arithmetic finding of the same flow is reviewed separately.<br><br>**Action:** Clarify the AO bucket treatment after the flow<br><br>**Specification check:**<br>
**CODE-RULE-053** (compendium p.292) [AI review]: "Grand total excludes AO, SV1, SV3, SV4, HD" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=292>)<br><br>
**Recorded reviews:** `fe0d1208`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Citi_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 11](<Citi_Proprietary_Defect_Demo_Sheet.md#d11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024818** (BR30_TS9_TC10)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-024818.step1.auth-only.json`, `TD-TC-024818.step2.completion.json`, `TD-TC-024818.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 -> AO bucket`<br><br>**Step 2: What the test data sends / setup.** `PR  ` ⚠️<br><br>**Step 3: Conclusion.** Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-024818.step1.auth-only.json, TD-TC-024818.step2.completion.json, TD-TC-024818.step3.totals.json. ⚠️<br><br>**Step 4: Action.** Clarify the AO bucket treatment after the flow

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r15"></a>15

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-024888 → TD-TC-024888.step1.moto-auth-only.json, TD-TC-024888.step2.completion.json (NEEDS_SME `3d375c66`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (9):**<br>TC-024889 → TD-TC-024889.step1.moto-auth-only.json, TD-TC-024889.step2.completion.json<br>TC-024890 → TD-TC-024890.step1.moto-auth-only.json, TD-TC-024890.step2.completion.json<br>TC-024891 → TD-TC-024891.step1.moto-auth-only.json, TD-TC-024891.step2.completion.json, TD-TC-024891.step3.totals.json<br>TC-024894 → TD-TC-024894.step1.moto-auth-only.json, TD-TC-024894.step2.completion.json<br>TC-024901 → TD-TC-024901.step1.moto-auth-only.json, TD-TC-024901.step2.completion.json<br>TC-024902 → TD-TC-024902.step1.moto-auth-only.json, TD-TC-024902.step2.completion.json<br>TC-024903 → TD-TC-024903.step1.moto-auth-only.json, TD-TC-024903.step2.completion.json<br>TC-024904 → TD-TC-024904.step1.moto-auth-only.json, TD-TC-024904.step2.completion.json, TD-TC-024904.step3.totals.json<br>TC-024906 → TD-TC-024906.step1.moto-auth-only.json, TD-TC-024906.step2.completion.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-05`

</td>
<td align="left" valign="top">

**The Mail/Phone completion transaction type needs BUYPASS confirmation.**<br><br>The completion of a Mail/Phone Authorization Only is sent with Transaction Type 6; no rule read decides the completion code, so no other code is substituted.<br><br>**Action:** BUYPASS-confirmed Mail/Phone completion Transaction Type<br><br>
**Recorded reviews:** `3d375c66`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Citi_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 7](<Citi_Proprietary_Defect_Demo_Sheet.md#d7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024888** (BR30_TS15_TC2)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Authorization Only → Mail/Phone Purchase with Sequence Number not matching the original → declined<br>**File:** `TD-TC-024888.step1.moto-auth-only.json`, `TD-TC-024888.step2.completion.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 -> PromptCode`<br><br>**Step 2: What the test data sends / setup.** `6050` ⚠️<br><br>**Step 3: Conclusion.** Opened both Mail/Phone requests and sidecars. The completion step sends Transaction Type 6; the worklist names the completion-code choice as unresolved and no compendium rule read here decides it, so no other code is substituted. Files opened: TD-TC-024888.step1.moto-auth-only.json, TD-TC-024888.step2.completion.json. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed Mail/Phone completion Transaction Type

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r16"></a>16

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-024915 → TD-TC-024915.step1.return.json, TD-TC-024915.step2.totals.json (NEEDS_SME `0bcfbdf8`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (5):**<br>TC-024924 → TD-TC-024924.step1.return.json, TD-TC-024924.step2.totals.json<br>TC-024933 → TD-TC-024933.step1.return.json, TD-TC-024933.step2.totals.json<br>TC-024942 → TD-TC-024942.step1.return.json, TD-TC-024942.step2.totals.json<br>TC-024951 → TD-TC-024951.step1.return.json, TD-TC-024951.step2.totals.json<br>TC-024959 → TD-TC-024959.step1.return.json, TD-TC-024959.step2.totals.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-06`

</td>
<td align="left" valign="top">

**ATL105 does not define the sign of a negative totals amount after a return.**<br><br>A Merchandise Return reduces the dollar total; no signed representation of a negative amount is defined and the sidecars await the device totals.<br><br>**Action:** BUYPASS-confirmed encoding of a negative amount after the return<br><br>**Specification check:**<br>
**CODE-RULE-052** (compendium p.292) [AI review]: "Merchandise Return +count/−amount" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=292>)<br><br>
**Recorded reviews:** `0bcfbdf8`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Citi_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 13](<Citi_Proprietary_Defect_Demo_Sheet.md#d13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024915** (BR30_TS17_TC8)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-024915.step1.return.json`, `TD-TC-024915.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 -> totals`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-024915.step1.return.json, TD-TC-024915.step2.totals.json. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed encoding of a negative amount after the return

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r17"></a>17

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-024607 → TD-TC-024607.step1.purchase.json, TD-TC-024607.step2.reversal.json (NEEDS_SME `eb731652`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`C-05`

</td>
<td align="left" valign="top">

**The requests use another brand's card type.**<br><br>The network's requests use the Appendix E-2b card type of a different program (for example Valero 050 for every proprietary network, BUYPASS fleet 001 for most fleet networks, Certegy 041 for both check networks, Phone 078 for gift cards). ATL105 does not map authorizers to card types, so BUYPASS must confirm the card type of each network.<br><br>**Action:** The Appendix E-2b card type BUYPASS uses for Citi Proprietary<br><br>**Specification check:**<br>
**compendium p.274** [AI review]: "050 Valero Energy Corporation Proprietary" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=274>)<br><br>
**Recorded reviews:** `eb731652`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Citi_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024607** (BR30_TS1_TC11)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-024607.step1.purchase.json`, `TD-TC-024607.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 -> PromptCode -> CardType`<br><br>**Step 2: What the test data sends / setup.** `0050 (050 Valero Energy Corporation Proprietary); card type 050 in 611 of 611 test data files with a financial Prompt Code` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-024607.step1.purchase.json and counted the card types of the network's test data. This is the Citi Proprietary business requirement (Appendix C authorizer 32 Citi Proprietary), but its requests use the card type that Appendix E-2b assigns to '050 Valero Energy Corporation Proprietary'. ATL105 does not map authorizers to card types, so the card type to use must be confirmed by BUYPASS; the validator's 'not 020' expectation is not the answer (reviewed separately). ⚠️<br><br>**Step 4: Action.** The Appendix E-2b card type BUYPASS uses for Citi Proprietary

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r18"></a>18

</td>
<td align="left" valign="top">

**372 TCs** (validator rule `TERMINAL_PLACEHOLDER`)<br>TC-024596 to TC-024601 (6 TCs)<br>TC-024603 to TC-024611 (9 TCs)<br>TC-024613 to TC-024625 (13 TCs)<br>TC-024627 to TC-024633 (7 TCs)<br>TC-024635 to TC-024643 (9 TCs)<br>TC-024645 to TC-024657 (13 TCs)<br>TC-024659 to TC-024663 (5 TCs)<br>TC-024665 to TC-024673 (9 TCs)<br>TC-024675 to TC-024687 (13 TCs)<br>TC-024689 to TC-024693 (5 TCs)<br>TC-024695 to TC-024703 (9 TCs)<br>TC-024705 to TC-024717 (13 TCs)<br>TC-024719 to TC-024723 (5 TCs)<br>TC-024725 to TC-024745 (21 TCs)<br>TC-024748 to TC-024753 (6 TCs)<br>TC-024755 to TC-024763 (9 TCs)<br>TC-024765 to TC-024777 (13 TCs)<br>TC-024779 to TC-024792 (14 TCs)<br>TC-024795 to TC-024807 (13 TCs)<br>TC-024809 to TC-024819 (11 TCs)<br>TC-024821<br>TC-024823 to TC-024832 (10 TCs)<br>TC-024834<br>TC-024836 to TC-024845 (10 TCs)<br>TC-024847<br>TC-024849 to TC-024858 (10 TCs)<br>TC-024860<br>TC-024862 to TC-024872 (11 TCs)<br>TC-024874 to TC-024883 (10 TCs)<br>TC-024885<br>TC-024887 to TC-024892 (6 TCs)<br>TC-024894<br>TC-024896 to TC-024906 (11 TCs)<br>TC-024908 to TC-024915 (8 TCs)<br>TC-024918 to TC-024924 (7 TCs)<br>TC-024927 to TC-024933 (7 TCs)<br>TC-024936 to TC-024942 (7 TCs)<br>TC-024945 to TC-024951 (7 TCs)<br>TC-024953 to TC-024959 (7 TCs)<br>TC-024962, TC-024963, TC-024966, TC-024967, TC-024970, TC-024971<br>TC-024974, TC-024975, TC-024978, TC-024979, TC-024981, TC-024982<br>TC-024985 to TC-024991 (7 TCs)<br>TC-024993, TC-024994, TC-024996, TC-024997, TC-024999, TC-025000<br>TC-025002, TC-025003, TC-025005, TC-025007, TC-025009, TC-025011<br>TC-025013<br>TC-025015 to TC-025020 (6 TCs)<br>TC-025022, TC-025023<br>TC-025026 to TC-025037 (12 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Terminal Identifier is a generated placeholder)<br>`I-01`

</td>
<td align="left" valign="top">

**The Terminal Identifier is a generated placeholder, yet the test cases are marked ready.**<br><br>**What the validator reports:**<br>• The Terminal Identifier is a placeholder: The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.<br><br>**BA explanation:** *"Every request uses a made-up terminal. BUYPASS only accepts terminals it has set up, so these tests cannot run until the real Terminal ID is supplied - and they should not be 'ready' until then."*<br><br>**Expected:** Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.<br><br>**How to check:** merchant_provenance = placeholder; flags MERCHANT_PLACEHOLDER.<br><br>**Action:**<br>• Client / BUYPASS supply the real Terminal Identifier of the merchant's terminal; every step uses it and the Segment 100 length is recalculated.<br>• A test case with a placeholder terminal has a status other than 'ready'.<br>• A regression check flags 'ready' test cases whose merchant is a placeholder.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "The Terminal Identifier must be assigned by and set up at BUYPASS." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code)." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br><br>
**Detailed report:** [technical sheet, Defect 4](<Citi_Proprietary_Defect_Demo_Sheet.md#d4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024596** (BR30_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-024596.step1.purchase.json`, `TD-TC-024596.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-024596.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5532731153382433`**<br>• **Card Discretionary Block Data** = **`31091013174212177710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`** ⚠️<br>• **Variable Information Data Segment (Segment 111)**, Length **`033`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br><br>**Step 2 file: `TD-TC-024596.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5532731153382433`**<br>• **Card Discretionary Block Data** = **`3109`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`VAU6P9`**<br>• **Terminal Identifier** = **`JX41894821001`** ⚠️<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br><br>**What is awaited.** The Terminal Identifier is a placeholder ⚠️<br>• **Where** = `Standard Message Data Segment -> TerminalIdentifier (every step)`<br>• **Actual** = `JX41894821001` ⚠️<br>• **Expected** = Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location.<br><br>**Why:** The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r19"></a>19

</td>
<td align="left" valign="top">

**50 TCs** (validator rule `TOTALS_VERSION_PLACEHOLDER`)<br>TC-024622, TC-024623, TC-024654, TC-024655, TC-024684, TC-024685<br>TC-024714, TC-024715, TC-024742, TC-024743, TC-024774, TC-024775<br>TC-024791, TC-024792, TC-024806, TC-024807, TC-024818, TC-024819<br>TC-024831, TC-024832, TC-024844, TC-024845, TC-024857, TC-024858<br>TC-024870, TC-024871, TC-024882, TC-024883, TC-024891, TC-024892<br>TC-024904, TC-024905, TC-024914, TC-024915, TC-024923, TC-024924<br>TC-024932, TC-024933, TC-024941, TC-024942, TC-024950, TC-024951<br>TC-024958, TC-024959, TC-024963, TC-024967, TC-024971, TC-024975<br>TC-024979, TC-024982<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Totals Request device versions are generated placeholders)<br>`I-05`

</td>
<td align="left" valign="top">

**Totals Request device versions are generated placeholders.**<br><br>**What the validator reports:**<br>• The device version fields of the Totals Request are generated values: ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.<br><br>**Expected:** Use the versions of the certified device that runs the test.<br><br>**How to check:** Hardware/Software/Firmware Version hold random strings.<br><br>**Action:**<br>• Client to supply the versions of the certified device.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.379** (printed 13-46), Element 43 Hardware Version (Chapter 13): "Fixed length of four or eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=379>)<br>
**ATL105 2026-3, PDF p.407** (printed 13-74), Element 96 Software Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=407>)<br>
**ATL105 2026-3, PDF p.377** (printed 13-44), Element 39 Firmware Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=377>)<br><br>
**Detailed report:** [technical sheet, Defect 10](<Citi_Proprietary_Defect_Demo_Sheet.md#d10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024622** (BR30_TS1_TC25)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-024622.step1.purchase.json`, `TD-TC-024622.step2.reversal.json`, `TD-TC-024622.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-024622.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5567289736996235`**<br>• **Card Discretionary Block Data** = **`29041016881459308410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-024622.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5567289736996235`**<br>• **Card Discretionary Block Data** = **`2904`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`PASW2U`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-024622.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`084`** ⚠️<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br><br>**What is awaited.** The device version fields of the Totals Request are generated values ⚠️<br>• **Where** = `TD-TC-024622.step3.totals.json -> Totals Data Segment`<br>• **Actual** = `YKOBJOAW, 6FJW8JGD, FQRX2612` ⚠️<br>• **Expected** = Use the versions of the certified device that runs the test.<br><br>**Why:** ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r20"></a>20

</td>
<td align="left" valign="top">

**373 TCs** (validator rule `KB_DECLARED_STAND_IN`)<br>Reviewed by the AI: TC-024596 (CONFIRMED `3de53c10`), TC-024607 (CONFIRMED `bd62eff0`)<br>TC-024596 to TC-024601 (6 TCs)<br>TC-024603 to TC-024611 (9 TCs)<br>TC-024613 to TC-024625 (13 TCs)<br>TC-024627 to TC-024633 (7 TCs)<br>TC-024635 to TC-024643 (9 TCs)<br>TC-024645 to TC-024657 (13 TCs)<br>TC-024659 to TC-024663 (5 TCs)<br>TC-024665 to TC-024673 (9 TCs)<br>TC-024675 to TC-024687 (13 TCs)<br>TC-024689 to TC-024693 (5 TCs)<br>TC-024695 to TC-024703 (9 TCs)<br>TC-024705 to TC-024717 (13 TCs)<br>TC-024719 to TC-024723 (5 TCs)<br>TC-024725 to TC-024745 (21 TCs)<br>TC-024748 to TC-024753 (6 TCs)<br>TC-024755 to TC-024763 (9 TCs)<br>TC-024765 to TC-024777 (13 TCs)<br>TC-024779 to TC-024792 (14 TCs)<br>TC-024795 to TC-024807 (13 TCs)<br>TC-024809 to TC-024819 (11 TCs)<br>TC-024821<br>TC-024823 to TC-024832 (10 TCs)<br>TC-024834<br>TC-024836 to TC-024845 (10 TCs)<br>TC-024847<br>TC-024849 to TC-024858 (10 TCs)<br>TC-024860<br>TC-024862 to TC-024872 (11 TCs)<br>TC-024874 to TC-024883 (10 TCs)<br>TC-024885<br>TC-024887 to TC-024892 (6 TCs)<br>TC-024894<br>TC-024896 to TC-024906 (11 TCs)<br>TC-024908 to TC-024915 (8 TCs)<br>TC-024918 to TC-024924 (7 TCs)<br>TC-024927 to TC-024933 (7 TCs)<br>TC-024936 to TC-024942 (7 TCs)<br>TC-024945 to TC-024951 (7 TCs)<br>TC-024953 to TC-024959 (7 TCs)<br>TC-024962, TC-024963, TC-024966, TC-024967, TC-024970, TC-024971<br>TC-024974, TC-024975, TC-024978, TC-024979, TC-024981, TC-024982<br>TC-024985 to TC-024991 (7 TCs)<br>TC-024993, TC-024994, TC-024996, TC-024997, TC-024999, TC-025000<br>TC-025002, TC-025003, TC-025005, TC-025007, TC-025009, TC-025011<br>TC-025013<br>TC-025015 to TC-025023 (9 TCs)<br>TC-025026 to TC-025037 (12 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value))<br>`I-12`

</td>
<td align="left" valign="top">

**Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value).**<br><br>**What the validator reports:**<br>• Declared stand-in (awaiting_client_value): Account Number: Declared stand-in: test_data_meta/TD-TC-024596.step1.purchase.meta.json lists AccountNumber = '5532731153382433' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5532731153382433'.<br><br>**Why it matters:** Declared stand-in: test_data_meta/TD-TC-024669.step1.purchase.meta.json lists AccountNumber = '5560943096470838' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560943096470838'.<br><br>**Expected:** Client to supply the value; recalculate the segment length when it is filled in.<br><br>**How to check:** Open the step's test_data_meta/&lt;file&gt;.meta.json: valueSubstitutions lists the field with kind awaiting_client_value; the test case lists it in awaiting_inputs.<br><br>**Action:**<br>• Client to supply the value; recalculate the segment length when it is filled in.<br><br>**AI review:** **CONFIRMED** for TC-024596 (`3de53c10`): Opened TD-TC-024596.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.; **CONFIRMED** for TC-024607 (`bd62eff0`): Opened TD-TC-024607.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.<br><br>
**Detailed report:** [technical sheet, Defect 8](<Citi_Proprietary_Defect_Demo_Sheet.md#d8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024596** (BR30_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-024596.step1.purchase.json`, `TD-TC-024596.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-024596.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5532731153382433`** ⚠️<br>• **Card Discretionary Block Data** = **`31091013174212177710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`033`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br><br>**Step 2 file: `TD-TC-024596.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5532731153382433`**<br>• **Card Discretionary Block Data** = **`3109`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`VAU6P9`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br><br>**What is awaited.** Declared stand-in (awaiting_client_value): Account Number ⚠️<br>• **Where** = `TD-TC-024596.step1.purchase.json -> Standard Message Data Segment -> AccountNumber`<br>• **Actual** = `5532731153382433` ⚠️<br>• **Expected** = Client to supply the value; recalculate the segment length when it is filled in.<br><br>**Why:** Declared stand-in: test_data_meta/TD-TC-024596.step1.purchase.meta.json lists AccountNumber = '5532731153382433' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5532731153382433'.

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

**Test case:** **TC-024596** (BR30_TS1_TC1), the BR's first happy path<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-024596.step1.purchase.json`, `TD-TC-024596.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-024596.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5532731153382433`**<br>• **Card Discretionary Block Data** = **`31091013174212177710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`033`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br><br>**Step 2 file: `TD-TC-024596.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5532731153382433`**<br>• **Card Discretionary Block Data** = **`3109`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`VAU6P9`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br><br>**Why it cannot run yet.**<br>• `status` = `pending_sme`; `scenario_status` = `unconfirmed`; `requires_sme` = `true` ⚠️<br>• Open SME questions for scenario `BR30_TS1`: `Q-network-txn_category-CITI-AT-PROPRIETARY-PURCHASE` (pair `network-txn_category`: *Citi (Proprietary)* × *Purchase/Capture*); `Q-program-txn_category-PROPRIETARY-PURCHASE` (pair `program-txn_category`: *Proprietary* × *Purchase/Capture*) and 1 more ⚠️<br>• Awaiting: *"Terminal Identifier of merchant M01 registered with the host (merchants.json terminal_id); JX41894821001 is a same-layout generated value"* ⚠️<br>• Awaiting: *"step 1: 100 Account Number - awaiting a client-supplied value"* ⚠️<br>• Awaiting: *"step 1: 100 Card Discretionary Block Data - data read from the card (p.371) of the client's test card, together with its Account Number"* ⚠️<br>• Awaiting: *"step 2: 100 Account Number - awaiting a client-supplied value"* ⚠️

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

**2 reviewed TCs**<br>TC-024607 → TD-TC-024607.step1.purchase.json, TD-TC-024607.step2.reversal.json (REJECTED `78b4cdea`)<br>TC-024596 → TD-TC-024596.step1.purchase.json, TD-TC-024596.step2.reversal.json (REJECTED `435d763d`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (369):**<br>TC-024597 to TC-024601 (5 TCs)<br>TC-024603 to TC-024606 (4 TCs)<br>TC-024608 to TC-024611 (4 TCs)<br>TC-024613 to TC-024625 (13 TCs)<br>TC-024627 to TC-024633 (7 TCs)<br>TC-024635 to TC-024643 (9 TCs)<br>TC-024645 to TC-024657 (13 TCs)<br>TC-024659 to TC-024663 (5 TCs)<br>TC-024665 to TC-024673 (9 TCs)<br>TC-024675 to TC-024687 (13 TCs)<br>TC-024689 to TC-024693 (5 TCs)<br>TC-024695 to TC-024703 (9 TCs)<br>TC-024705 to TC-024717 (13 TCs)<br>TC-024719 to TC-024723 (5 TCs)<br>TC-024725 to TC-024745 (21 TCs)<br>TC-024748 to TC-024753 (6 TCs)<br>TC-024755 to TC-024763 (9 TCs)<br>TC-024765 to TC-024777 (13 TCs)<br>TC-024779 to TC-024792 (14 TCs)<br>TC-024795 to TC-024807 (13 TCs)<br>TC-024809 to TC-024819 (11 TCs)<br>TC-024821<br>TC-024823 to TC-024832 (10 TCs)<br>TC-024834<br>TC-024836 to TC-024845 (10 TCs)<br>TC-024847<br>TC-024849 to TC-024858 (10 TCs)<br>TC-024860<br>TC-024862 to TC-024872 (11 TCs)<br>TC-024874 to TC-024883 (10 TCs)<br>TC-024885<br>TC-024887 to TC-024892 (6 TCs)<br>TC-024894<br>TC-024896 to TC-024906 (11 TCs)<br>TC-024908 to TC-024915 (8 TCs)<br>TC-024918 to TC-024924 (7 TCs)<br>TC-024927 to TC-024933 (7 TCs)<br>TC-024936 to TC-024942 (7 TCs)<br>TC-024945 to TC-024951 (7 TCs)<br>TC-024953 to TC-024959 (7 TCs)<br>TC-024962, TC-024963, TC-024966, TC-024967, TC-024970, TC-024971<br>TC-024974, TC-024975, TC-024978, TC-024979, TC-024981, TC-024982<br>TC-024985 to TC-024991 (7 TCs)<br>TC-024993, TC-024994, TC-024996, TC-024997, TC-024999, TC-025000<br>TC-025002, TC-025003, TC-025005, TC-025007, TC-025009, TC-025011<br>TC-025013<br>TC-025015 to TC-025021 (7 TCs)<br>TC-025026 to TC-025037 (12 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-09`, `D-11`

</td>
<td align="left" valign="top">

**The card type belongs to this card family; 020 Credit is not required.**<br><br>The validator expects Prompt Code card type 020 (Credit) on every request; Appendix E-2b lists the sent card type in the network's own card family (debit, EBT, fleet, proprietary, stored value, check, loyalty).<br><br>**Conclusion:** An Appendix E-2b financial card type of the proprietary card family (050 is listed as '050 Valero Energy Corporation Proprietary'); not 020 Credit<br><br>**Specification check:**<br>
**compendium p.274** [AI review]: "050 Valero Energy Corporation Proprietary" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=274>)<br><br>
**Recorded reviews:** `78b4cdea` · `435d763d`; **REJECTED** 2; confidence `high` 2<br>**Detailed report:** [technical sheet, AI review](<Citi_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 2](<Citi_Proprietary_Defect_Demo_Sheet.md#d2>) · [technical sheet, Defect 5](<Citi_Proprietary_Defect_Demo_Sheet.md#d5>) · [easy-read card 4](<Citi_Proprietary_Defect_Sheet_Easy_Read.md#p4>) · [easy-read card 7](<Citi_Proprietary_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024607** (BR30_TS1_TC11)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-024607.step1.purchase.json`, `TD-TC-024607.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 -> PromptCode -> CardType`<br><br>**Step 2: What the test data sends / setup.** `0050 (card type 050)` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-024607.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a Citi Proprietary test and Appendix E-2b lists 050 as a financial Prompt Code card type of the proprietary card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** An Appendix E-2b financial card type of the proprietary card family (050 is listed as '050 Valero Energy Corporation Proprietary'); not 020 Credit

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r24"></a>24

</td>
<td align="left" valign="top">

**2 reviewed TCs**<br>TC-024729 → TD-TC-024729.step1.purchase.json, TD-TC-024729.step2.reversal.json (REJECTED `89a48e4d`)<br>TC-024719 → TD-TC-024719.json (REJECTED `a452d2a6`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (66):**<br>TC-024720 to TC-024723 (4 TCs)<br>TC-024725 to TC-024728 (4 TCs)<br>TC-024730 to TC-024745 (16 TCs)<br>TC-024748<br>TC-024795 to TC-024807 (13 TCs)<br>TC-024862 to TC-024872 (11 TCs)<br>TC-024900 to TC-024906 (7 TCs)<br>TC-024945 to TC-024951 (7 TCs)<br>TC-024978, TC-024979, TC-025020<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-09`, `D-11`

</td>
<td align="left" valign="top">

**The MasterCard MIT/CIT table is not required for this card brand.**<br><br>The credential-on-file requests already send Table 032/08 and Table 049/02; the only missing item the validator names is Table 056 sub-table 09, which ATL105 describes for the MasterCard card type.<br><br>**Conclusion:** No Table 056 sub-table 09 for a Citi Proprietary card; the COF indicators 032/08 and 049/02 are sent<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.142** (printed 10-65) [AI review]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=142>)<br><br>
**Recorded reviews:** `89a48e4d` · `a452d2a6`; **REJECTED** 2; confidence `high` 2<br>**Detailed report:** [technical sheet, AI review](<Citi_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 5](<Citi_Proprietary_Defect_Demo_Sheet.md#d5>) · [technical sheet, Defect 2](<Citi_Proprietary_Defect_Demo_Sheet.md#d2>) · [easy-read card 5](<Citi_Proprietary_Defect_Sheet_Easy_Read.md#p5>) · [easy-read card 8](<Citi_Proprietary_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024729** (BR30_TS5_TC10)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-024729.step1.purchase.json`, `TD-TC-024729.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 1 Segment 111 -> Table 056 sub-table 09`<br><br>**Step 2: What the test data sends / setup.** `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-024729.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a Citi Proprietary test.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** No Table 056 sub-table 09 for a Citi Proprietary card; the COF indicators 032/08 and 049/02 are sent

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r25"></a>25

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-024623 → TD-TC-024623.step1.purchase.json, TD-TC-024623.step2.totals.json (REJECTED `ae3fc620`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (41):**<br>TC-024655, TC-024685, TC-024715, TC-024743, TC-024775, TC-024792<br>TC-024807, TC-024818, TC-024819, TC-024831, TC-024832, TC-024844<br>TC-024845, TC-024857, TC-024858, TC-024870, TC-024871, TC-024882<br>TC-024883, TC-024891, TC-024892, TC-024904, TC-024905, TC-024914<br>TC-024915, TC-024923, TC-024924, TC-024932, TC-024933, TC-024941<br>TC-024942, TC-024950, TC-024951, TC-024958, TC-024959, TC-024963<br>TC-024967, TC-024971, TC-024975, TC-024979, TC-024982<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-11`

</td>
<td align="left" valign="top">

**The totals card label matches this card family; the CC bucket does not apply.**<br><br>The validator expects the CC bucket of a MasterCard Credit card on every Totals Request; Section 9.2 lists the category that the reviewed label names (AO, TE, DS, DB, FL, PR, CK, EF).<br><br>**Conclusion:** 'PR' (Section 9.2 category of this flow), as sent<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.69** (printed 9-7) [AI review]: "PR Proprietary" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=69>)<br><br>
**Recorded reviews:** `ae3fc620`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<Citi_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 5](<Citi_Proprietary_Defect_Demo_Sheet.md#d5>) · [easy-read card 9](<Citi_Proprietary_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024623** (BR30_TS1_TC26)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-024623.step1.purchase.json`, `TD-TC-024623.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 105 -> CardLabel`<br><br>**Step 2: What the test data sends / setup.** `'PR'` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-024623.step1.purchase.json, TD-TC-024623.step2.totals.json. The totals request (line 20) uses the 'PR' category and proprietary card transactions, which Section 9.2 groups under 'PR'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** 'PR' (Section 9.2 category of this flow), as sent

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r26"></a>26

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-024608 → TD-TC-024608.step1.purchase.json, TD-TC-024608.step2.reversal.json (REJECTED `b3be72f2`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (30):**<br>TC-024610 → TD-TC-024610.step1.purchase.json, TD-TC-024610.step2.timeout-reversal.json<br>TC-024640 → TD-TC-024640.step1.purchase.json, TD-TC-024640.step2.reversal.json<br>TC-024642 → TD-TC-024642.step1.purchase.json, TD-TC-024642.step2.timeout-reversal.json<br>TC-024670 → TD-TC-024670.step1.purchase.json, TD-TC-024670.step2.reversal.json<br>TC-024672 → TD-TC-024672.step1.purchase.json, TD-TC-024672.step2.timeout-reversal.json<br>TC-024700 → TD-TC-024700.step1.purchase.json, TD-TC-024700.step2.reversal.json<br>TC-024702 → TD-TC-024702.step1.purchase.json, TD-TC-024702.step2.timeout-reversal.json<br>TC-024730 → TD-TC-024730.step1.purchase.json, TD-TC-024730.step2.reversal.json<br>TC-024732 → TD-TC-024732.step1.purchase.json, TD-TC-024732.step2.timeout-reversal.json<br>TC-024760 → TD-TC-024760.step1.purchase.json, TD-TC-024760.step2.reversal.json<br>TC-024762 → TD-TC-024762.step1.purchase.json, TD-TC-024762.step2.timeout-reversal.json<br>TC-024782 → TD-TC-024782.step1.moto-purchase.json, TD-TC-024782.step2.moto-reversal.json<br>TC-024784 → TD-TC-024784.step1.moto-purchase.json, TD-TC-024784.step2.timeout-reversal.json<br>TC-024797 → TD-TC-024797.step1.moto-purchase.json, TD-TC-024797.step2.moto-reversal.json<br>TC-024799 → TD-TC-024799.step1.moto-purchase.json, TD-TC-024799.step2.timeout-reversal.json<br>TC-024812 → TD-TC-024812.step1.auth-only.json, TD-TC-024812.step2.completion.json<br>TC-024825 → TD-TC-024825.step1.auth-only.json, TD-TC-024825.step2.completion.json<br>TC-024838 → TD-TC-024838.step1.auth-only.json, TD-TC-024838.step2.completion.json<br>TC-024851 → TD-TC-024851.step1.auth-only.json, TD-TC-024851.step2.completion.json<br>TC-024864 → TD-TC-024864.step1.auth-only.json, TD-TC-024864.step2.completion.json<br>TC-024876 → TD-TC-024876.step1.auth-only.json, TD-TC-024876.step2.completion.json<br>TC-024889 → TD-TC-024889.step1.moto-auth-only.json, TD-TC-024889.step2.completion.json<br>TC-024902 → TD-TC-024902.step1.moto-auth-only.json, TD-TC-024902.step2.completion.json<br>TC-024911 → TD-TC-024911.step1.return.json, TD-TC-024911.step2.void-return.json<br>TC-024920 → TD-TC-024920.step1.return.json, TD-TC-024920.step2.void-return.json<br>TC-024929 → TD-TC-024929.step1.return.json, TD-TC-024929.step2.void-return.json<br>TC-024938 → TD-TC-024938.step1.return.json, TD-TC-024938.step2.void-return.json<br>TC-024947 → TD-TC-024947.step1.return.json, TD-TC-024947.step2.void-return.json<br>TC-024955 → TD-TC-024955.step1.return.json, TD-TC-024955.step2.void-return.json<br>TC-025021 → TD-TC-025021.json

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`C-07`

</td>
<td align="left" valign="top">

**The 'different terminal' is an environment value, not a test-data defect.**<br><br>The second terminal of a different-terminal test is generated; the recorded BA/dev decision classes it as an environment value assigned by BUYPASS. Where Segment 100 is deliberately omitted there is no terminal at all.<br><br>**Conclusion:** A second terminal assigned and set up by BUYPASS for execution<br><br>
**Recorded reviews:** `b3be72f2`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<Citi_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 6](<Citi_Proprietary_Defect_Demo_Sheet.md#d6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024608** (BR30_TS1_TC12)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-024608.step1.purchase.json`, `TD-TC-024608.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 -> TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1 JX41894821001)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened TD-TC-024608.step1.purchase.json, TD-TC-024608.step2.reversal.json and their sidecars. The different-terminal step deliberately uses a second generated Terminal Identifier (JX41894821002); the recorded BA/dev decision for C-07 classes this generated terminal as an environment value that BUYPASS assigns at execution, not a test-data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** A second terminal assigned and set up by BUYPASS for execution

</td>
</tr>
</tbody>
</table>
