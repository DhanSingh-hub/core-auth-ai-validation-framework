# Run Set 27-11-2026: Defect Sheet (BR42 Bank of America PayPoint Debit, ATL105 2026-4)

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

[`65_BR_dump_27_11\bank_of_america_paypoint_debit\test_cases\test_cases.jsonl`](<../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl>) (253 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

[`65_BR_dump_27_11\bank_of_america_paypoint_debit\test_data`](<../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data>) (453 files)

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

`atl105-full-generated-ef2f2fd8b9` (business requirement **BR42**, Debit card family; generator run `20261127T140204857886Z`, state `CANDIDATE`, dimension mapping `candidate`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

[Bank_of_America_PayPoint_Debit_Defect_Demo_Sheet.md](<Bank_of_America_PayPoint_Debit_Defect_Demo_Sheet.md>) (technical sheet) · [Bank_of_America_PayPoint_Debit_Defect_Sheet_Easy_Read.md](<Bank_of_America_PayPoint_Debit_Defect_Sheet_Easy_Read.md>) (easy-read sheet)

</td>
</tr>
<tr>
<td align="left" valign="top">

Validation

</td>
<td align="left" valign="top">

`atl105_kb.py validate-run`, run key `bank_of_america_paypoint_debit:main:20261130-173021-ccbf35`: FAIL 253; AI review: 17 recorded results (COMPLIANT 5 · REJECTED 5 · NEEDS_SME 4 · CONFIRMED 3); `finalize` citation problems: 0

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

3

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

4-6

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

7-14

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

15-19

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

**Coverage of the main report:** every section of [Bank_of_America_PayPoint_Debit_Defect_Demo_Sheet.md](<Bank_of_America_PayPoint_Debit_Defect_Demo_Sheet.md>) and every card of [Bank_of_America_PayPoint_Debit_Defect_Sheet_Easy_Read.md](<Bank_of_America_PayPoint_Debit_Defect_Sheet_Easy_Read.md>) has a row here.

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

§ Purpose and scope: readiness of the 253 TCs (253 `pending_sme`)

</td>
<td align="left" valign="top">

14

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

13

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 1: Other negative tests that break a second rule besides the one under test (`D-09`; 74 TCs)

</td>
<td align="left" valign="top">

2, 16

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 2: Totals Request does not match the transactions of the flow (`D-01`; 12 TCs)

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

19

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 4: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready (`I-01`; 252 TCs)

</td>
<td align="left" valign="top">

11

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 5: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) (`D-11`; 179 TCs)

</td>
<td align="left" valign="top">

16-17

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 6: 'Different terminal' negative tests use a terminal BUYPASS does not know (`C-07`; 21 TCs)

</td>
<td align="left" valign="top">

18

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 7: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (`I-12`; 253 TCs)

</td>
<td align="left" valign="top">

13

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 8: Totals Request device versions are generated placeholders (`I-05`; 32 TCs)

</td>
<td align="left" valign="top">

12

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 9: Totals: Authorization Only (AO) bucket after the flow (`S-02`; 4 TCs)

</td>
<td align="left" valign="top">

9

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 10: Expected Response Code not stated for a step, or several codes accepted (`C-04`; 96 TCs)

</td>
<td align="left" valign="top">

7

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 11: Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts (`S-06`; 4 TCs)

</td>
<td align="left" valign="top">

10

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 12: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (`Q-03`; 17 TCs)

</td>
<td align="left" valign="top">

3

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Not defects (shown so they are not raised again)

</td>
<td align="left" valign="top">

No defect row: 1 × Information, 3 × Intended violation of a negative test (correct) in the sheet's examples; validator groups `INFO` 145 TC findings, `N-01` 45 TC findings (N-01 = intended violation of a negative test, INFO = information, V-01 = rule not applicable)

</td>
</tr>
<tr>
<td align="left" valign="top">

§ AI review (Copilot): 17 recorded results

</td>
<td align="left" valign="top">

COMPLIANT 5 (no defect; listed in the technical sheet); REJECTED 5 (rows 16-19); NEEDS_SME 4 (rows 7-10); CONFIRMED 3 (rows 1, 13)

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

16

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 3: Table 005 value is not valid (Other negative tests that break a second rule besides the one under test) (`D-09`)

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

16

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 5: Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) (`D-11`)

</td>
<td align="left" valign="top">

17

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 6: Expected Response Code not stated for a step, or several codes accepted (`C-04`)

</td>
<td align="left" valign="top">

7

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 7: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (`Q-03`)

</td>
<td align="left" valign="top">

3

</td>
</tr>
<tr>
<td align="left" valign="top">

Generator coverage report (`test_cases\coverage_report.json`)

</td>
<td align="left" valign="top">

4-6

</td>
</tr>
<tr>
<td align="left" valign="top">

Scenario mapping and SME questions (`requirements_scenarios\`)

</td>
<td align="left" valign="top">

14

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

**12 TCs**<br>TC-029491 → TD-TC-029491.step1.auth-only.json, TD-TC-029491.step2.completion.json, TD-TC-029491.step3.totals.json<br>TC-029492 → TD-TC-029492.step1.auth-only.json, TD-TC-029492.step2.totals.json<br>TC-029530 → TD-TC-029530.step1.auth-only.json, TD-TC-029530.step2.completion.json, TD-TC-029530.step3.totals.json<br>TC-029531 → TD-TC-029531.step1.auth-only.json, TD-TC-029531.step2.totals.json<br>TC-029565 → TD-TC-029565.step1.auth-only.json, TD-TC-029565.step2.completion.json, TD-TC-029565.step3.totals.json<br>TC-029566 → TD-TC-029566.step1.auth-only.json, TD-TC-029566.step2.totals.json<br>TC-029600 → TD-TC-029600.step1.auth-only.json, TD-TC-029600.step2.completion.json, TD-TC-029600.step3.totals.json<br>TC-029601 → TD-TC-029601.step1.auth-only.json, TD-TC-029601.step2.totals.json<br>TC-029613 → TD-TC-029613.step1.return.json, TD-TC-029613.step2.void-return.json, TD-TC-029613.step3.totals.json<br>TC-029622 → TD-TC-029622.step1.return.json, TD-TC-029622.step2.void-return.json, TD-TC-029622.step3.totals.json<br>TC-029631 → TD-TC-029631.step1.return.json, TD-TC-029631.step2.void-return.json, TD-TC-029631.step3.totals.json<br>TC-029640 → TD-TC-029640.step1.return.json, TD-TC-029640.step2.void-return.json, TD-TC-029640.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(The final totals do not add up the approved transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**The final totals do not add up the approved transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Why (AI review):** Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation.<br><br>**Review:** ❌ confirmed by the AI review on TC-029491 (result `c5bf58e7`, high confidence); the other 11 listed TCs carry the same validator finding and were not reviewed one by one.<br><br>**Fix:** count 00001, amount 00001500, grand total 00001500 for this flow<br><br>**Specification check:**<br>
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
**Detailed report:** [easy-read card 1](<Bank_of_America_PayPoint_Debit_Defect_Sheet_Easy_Read.md#p1>) · [technical sheet, Defect 2](<Bank_of_America_PayPoint_Debit_Defect_Demo_Sheet.md#d2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029491** (BR42_TS5_TC26)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-029491.step1.auth-only.json`, `TD-TC-029491.step2.completion.json`, `TD-TC-029491.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-029491.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5567528183785256`**<br>• **Card Discretionary Block Data** = **`31021018593928618810`**<br>• **Encrypted PIN Block Data** = `CED761…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-029491.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5567528183785256`**<br>• **Card Discretionary Block Data** = **`3102`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`FQYKRC`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-029491.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Card Label** = **`DB  `**<br>• **Card Type Total Count** = **`00001`** ✅ (matches the expected value)<br>• **Card Type Total Amount** = **`00000000`** ❌<br>• **Grand Total** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-029491.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step3.totals.json#L5) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r2"></a>2

</td>
<td align="left" valign="top">

**1 TC**<br>TC-029695 → TD-TC-029695.json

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
**Detailed report:** [easy-read card 3](<Bank_of_America_PayPoint_Debit_Defect_Sheet_Easy_Read.md#p3>) · [technical sheet, Defect 1](<Bank_of_America_PayPoint_Debit_Defect_Demo_Sheet.md#d1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029695** (BR42_TS13_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Product Code sent empty → declined"*<br>**Goal:** Required field Product Code sent empty<br>**File:** `TD-TC-029695.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `120`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `E` + `011`<br>• **Account Number** = **`5561919731151727`**<br>• **Card Discretionary Block Data** = **`32121018363582023610`**<br>• **Encrypted PIN Block Data** = `5A7A40…` (36 characters)<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `026`.** ⚠️<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What the checker reports.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Check by hand:** step 1, [TD-TC-029695.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029695.json#L27) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r3"></a>3

</td>
<td align="left" valign="top">

**17 TCs**<br>TC-029463 → TD-TC-029463.json<br>TC-029471 → TD-TC-029471.json<br>TC-029481 → TD-TC-029481.json<br>TC-029502 → TD-TC-029502.json<br>TC-029510 → TD-TC-029510.json<br>TC-029520 → TD-TC-029520.json<br>TC-029537 → TD-TC-029537.json<br>TC-029545 → TD-TC-029545.json<br>TC-029555 → TD-TC-029555.json<br>TC-029572 → TD-TC-029572.json<br>TC-029580 → TD-TC-029580.json<br>TC-029590 → TD-TC-029590.json<br>TC-029694 → TD-TC-029694.json<br>TC-029695 → TD-TC-029695.json<br>TC-029696 → TD-TC-029696.json<br>TC-029698 → TD-TC-029698.json<br>TC-029700 → TD-TC-029700.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 quote cited in the test case is not word for word on its page)<br>`Q-03`

</td>
<td align="left" valign="top">

**The ATL105 quote cited in the test case is not word for word on its page.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [easy-read card 7](<Bank_of_America_PayPoint_Debit_Defect_Sheet_Easy_Read.md#p7>) · [technical sheet, Defect 12](<Bank_of_America_PayPoint_Debit_Defect_Demo_Sheet.md#d12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029463** (BR42_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved"*<br>**Goal:** Happy path: Authorization Only approved<br>**File:** `TD-TC-029463.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5560850280557462`**<br>• **Card Discretionary Block Data** = **`27071014156636637310`**<br>• **Encrypted PIN Block Data** = `1B23A1…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What the checker reports.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[8]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 68](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L68)) → `spec_basis[8]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r4"></a>4

</td>
<td align="left" valign="top">

**No TC exists** for these codes<br>Source: `bank_of_america_paypoint_debit\test_cases\coverage_report.json` →<br>• `dimension_codes.transaction_type.missing` = `4`, `5`<br>• `dimension_codes.card_type.missing` = `012`, `013`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(spec values never tested)

</td>
<td align="left" valign="top">

**Transaction types `4`, `5` and card types `012`, `013` are expected but never used by a positive test case.**<br><br>The generator's own coverage report lists, per dimension, the codes it **expects** for this BR and the codes that appear **in a positive** test:<br>• **Transaction types** (Appendix G, compendium p.276): expects 6, positive tests use 4; missing: **`4`** = *Customer-activated Purchase/Capture Customer-activated purchase completion*; **`5`** = *Customer-activated Authorization Only Customer-activated authorization only (no draft capture)*<br>• **Card types** (Appendix E-2b, compendium p.274): expects 3, positive tests use 1; missing: **`012`** = *Debit saving Debit*; **`013`** = *Debit ACH Debit*<br><br>**Effect:** if the host mishandles these values, no positive test of this BR would catch it.<br><br>**Fix:** add at least one happy-path TC per missing code, or record an SME decision that the code is out of scope for this BR.

</td>
<td align="left" valign="top">

**Reference test case:** **TC-029388** (BR42_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Why this one:** it is the BR's first happy path; a test for a missing code would be this message with only that code changed.<br>**File:** `TD-TC-029388.step1.purchase.json`, `TD-TC-029388.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-029388.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5560883614602423`**<br>• **Card Discretionary Block Data** = **`27101019826397639110`**<br>• **Encrypted PIN Block Data** = `A1CB1D…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`033`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br><br>**Step 2 file: `TD-TC-029388.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5560883614602423`**<br>• **Card Discretionary Block Data** = **`2710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`VGVYZZ`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br><br>**What is missing.** no positive TC uses transaction types `4`, `5` (coverage report `in_a_positive` = `0`, `3`, `7`, `E`); no positive TC uses card types `012`, `013` (coverage report `in_a_positive` = `011`) ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r5"></a>5

</td>
<td align="left" valign="top">

**48 scenarios with no test cases** (no TD files exist)<br>• 16 × `@SUPERMARKET-ATTENDED`<br>• 16 × `@MAIL_ORDER-ATTENDED`<br>• 16 × `@UTILITIES-ATTENDED`<br>Source: `bank_of_america_paypoint_debit\test_cases\coverage_report.json` → `scenarios.without_test_cases`; `skips_by_reason`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(scenarios deferred / skipped)

</td>
<td align="left" valign="top">

**48 of the 88 planned scenarios (55%) produced no test cases.**<br><br>A **scenario** is a combination of card program, transaction, entry mode and merchant context. The generator planned **88** for this BR and built test cases for **40**.<br><br>**Why the others are missing:**<br>• **16 scenarios**: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **16 scenarios**: *"deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **16 scenarios**: *"deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br><br>**Effect:** whole merchant contexts are untested until the SME decides.<br><br>**Fix:** get the SME decision on the deferred contexts, then regenerate.

</td>
<td align="left" valign="top">

**Example scenario (no test data):** **`TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED`**<br><br>**Step 1: Is there a TC?** No. The coverage report lists it under `scenarios.without_test_cases`, so no `TD-TC-…json` file exists.<br><br>**Step 2: Why not?** The coverage report gives the reason: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*.<br><br>**Step 3: Action.** The SME decides on the context → the generator regenerates → TCs and TDs are created.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r6"></a>6

</td>
<td align="left" valign="top">

**All 253 TCs** (rules are only checked inside other tests)<br>Source: `bank_of_america_paypoint_debit\test_cases\coverage_report.json` → `rules`:<br>• `linked_request_rules` = **189**<br>• `tested_by_own_test_case` = **0**<br>• `referenced_on_happy_paths` = **189**<br>• `response_check_rules` = **9**

</td>
<td align="left" valign="top">

**Coverage gap**<br>(no dedicated test per spec rule)

</td>
<td align="left" valign="top">

**None of the 189 request rules has its own dedicated test case.**<br><br>The generator linked **189** spec rules to the request messages of this BR. `referenced_on_happy_paths` = 189: they are checked as side conditions inside happy-path tests, and `tested_by_own_test_case` = **0**. This BR has 74 negative / boundary TCs (`negative_share` = 0.292).<br><br>**Effect:** a happy path proves that a correct message is accepted; it does not prove that a wrong one is rejected.<br><br>**Fix:** treat the rule coverage as indirect only, and add focused negative TCs for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry), each breaking **one** rule.

</td>
<td align="left" valign="top">

**Example test case:** **TC-029388** (BR42_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**File:** `TD-TC-029388.step1.purchase.json`, `TD-TC-029388.step2.reversal.json`<br><br>**Step 1: What the TC carries.** **13 `rule_checks`**, for example:<br>• **`LEG-TXN-TYPE`**: Prompt Code positions 1-1 must be in `0` (*Appendix G Transaction Type of the leg (element 78 p.400-401)*); sent `0` ✅<br>• **`LEG-CARD-TYPE`**: Prompt Code positions 2-4 must be in `011` (*Appendix E card type (element 78 p.400-401)*); sent `011` ✅<br>• **`LEG-ENTRY-MODE`**: Table 005 positions 1-2 must be in `90` (*Appendix J PAN Entry Mode (Table 005 positions 1-2, p.638; follow-on 90 → 02)*); sent `90` ✅<br><br>**Step 2: What this proves.** Only that a **correct** value is accepted.<br><br>**Step 3: What is missing.** The coverage report counts `tested_by_own_test_case` = 0: no TC was built to break one of these rules on its own and expect the decline.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r7"></a>7

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-029388 → TD-TC-029388.step1.purchase.json, TD-TC-029388.step2.reversal.json (NEEDS_SME `fdf47a62`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (95):**<br>TC-029396 to TC-029398 (3 TCs)<br>TC-029400 to TC-029403 (4 TCs)<br>TC-029414 to TC-029416 (3 TCs)<br>TC-029418 to TC-029421 (4 TCs)<br>TC-029432 to TC-029434 (3 TCs)<br>TC-029436 to TC-029439 (4 TCs)<br>TC-029450 to TC-029452 (3 TCs)<br>TC-029454 to TC-029457 (4 TCs)<br>TC-029461, TC-029483, TC-029485, TC-029486, TC-029489, TC-029490<br>TC-029501, TC-029522, TC-029524, TC-029525, TC-029528, TC-029529<br>TC-029557, TC-029559, TC-029560, TC-029563, TC-029564, TC-029592<br>TC-029594, TC-029595, TC-029598, TC-029599<br>TC-029607 to TC-029614 (8 TCs)<br>TC-029617 to TC-029623 (7 TCs)<br>TC-029626 to TC-029632 (7 TCs)<br>TC-029635 to TC-029641 (7 TCs)<br>TC-029644, TC-029645, TC-029648, TC-029649, TC-029652, TC-029653<br>TC-029656, TC-029657, TC-029669, TC-029671, TC-029673, TC-029675<br>TC-029684 to TC-029687 (4 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`C-04`

</td>
<td align="left" valign="top">

**The test case accepts several response codes or leaves the expected code open.**<br><br>The definition accepts more than one Response Code (or none) for a step. Without a verified single code the test cannot fail for the right reason; the code must come from BUYPASS or a reference run.<br><br>**Action:** An operation-specific Response Code oracle<br><br>
**Recorded reviews:** `fdf47a62`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Bank_of_America_PayPoint_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 10](<Bank_of_America_PayPoint_Debit_Defect_Demo_Sheet.md#d10>) · [easy-read card 6](<Bank_of_America_PayPoint_Debit_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029388** (BR42_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-029388.step1.purchase.json`, `TD-TC-029388.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Expected Response Code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-029388.step1.purchase.json, TD-TC-029388.step2.reversal.json. ⚠️<br><br>**Step 4: Action.** An operation-specific Response Code oracle

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r8"></a>8

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-029395 → TD-TC-029395.json (NEEDS_SME `71a665f1`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The Incremental Authorization transaction number is still a client / simulator value.**<br><br>Table 082 carries an awaited client value. A single original request with a provisional value cannot show that the number is unique per terminal or that it is repeated on every follow-on of the series.<br><br>**Action:** Unique TTN per open original IA; retained across its series<br><br>**Specification check:**<br>
**VARINFO-RULE-196** (compendium p.263) [AI review]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=263>)<br><br>
**Recorded reviews:** `71a665f1`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Bank_of_America_PayPoint_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029395** (BR42_TS1_TC8)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-029395.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 -> Table 082`<br><br>**Step 2: What the test data sends / setup.** `5410; awaiting_client_value` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-029395.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. ⚠️<br><br>**Step 4: Action.** Unique TTN per open original IA; retained across its series

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r9"></a>9

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-029491 → TD-TC-029491.step1.auth-only.json, TD-TC-029491.step2.completion.json, TD-TC-029491.step3.totals.json (NEEDS_SME `8b22be4e`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (3):**<br>TC-029530 → TD-TC-029530.step1.auth-only.json, TD-TC-029530.step2.completion.json, TD-TC-029530.step3.totals.json<br>TC-029565 → TD-TC-029565.step1.auth-only.json, TD-TC-029565.step2.completion.json, TD-TC-029565.step3.totals.json<br>TC-029600 → TD-TC-029600.step1.auth-only.json, TD-TC-029600.step2.completion.json, TD-TC-029600.step3.totals.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-02`

</td>
<td align="left" valign="top">

**The AO bucket after an Authorization Only flow is not settled.**<br><br>The grand total excludes the AO category, but the rules read do not settle a separate AO bucket after the flow; the arithmetic finding of the same flow is reviewed separately.<br><br>**Action:** Clarify the AO bucket treatment after the flow<br><br>**Specification check:**<br>
**CODE-RULE-053** (compendium p.292) [AI review]: "Grand total excludes AO, SV1, SV3, SV4, HD" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=292>)<br><br>
**Recorded reviews:** `8b22be4e`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Bank_of_America_PayPoint_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 9](<Bank_of_America_PayPoint_Debit_Defect_Demo_Sheet.md#d9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029491** (BR42_TS5_TC26)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-029491.step1.auth-only.json`, `TD-TC-029491.step2.completion.json`, `TD-TC-029491.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 -> AO bucket`<br><br>**Step 2: What the test data sends / setup.** `DB  ` ⚠️<br><br>**Step 3: Conclusion.** Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-029491.step1.auth-only.json, TD-TC-029491.step2.completion.json, TD-TC-029491.step3.totals.json. ⚠️<br><br>**Step 4: Action.** Clarify the AO bucket treatment after the flow

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r10"></a>10

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-029614 → TD-TC-029614.step1.return.json, TD-TC-029614.step2.totals.json (NEEDS_SME `837ca04a`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (3):**<br>TC-029623 → TD-TC-029623.step1.return.json, TD-TC-029623.step2.totals.json<br>TC-029632 → TD-TC-029632.step1.return.json, TD-TC-029632.step2.totals.json<br>TC-029641 → TD-TC-029641.step1.return.json, TD-TC-029641.step2.totals.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-06`

</td>
<td align="left" valign="top">

**ATL105 does not define the sign of a negative totals amount after a return.**<br><br>A Merchandise Return reduces the dollar total; no signed representation of a negative amount is defined and the sidecars await the device totals.<br><br>**Action:** BUYPASS-confirmed encoding of a negative amount after the return<br><br>**Specification check:**<br>
**CODE-RULE-052** (compendium p.292) [AI review]: "Merchandise Return +count/−amount" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=292>)<br><br>
**Recorded reviews:** `837ca04a`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<Bank_of_America_PayPoint_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 11](<Bank_of_America_PayPoint_Debit_Defect_Demo_Sheet.md#d11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029614** (BR42_TS9_TC8)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-029614.step1.return.json`, `TD-TC-029614.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 -> totals`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-029614.step1.return.json, TD-TC-029614.step2.totals.json. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed encoding of a negative amount after the return

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r11"></a>11

</td>
<td align="left" valign="top">

**252 TCs** (validator rule `TERMINAL_PLACEHOLDER`)<br>TC-029388 to TC-029404 (17 TCs)<br>TC-029407 to TC-029422 (16 TCs)<br>TC-029425 to TC-029440 (16 TCs)<br>TC-029443 to TC-029458 (16 TCs)<br>TC-029461 to TC-029463 (3 TCs)<br>TC-029465 to TC-029469 (5 TCs)<br>TC-029471 to TC-029474 (4 TCs)<br>TC-029477 to TC-029481 (5 TCs)<br>TC-029483 to TC-029495 (13 TCs)<br>TC-029498 to TC-029502 (5 TCs)<br>TC-029504 to TC-029508 (5 TCs)<br>TC-029510 to TC-029513 (4 TCs)<br>TC-029516 to TC-029520 (5 TCs)<br>TC-029522 to TC-029534 (13 TCs)<br>TC-029537<br>TC-029539 to TC-029543 (5 TCs)<br>TC-029545 to TC-029548 (4 TCs)<br>TC-029551 to TC-029555 (5 TCs)<br>TC-029557 to TC-029569 (13 TCs)<br>TC-029572<br>TC-029574 to TC-029578 (5 TCs)<br>TC-029580 to TC-029583 (4 TCs)<br>TC-029586 to TC-029590 (5 TCs)<br>TC-029592 to TC-029604 (13 TCs)<br>TC-029607 to TC-029614 (8 TCs)<br>TC-029617 to TC-029623 (7 TCs)<br>TC-029626 to TC-029632 (7 TCs)<br>TC-029635 to TC-029641 (7 TCs)<br>TC-029644, TC-029645, TC-029648, TC-029649, TC-029652, TC-029653<br>TC-029656, TC-029657<br>TC-029660 to TC-029676 (17 TCs)<br>TC-029678, TC-029680, TC-029682<br>TC-029684 to TC-029691 (8 TCs)<br>TC-029694, TC-029695, TC-029698, TC-029700<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Terminal Identifier is a generated placeholder)<br>`I-01`

</td>
<td align="left" valign="top">

**The Terminal Identifier is a generated placeholder, yet the test cases are marked ready.**<br><br>**What the validator reports:**<br>• The Terminal Identifier is a placeholder: The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.<br><br>**BA explanation:** *"Every request uses a made-up terminal. BUYPASS only accepts terminals it has set up, so these tests cannot run until the real Terminal ID is supplied - and they should not be 'ready' until then."*<br><br>**Expected:** Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.<br><br>**How to check:** merchant_provenance = placeholder; flags MERCHANT_PLACEHOLDER.<br><br>**Action:**<br>• Client / BUYPASS supply the real Terminal Identifier of the merchant's terminal; every step uses it and the Segment 100 length is recalculated.<br>• A test case with a placeholder terminal has a status other than 'ready'.<br>• A regression check flags 'ready' test cases whose merchant is a placeholder.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "The Terminal Identifier must be assigned by and set up at BUYPASS." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code)." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br><br>
**Detailed report:** [technical sheet, Defect 4](<Bank_of_America_PayPoint_Debit_Defect_Demo_Sheet.md#d4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029388** (BR42_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-029388.step1.purchase.json`, `TD-TC-029388.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-029388.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5560883614602423`**<br>• **Card Discretionary Block Data** = **`27101019826397639110`**<br>• **Encrypted PIN Block Data** = `A1CB1D…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`** ⚠️<br>• **Variable Information Data Segment (Segment 111)**, Length **`033`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br><br>**Step 2 file: `TD-TC-029388.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5560883614602423`**<br>• **Card Discretionary Block Data** = **`2710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`VGVYZZ`**<br>• **Terminal Identifier** = **`JX41894821001`** ⚠️<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br><br>**What is awaited.** The Terminal Identifier is a placeholder ⚠️<br>• **Where** = `Standard Message Data Segment -> TerminalIdentifier (every step)`<br>• **Actual** = `JX41894821001` ⚠️<br>• **Expected** = Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location.<br><br>**Why:** The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r12"></a>12

</td>
<td align="left" valign="top">

**32 TCs** (validator rule `TOTALS_VERSION_PLACEHOLDER`)<br>TC-029403, TC-029404, TC-029421, TC-029422, TC-029439, TC-029440<br>TC-029457, TC-029458<br>TC-029490 to TC-029492 (3 TCs)<br>TC-029529 to TC-029531 (3 TCs)<br>TC-029564 to TC-029566 (3 TCs)<br>TC-029599 to TC-029601 (3 TCs)<br>TC-029613, TC-029614, TC-029622, TC-029623, TC-029631, TC-029632<br>TC-029640, TC-029641, TC-029645, TC-029649, TC-029653, TC-029657<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Totals Request device versions are generated placeholders)<br>`I-05`

</td>
<td align="left" valign="top">

**Totals Request device versions are generated placeholders.**<br><br>**What the validator reports:**<br>• The device version fields of the Totals Request are generated values: ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.<br><br>**Expected:** Use the versions of the certified device that runs the test.<br><br>**How to check:** Hardware/Software/Firmware Version hold random strings.<br><br>**Action:**<br>• Client to supply the versions of the certified device.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.379** (printed 13-46), Element 43 Hardware Version (Chapter 13): "Fixed length of four or eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=379>)<br>
**ATL105 2026-3, PDF p.407** (printed 13-74), Element 96 Software Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=407>)<br>
**ATL105 2026-3, PDF p.377** (printed 13-44), Element 39 Firmware Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=377>)<br><br>
**Detailed report:** [technical sheet, Defect 8](<Bank_of_America_PayPoint_Debit_Defect_Demo_Sheet.md#d8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029403** (BR42_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-029403.step1.purchase.json`, `TD-TC-029403.step2.reversal.json`, `TD-TC-029403.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-029403.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5562220256910558`**<br>• **Card Discretionary Block Data** = **`27021018035129781210`**<br>• **Encrypted PIN Block Data** = `7398AC…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-029403.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5562220256910558`**<br>• **Card Discretionary Block Data** = **`2702`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`HGPL5X`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-029403.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`084`** ⚠️<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br><br>**What is awaited.** The device version fields of the Totals Request are generated values ⚠️<br>• **Where** = `TD-TC-029403.step3.totals.json -> Totals Data Segment`<br>• **Actual** = `ATCZLUDT, TRV9CCI3, BNIOHURL` ⚠️<br>• **Expected** = Use the versions of the certified device that runs the test.<br><br>**Why:** ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r13"></a>13

</td>
<td align="left" valign="top">

**253 TCs** (validator rule `KB_DECLARED_STAND_IN`)<br>Reviewed by the AI: TC-029388 (CONFIRMED `b5a38e4e`), TC-029390 (CONFIRMED `378fff2d`)<br>TC-029388 to TC-029404 (17 TCs)<br>TC-029407 to TC-029422 (16 TCs)<br>TC-029425 to TC-029440 (16 TCs)<br>TC-029443 to TC-029458 (16 TCs)<br>TC-029461 to TC-029463 (3 TCs)<br>TC-029465 to TC-029469 (5 TCs)<br>TC-029471 to TC-029474 (4 TCs)<br>TC-029477 to TC-029481 (5 TCs)<br>TC-029483 to TC-029495 (13 TCs)<br>TC-029498 to TC-029502 (5 TCs)<br>TC-029504 to TC-029508 (5 TCs)<br>TC-029510 to TC-029513 (4 TCs)<br>TC-029516 to TC-029520 (5 TCs)<br>TC-029522 to TC-029534 (13 TCs)<br>TC-029537<br>TC-029539 to TC-029543 (5 TCs)<br>TC-029545 to TC-029548 (4 TCs)<br>TC-029551 to TC-029555 (5 TCs)<br>TC-029557 to TC-029569 (13 TCs)<br>TC-029572<br>TC-029574 to TC-029578 (5 TCs)<br>TC-029580 to TC-029583 (4 TCs)<br>TC-029586 to TC-029590 (5 TCs)<br>TC-029592 to TC-029604 (13 TCs)<br>TC-029607 to TC-029614 (8 TCs)<br>TC-029617 to TC-029623 (7 TCs)<br>TC-029626 to TC-029632 (7 TCs)<br>TC-029635 to TC-029641 (7 TCs)<br>TC-029644, TC-029645, TC-029648, TC-029649, TC-029652, TC-029653<br>TC-029656, TC-029657<br>TC-029660 to TC-029676 (17 TCs)<br>TC-029678, TC-029680, TC-029682<br>TC-029684 to TC-029691 (8 TCs)<br>TC-029694 to TC-029696 (3 TCs)<br>TC-029698, TC-029700<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value))<br>`I-12`

</td>
<td align="left" valign="top">

**Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value).**<br><br>**What the validator reports:**<br>• Declared stand-in (awaiting_client_value): Account Number: Declared stand-in: test_data_meta/TD-TC-029388.step1.purchase.meta.json lists AccountNumber = '5560883614602423' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560883614602423'.<br><br>**Why it matters:** Declared stand-in: test_data_meta/TD-TC-029390.step1.purchase.meta.json lists AccountNumber = '5567077457111807' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5567077457111807'.<br><br>**Expected:** Client to supply the value; recalculate the segment length when it is filled in.<br><br>**How to check:** Open the step's test_data_meta/&lt;file&gt;.meta.json: valueSubstitutions lists the field with kind awaiting_client_value; the test case lists it in awaiting_inputs.<br><br>**Action:**<br>• Client to supply the value; recalculate the segment length when it is filled in.<br><br>**AI review:** **CONFIRMED** for TC-029388 (`b5a38e4e`): Opened TD-TC-029388.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.; **CONFIRMED** for TC-029390 (`378fff2d`): Opened TD-TC-029390.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.<br><br>
**Detailed report:** [technical sheet, Defect 7](<Bank_of_America_PayPoint_Debit_Defect_Demo_Sheet.md#d7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029388** (BR42_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-029388.step1.purchase.json`, `TD-TC-029388.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-029388.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5560883614602423`** ⚠️<br>• **Card Discretionary Block Data** = **`27101019826397639110`**<br>• **Encrypted PIN Block Data** = `A1CB1D…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`033`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br><br>**Step 2 file: `TD-TC-029388.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5560883614602423`**<br>• **Card Discretionary Block Data** = **`2710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`VGVYZZ`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br><br>**What is awaited.** Declared stand-in (awaiting_client_value): Account Number ⚠️<br>• **Where** = `TD-TC-029388.step1.purchase.json -> Standard Message Data Segment -> AccountNumber`<br>• **Actual** = `5560883614602423` ⚠️<br>• **Expected** = Client to supply the value; recalculate the segment length when it is filled in.<br><br>**Why:** Declared stand-in: test_data_meta/TD-TC-029388.step1.purchase.meta.json lists AccountNumber = '5560883614602423' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560883614602423'.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r14"></a>14

</td>
<td align="left" valign="top">

**All 253 TCs** by status (`status` field in `test_cases.jsonl`):<br>• **`pending_sme`**: **253**<br><br>Scenario mapping (`requirements_scenarios\business_scenarios.json`): `unconfirmed` 88; open SME questions: 18<br><br>Validator result: FAIL 253

</td>
<td align="left" valign="top">

**Execution readiness blocker**

</td>
<td align="left" valign="top">

**None of the 253 test cases is marked ready to run; every test case waits for an SME decision on the scenario mapping.**<br><br>The generator gives every TC a **status**:<br>• **`pending_sme`** (253): the TC's scenario is not confirmed (`scenario_status` = `unconfirmed` on 253 TCs, `requires_sme` = true on 253). The generator's mapping of this BR's dimension pairs waits for an SME answer: `open_pair_questions.json` lists **18** questions (`txn_category-entry_mode` 14, `program-entry_mode` 4).<br><br>**Client inputs named in the TCs** (`awaiting_inputs`, TCs that name them):<br>• Segment 100 Account Number - awaiting a client-supplied value: 253<br>• Segment 100 Card Discretionary Block Data - data read from the card (p.371) of the client's test card, together with its Account Number: 253<br>• Segment 100 Encrypted PIN Block Data - DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105): 251<br>• Terminal Identifier registered with BUYPASS (the merchant is a placeholder): 222<br>• Segment 123 SME decision: SME-SEG-123: is every Contactless Mobile Commerce Device transaction 'tokenized' (MasterCard Token / DSRP / Visa TAVV), making Segment 123 re…: 62<br>• Segment 111 Variable Information Length [3] - Table 082 length follows its awaited data: 36<br><br>**Effect:** the run set is generated and validated, but almost none of it can be executed yet.<br><br>**Action:** the SME answers the open mapping questions (unblocks the `pending_sme` TCs), the client supplies the awaited values (rows 11-13), and the generator rechecks the blocked TCs.

</td>
<td align="left" valign="top">

**Test case:** **TC-029388** (BR42_TS1_TC1), the BR's first happy path<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-029388.step1.purchase.json`, `TD-TC-029388.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-029388.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5560883614602423`**<br>• **Card Discretionary Block Data** = **`27101019826397639110`**<br>• **Encrypted PIN Block Data** = `A1CB1D…` (36 characters)<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`033`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br><br>**Step 2 file: `TD-TC-029388.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5560883614602423`**<br>• **Card Discretionary Block Data** = **`2710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`VGVYZZ`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br><br>**Why it cannot run yet.**<br>• `status` = `pending_sme`; `scenario_status` = `unconfirmed`; `requires_sme` = `true` ⚠️<br>• Open SME question for scenario `BR42_TS1`: `Q-program-entry_mode-DEBIT-MAGSTRIPE` (pair `program-entry_mode`: *Debit* × *Magnetic Stripe*) ⚠️<br>• Awaiting: *"Terminal Identifier of merchant M01 registered with the host (merchants.json terminal_id); JX41894821001 is a same-layout generated value"* ⚠️<br>• Awaiting: *"step 1: 100 Account Number - awaiting a client-supplied value"* ⚠️<br>• Awaiting: *"step 1: 100 Card Discretionary Block Data - data read from the card (p.371) of the client's test card, together with its Account Number"* ⚠️<br>• Awaiting: *"step 1: 100 Encrypted PIN Block Data - DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)"* ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r15"></a>15

</td>
<td align="left" valign="top">

**253 TCs** affected; **446 findings** (no test-data change for the rejected examples)<br>Validator rule → findings / TCs:<br>• `FIELD_78` (D-09/D-11) → 421 / 253<br>• `FIELD_105_13` (D-11) → 24 / 24<br>• `X_NEG_PREMISE` (C-02) → 1 / 1

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(rules written for MasterCard Credit)

</td>
<td align="left" valign="top">

**The validator applies MasterCard Credit rules to this debit BR, so these findings do not fit the card family under test.**<br><br>Validator result of this BR: FAIL 253 of 253 TCs (MasterCard Credit itself: FAIL 34 of 839). The rules concerned:<br>• **`FIELD_78`** expects Prompt Code card type 020 (Credit) on every request (row 16)<br>• **`FIELD_105_13`** expects the CC (MasterCard / Visa) bucket on every Totals Request (row 17)<br>• **`X_NEG_PREMISE`** checks the 'not supported' premise of negative tests against the credit card list (row 19)<br><br>**Review:** the AI review rejected the reviewed example of each rule (rows named above). The other findings of the same rules were not reviewed one by one; they stay listed in the easy-read sheet. This is a validator limitation, not proof that every listed request is correct.<br><br>**Action (framework owners):** make these rules network-aware before the next run. **Don't raise them as test-data defects** without checking the card family's own rules.

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** network-specific validation<br><br>**Step 1: Which rules?** The 3 validator rules in column 2. ⚠️<br><br>**Step 2: What was checked.** One reviewed example per rule, rejected with the evidence in its own row.<br><br>**Step 3: What is missing.** The other findings of those rules were not reviewed one by one.<br><br>**Step 4: Action.** Read the rows named in the description, then check the remaining TCs of a rule only if the rule is made network-aware.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r16"></a>16

</td>
<td align="left" valign="top">

**2 reviewed TCs**<br>TC-029390 → TD-TC-029390.step1.purchase.json, TD-TC-029390.step2.reversal.json (REJECTED `9b6aea71`)<br>TC-029388 → TD-TC-029388.step1.purchase.json, TD-TC-029388.step2.reversal.json (REJECTED `1d1ec7ed`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (251):**<br>TC-029389<br>TC-029391 to TC-029404 (14 TCs)<br>TC-029407 to TC-029422 (16 TCs)<br>TC-029425 to TC-029440 (16 TCs)<br>TC-029443 to TC-029458 (16 TCs)<br>TC-029461 to TC-029463 (3 TCs)<br>TC-029465 to TC-029469 (5 TCs)<br>TC-029471 to TC-029474 (4 TCs)<br>TC-029477 to TC-029481 (5 TCs)<br>TC-029483 to TC-029495 (13 TCs)<br>TC-029498 to TC-029502 (5 TCs)<br>TC-029504 to TC-029508 (5 TCs)<br>TC-029510 to TC-029513 (4 TCs)<br>TC-029516 to TC-029520 (5 TCs)<br>TC-029522 to TC-029534 (13 TCs)<br>TC-029537<br>TC-029539 to TC-029543 (5 TCs)<br>TC-029545 to TC-029548 (4 TCs)<br>TC-029551 to TC-029555 (5 TCs)<br>TC-029557 to TC-029569 (13 TCs)<br>TC-029572<br>TC-029574 to TC-029578 (5 TCs)<br>TC-029580 to TC-029583 (4 TCs)<br>TC-029586 to TC-029590 (5 TCs)<br>TC-029592 to TC-029604 (13 TCs)<br>TC-029607 to TC-029614 (8 TCs)<br>TC-029617 to TC-029623 (7 TCs)<br>TC-029626 to TC-029632 (7 TCs)<br>TC-029635 to TC-029641 (7 TCs)<br>TC-029644, TC-029645, TC-029648, TC-029649, TC-029652, TC-029653<br>TC-029656, TC-029657<br>TC-029660 to TC-029676 (17 TCs)<br>TC-029678, TC-029680, TC-029682<br>TC-029684 to TC-029691 (8 TCs)<br>TC-029694 to TC-029696 (3 TCs)<br>TC-029698, TC-029700<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-09`, `D-11`

</td>
<td align="left" valign="top">

**The card type belongs to this card family; 020 Credit is not required.**<br><br>The validator expects Prompt Code card type 020 (Credit) on every request; Appendix E-2b lists the sent card type in the network's own card family (debit, EBT, fleet, proprietary, stored value, check, loyalty).<br><br>**Conclusion:** An Appendix E-2b financial card type of the debit card family (011 is listed as '011 Debit checking Debit'); not 020 Credit<br><br>**Specification check:**<br>
**compendium p.274** [AI review]: "011 Debit checking Debit" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=274>)<br><br>
**Recorded reviews:** `9b6aea71` · `1d1ec7ed`; **REJECTED** 2; confidence `high` 2<br>**Detailed report:** [technical sheet, AI review](<Bank_of_America_PayPoint_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 1](<Bank_of_America_PayPoint_Debit_Defect_Demo_Sheet.md#d1>) · [technical sheet, Defect 5](<Bank_of_America_PayPoint_Debit_Defect_Demo_Sheet.md#d5>) · [easy-read card 2](<Bank_of_America_PayPoint_Debit_Defect_Sheet_Easy_Read.md#p2>) · [easy-read card 4](<Bank_of_America_PayPoint_Debit_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029390** (BR42_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-029390.step1.purchase.json`, `TD-TC-029390.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 -> PromptCode -> CardType`<br><br>**Step 2: What the test data sends / setup.** `0011 (card type 011)` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-029390.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a Bank of America PayPoint Debit test and Appendix E-2b lists 011 as a financial Prompt Code card type of the debit card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** An Appendix E-2b financial card type of the debit card family (011 is listed as '011 Debit checking Debit'); not 020 Credit

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r17"></a>17

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-029404 → TD-TC-029404.step1.purchase.json, TD-TC-029404.step2.totals.json (REJECTED `9fe97e79`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (23):**<br>TC-029422 → TD-TC-029422.step1.purchase.json, TD-TC-029422.step2.totals.json<br>TC-029440 → TD-TC-029440.step1.purchase.json, TD-TC-029440.step2.totals.json<br>TC-029458 → TD-TC-029458.step1.purchase.json, TD-TC-029458.step2.totals.json<br>TC-029491 → TD-TC-029491.step1.auth-only.json, TD-TC-029491.step2.completion.json, TD-TC-029491.step3.totals.json<br>TC-029492 → TD-TC-029492.step1.auth-only.json, TD-TC-029492.step2.totals.json<br>TC-029530 → TD-TC-029530.step1.auth-only.json, TD-TC-029530.step2.completion.json, TD-TC-029530.step3.totals.json<br>TC-029531 → TD-TC-029531.step1.auth-only.json, TD-TC-029531.step2.totals.json<br>TC-029565 → TD-TC-029565.step1.auth-only.json, TD-TC-029565.step2.completion.json, TD-TC-029565.step3.totals.json<br>TC-029566 → TD-TC-029566.step1.auth-only.json, TD-TC-029566.step2.totals.json<br>TC-029600 → TD-TC-029600.step1.auth-only.json, TD-TC-029600.step2.completion.json, TD-TC-029600.step3.totals.json<br>TC-029601 → TD-TC-029601.step1.auth-only.json, TD-TC-029601.step2.totals.json<br>TC-029613 → TD-TC-029613.step1.return.json, TD-TC-029613.step2.void-return.json, TD-TC-029613.step3.totals.json<br>TC-029614 → TD-TC-029614.step1.return.json, TD-TC-029614.step2.totals.json<br>TC-029622 → TD-TC-029622.step1.return.json, TD-TC-029622.step2.void-return.json, TD-TC-029622.step3.totals.json<br>TC-029623 → TD-TC-029623.step1.return.json, TD-TC-029623.step2.totals.json<br>TC-029631 → TD-TC-029631.step1.return.json, TD-TC-029631.step2.void-return.json, TD-TC-029631.step3.totals.json<br>TC-029632 → TD-TC-029632.step1.return.json, TD-TC-029632.step2.totals.json<br>TC-029640 → TD-TC-029640.step1.return.json, TD-TC-029640.step2.void-return.json, TD-TC-029640.step3.totals.json<br>TC-029641 → TD-TC-029641.step1.return.json, TD-TC-029641.step2.totals.json<br>TC-029645 → TD-TC-029645.step1.balance-inquiry.json, TD-TC-029645.step2.totals.json<br>TC-029649 → TD-TC-029649.step1.balance-inquiry.json, TD-TC-029649.step2.totals.json<br>TC-029653 → TD-TC-029653.step1.balance-inquiry.json, TD-TC-029653.step2.totals.json<br>TC-029657 → TD-TC-029657.step1.balance-inquiry.json, TD-TC-029657.step2.totals.json

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-11`

</td>
<td align="left" valign="top">

**The totals card label matches this card family; the CC bucket does not apply.**<br><br>The validator expects the CC bucket of a MasterCard Credit card on every Totals Request; Section 9.2 lists the category that the reviewed label names (AO, TE, DS, DB, FL, PR, CK, EF).<br><br>**Conclusion:** 'DB' (Section 9.2 category of this flow), as sent<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.69** (printed 9-7) [AI review]: "DB Debit" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=69>)<br><br>
**Recorded reviews:** `9fe97e79`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<Bank_of_America_PayPoint_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 5](<Bank_of_America_PayPoint_Debit_Defect_Demo_Sheet.md#d5>) · [easy-read card 5](<Bank_of_America_PayPoint_Debit_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029404** (BR42_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-029404.step1.purchase.json`, `TD-TC-029404.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 105 -> CardLabel`<br><br>**Step 2: What the test data sends / setup.** `'DB'` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-029404.step1.purchase.json, TD-TC-029404.step2.totals.json. The totals request (line 20) uses the 'DB' category and debit card transactions, which Section 9.2 groups under 'DB'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** 'DB' (Section 9.2 category of this flow), as sent

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r18"></a>18

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-029391 → TD-TC-029391.step1.purchase.json, TD-TC-029391.step2.reversal.json (REJECTED `51687c18`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (20):**<br>TC-029394 → TD-TC-029394.step1.purchase.json, TD-TC-029394.step2.timeout-reversal.json<br>TC-029409 → TD-TC-029409.step1.purchase.json, TD-TC-029409.step2.reversal.json<br>TC-029412 → TD-TC-029412.step1.purchase.json, TD-TC-029412.step2.timeout-reversal.json<br>TC-029427 → TD-TC-029427.step1.purchase.json, TD-TC-029427.step2.reversal.json<br>TC-029430 → TD-TC-029430.step1.purchase.json, TD-TC-029430.step2.timeout-reversal.json<br>TC-029445 → TD-TC-029445.step1.purchase.json, TD-TC-029445.step2.reversal.json<br>TC-029448 → TD-TC-029448.step1.purchase.json, TD-TC-029448.step2.timeout-reversal.json<br>TC-029478 → TD-TC-029478.step1.auth-only.json, TD-TC-029478.step2.cancellation.json<br>TC-029480 → TD-TC-029480.step1.auth-only.json, TD-TC-029480.step2.completion.json<br>TC-029517 → TD-TC-029517.step1.auth-only.json, TD-TC-029517.step2.cancellation.json<br>TC-029519 → TD-TC-029519.step1.auth-only.json, TD-TC-029519.step2.completion.json<br>TC-029552 → TD-TC-029552.step1.auth-only.json, TD-TC-029552.step2.cancellation.json<br>TC-029554 → TD-TC-029554.step1.auth-only.json, TD-TC-029554.step2.completion.json<br>TC-029587 → TD-TC-029587.step1.auth-only.json, TD-TC-029587.step2.cancellation.json<br>TC-029589 → TD-TC-029589.step1.auth-only.json, TD-TC-029589.step2.completion.json<br>TC-029610 → TD-TC-029610.step1.return.json, TD-TC-029610.step2.void-return.json<br>TC-029619 → TD-TC-029619.step1.return.json, TD-TC-029619.step2.void-return.json<br>TC-029628 → TD-TC-029628.step1.return.json, TD-TC-029628.step2.void-return.json<br>TC-029637 → TD-TC-029637.step1.return.json, TD-TC-029637.step2.void-return.json<br>TC-029696 → TD-TC-029696.json

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`C-07`

</td>
<td align="left" valign="top">

**The 'different terminal' is an environment value, not a test-data defect.**<br><br>The second terminal of a different-terminal test is generated; the recorded BA/dev decision classes it as an environment value assigned by BUYPASS. Where Segment 100 is deliberately omitted there is no terminal at all.<br><br>**Conclusion:** A second terminal assigned and set up by BUYPASS for execution<br><br>
**Recorded reviews:** `51687c18`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<Bank_of_America_PayPoint_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 6](<Bank_of_America_PayPoint_Debit_Defect_Demo_Sheet.md#d6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029391** (BR42_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-029391.step1.purchase.json`, `TD-TC-029391.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 -> TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1 JX41894821001)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened TD-TC-029391.step1.purchase.json, TD-TC-029391.step2.reversal.json and their sidecars. The different-terminal step deliberately uses a second generated Terminal Identifier (JX41894821002); the recorded BA/dev decision for C-07 classes this generated terminal as an environment value that BUYPASS assigns at execution, not a test-data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** A second terminal assigned and set up by BUYPASS for execution

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r19"></a>19

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-029500 → TD-TC-029500.json (REJECTED `d99ed5dd`)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`C-02`

</td>
<td align="left" valign="top">

**The 'not supported' premise of the negative test is grounded for this card family.**<br><br>The validator checks the premise against the credit card list of Section 10.1.2; the card family's own list of supported transactions does not include the transaction under test.<br><br>**Conclusion:** Keep the negative test: Mail/Phone Reversal is not a supported debit card transaction<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.95** (printed 10-18) [AI review]: "The following point-of-sale transactions are supported for debit card processing:" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=95>)<br><br>
**Recorded reviews:** `d99ed5dd`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<Bank_of_America_PayPoint_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 3](<Bank_of_America_PayPoint_Debit_Defect_Demo_Sheet.md#d3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029500** (BR42_TS5_TC33)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Bank of America PayPoint Debit card (transaction not supported) → declined<br>**File:** `TD-TC-029500.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Test objective (negative premise)`<br><br>**Step 2: What the test data sends / setup.** `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Bank of America PayPoint Debit card (transaction not su` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened TD-TC-029500.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of Bank of America PayPoint Debit: the debit card list of supported transactions does not include Mail/Phone Reversal, so the negative premise is grounded.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** Keep the negative test: Mail/Phone Reversal is not a supported debit card transaction

</td>
</tr>
</tbody>
</table>
