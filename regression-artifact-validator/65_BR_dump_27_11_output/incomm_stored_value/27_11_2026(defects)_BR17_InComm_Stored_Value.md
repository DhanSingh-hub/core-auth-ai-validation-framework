# Run Set 27-11-2026: Defect Sheet (BR17 InComm Stored Value, ATL105 2026-4)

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

[`65_BR_dump_27_11\incomm_stored_value\test_cases\test_cases.jsonl`](<../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl>) (555 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

[`65_BR_dump_27_11\incomm_stored_value\test_data`](<../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data>) (924 files)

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

`atl105-full-generated-131df00c61` (business requirement **BR17**, Stored value card family; generator run `20261127T140204857886Z`, state `CANDIDATE`, dimension mapping `candidate`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

[InComm_Stored_Value_Defect_Demo_Sheet.md](<InComm_Stored_Value_Defect_Demo_Sheet.md>) (technical sheet) · [InComm_Stored_Value_Defect_Sheet_Easy_Read.md](<InComm_Stored_Value_Defect_Sheet_Easy_Read.md>) (easy-read sheet)

</td>
</tr>
<tr>
<td align="left" valign="top">

Validation

</td>
<td align="left" valign="top">

`atl105_kb.py validate-run`, run key `incomm_stored_value:main:20261130-165656-7924e3`: FAIL 554 · REVIEW 1; AI review: 24 recorded results (NEEDS_SME 8 · CONFIRMED 7 · REJECTED 7 · COMPLIANT 1 · NEW_DEFECT 1); `finalize` citation problems: 0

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

1-5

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

6-7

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

8-10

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

11-22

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

23-28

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

**Coverage of the main report:** every section of [InComm_Stored_Value_Defect_Demo_Sheet.md](<InComm_Stored_Value_Defect_Demo_Sheet.md>) and every card of [InComm_Stored_Value_Defect_Sheet_Easy_Read.md](<InComm_Stored_Value_Defect_Sheet_Easy_Read.md>) has a row here.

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

§ Purpose and scope: readiness of the 555 TCs (555 `pending_sme`)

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

1

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 2: Other negative tests that break a second rule besides the one under test (`D-09`; 127 TCs)

</td>
<td align="left" valign="top">

5, 24-25

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 3: Totals Request does not match the transactions of the flow (`D-01`; 32 TCs)

</td>
<td align="left" valign="top">

2

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 4: Negative tests whose premise is not in ATL105 - the expected decline is not justified (`C-02`; 1 TCs)

</td>
<td align="left" valign="top">

28

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 5: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready (`I-01`; 553 TCs)

</td>
<td align="left" valign="top">

18

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 6: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) (`D-11`; 427 TCs)

</td>
<td align="left" valign="top">

24-26

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 7: Positive boundary test: the value is not at the documented limit or is not a valid value (`D-15`; 1 TCs)

</td>
<td align="left" valign="top">

3

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 8: 'Different terminal' negative tests use a terminal BUYPASS does not know (`C-07`; 34 TCs)

</td>
<td align="left" valign="top">

27

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 9: EMV chip data is generated, not captured from a card or simulator (`I-04`; 144 TCs)

</td>
<td align="left" valign="top">

19

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 10: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (`I-12`; 553 TCs)

</td>
<td align="left" valign="top">

21

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 11: Expiry format for stored credentials (entry mode 10) not stated (`S-01`; 59 TCs)

</td>
<td align="left" valign="top">

14

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 12: Expected Response Code not stated for a step, or several codes accepted (`C-04`; 220 TCs)

</td>
<td align="left" valign="top">

11

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 13: Totals Request device versions are generated placeholders (`I-05`; 92 TCs)

</td>
<td align="left" valign="top">

20

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 14: Other points to confirm (`S-05`; 22 TCs)

</td>
<td align="left" valign="top">

16

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 15: Totals: Authorization Only (AO) bucket after the flow (`S-02`; 8 TCs)

</td>
<td align="left" valign="top">

15

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 16: Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts (`S-06`; 8 TCs)

</td>
<td align="left" valign="top">

17

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Defect 17: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (`Q-03`; 37 TCs)

</td>
<td align="left" valign="top">

6-7

</td>
</tr>
<tr>
<td align="left" valign="top">

§ Not defects (shown so they are not raised again)

</td>
<td align="left" valign="top">

No defect row: 1 × Information, 4 × Intended violation of a negative test (correct) in the sheet's examples; validator groups `INFO` 236 TC findings, `N-01` 103 TC findings, `V-01` 27 TC findings (N-01 = intended violation of a negative test, INFO = information, V-01 = rule not applicable)

</td>
</tr>
<tr>
<td align="left" valign="top">

§ AI review (Copilot): 24 recorded results

</td>
<td align="left" valign="top">

NEEDS_SME 8 (rows 11-17); CONFIRMED 7 (rows 1-3, 21); REJECTED 7 (rows 24-28); COMPLIANT 1 (no defect; listed in the technical sheet); NEW_DEFECT 1 (rows 4)

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 1: Follow-on steps send the keyed card's expiry as MMYY instead of YYMM (`D-16`)

</td>
<td align="left" valign="top">

1

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 2: Totals Request does not match the transactions of the flow (`D-01`)

</td>
<td align="left" valign="top">

2

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 3: Positive boundary test: the value is not at the documented limit or is not a valid value (`D-15`)

</td>
<td align="left" valign="top">

3

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 4: CardLabel - new defect found by the AI review (`NEW`)

</td>
<td align="left" valign="top">

4

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 5: Prompt Code is not valid (Other negative tests that break a second rule besides the one under test) (`D-09`)

</td>
<td align="left" valign="top">

24

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 6: The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test) (`D-09`)

</td>
<td align="left" valign="top">

25

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 7: The card data is empty (Card Discretionary Block Data) (Other negative tests that break a second rule besides the one under test) (`D-09`)

</td>
<td align="left" valign="top">

5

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

Easy-read card 11: Expected Response Code not stated for a step, or several codes accepted (`C-04`)

</td>
<td align="left" valign="top">

11

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 12: The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context) (`Q-03`)

</td>
<td align="left" valign="top">

6

</td>
</tr>
<tr>
<td align="left" valign="top">

Easy-read card 13: The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context) (`Q-04`)

</td>
<td align="left" valign="top">

7

</td>
</tr>
<tr>
<td align="left" valign="top">

Generator coverage report (`test_cases\coverage_report.json`)

</td>
<td align="left" valign="top">

8-10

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

**59 TCs**<br>TC-018245 to TC-018248 (4 TCs)<br>TC-018250 to TC-018257 (8 TCs)<br>TC-018261 to TC-018264 (4 TCs)<br>TC-018266 to TC-018273 (8 TCs)<br>TC-018277 to TC-018280 (4 TCs)<br>TC-018282 to TC-018289 (8 TCs)<br>TC-018468, TC-018469, TC-018474, TC-018476, TC-018477, TC-018480<br>TC-018481, TC-018501, TC-018502, TC-018507, TC-018509, TC-018510<br>TC-018513, TC-018514, TC-018534, TC-018535, TC-018539, TC-018541<br>TC-018542, TC-018545, TC-018546, TC-018784, TC-018786<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(A follow-on step repeats the keyed expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**A follow-on step repeats the keyed expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-018245.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0431' (April 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3104'; the file repeats '0431', which read as YYMM is month '31' - not a valid month.<br><br>**Why (AI review):** Opened TD-TC-018245.step1.purchase.json and TD-TC-018245.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0431) and repeats 0431, which read in the storage format YYMM is month 31 - not a valid month. The stored value card track support requirements give follow-on card data as Track 2 with the expiry in YYMM; the sidecar itself asks for the expiry as YYMM, and a declared stand-in must still be format-valid.<br><br>**Review:** ❌ confirmed by the AI review on TC-018245 (results `d38551ed`, `cf15dc30`, medium confidence); the other 58 listed TCs carry the same validator finding and were not reviewed one by one.<br><br>**Fix:** 3104 (expiry as YYMM in the follow-on)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)<br>
**ATL105 2026-3, PDF p.129** [AI review]: "followed by the 4-digit expiration date (Storage format:  YYMM)" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=129)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=59)<br><br>
**Detailed report:** [easy-read card 1](<InComm_Stored_Value_Defect_Sheet_Easy_Read.md#p1>) · [technical sheet, Defect 1](<InComm_Stored_Value_Defect_Demo_Sheet.md#d1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018245** (BR17_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-018245.step1.purchase.json`, `TD-TC-018245.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-018245.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5567342158741041`**<br>• **Card Discretionary Block Data** = **`0431`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-018245.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5567342158741041`**<br>• **Card Discretionary Block Data** = **`0431`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`2HZ0BH`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-018245.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0431' (April 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3104'; the file repeats '0431', which read as YYMM is month '31' - not a valid month. ❌<br>• **Actual** = `0431` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `3104` - the expiry as YYMM (the original's MMYY `0431` with month and year swapped), as every follow-on transaction sends it.<br><br>**Check by hand:** step 2, [TD-TC-018245.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step2.reversal.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r2"></a>2

</td>
<td align="left" valign="top">

**32 TCs**<br>TC-018190, TC-018191, TC-018207, TC-018208, TC-018225, TC-018226<br>TC-018241, TC-018242, TC-018257, TC-018258, TC-018273, TC-018274<br>TC-018289, TC-018290, TC-018305, TC-018306, TC-018336, TC-018337<br>TC-018376, TC-018377, TC-018412, TC-018413, TC-018449, TC-018450<br>TC-018482, TC-018483, TC-018515, TC-018516, TC-018547, TC-018548<br>TC-018581, TC-018582<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(The final totals do not add up the approved transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**The final totals do not add up the approved transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $15.00: count +1, amount +$15.00; step 2 reversal $15.00: count -1, amount -$15.00. The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000.<br><br>**Why (AI review):** Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 0 purchase 1500; step2 type 8 reversal 1500): the expected card bucket is bucket not sent, grand total 00000000, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation.<br><br>**Review:** ❌ confirmed by the AI review on TC-018190 (result `4540f221`, high confidence); the other 31 listed TCs carry the same validator finding and were not reviewed one by one.<br><br>**Fix:** bucket not sent, grand total 00000000 for this flow<br><br>**Specification check:**<br>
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
**Detailed report:** [easy-read card 2](<InComm_Stored_Value_Defect_Sheet_Easy_Read.md#p2>) · [technical sheet, Defect 3](<InComm_Stored_Value_Defect_Demo_Sheet.md#d3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018190** (BR17_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-018190.step1.purchase.json`, `TD-TC-018190.step2.reversal.json`, `TD-TC-018190.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-018190.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5565098374252963`**<br>• **Card Discretionary Block Data** = **`28092013224373987610`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-018190.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5565098374252963`**<br>• **Card Discretionary Block Data** = **`2809`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`9HM89F`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-018190.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Card Label** = **`CC  `**<br>• **Card Type Total Count** = **`00001`** ❌<br>• **Card Type Total Amount** = **`00000000`**<br>• **Grand Total** = **`00000000`**<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $15.00: count +1, amount +$15.00; step 2 reversal $15.00: count -1, amount -$15.00. The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Leave out the CC bucket and send Grand Total 00000000<br><br>**Check by hand:** step 3, [TD-TC-018190.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step3.totals.json#L5) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r3"></a>3

</td>
<td align="left" valign="top">

**1 TC**<br>TC-018831 → TD-TC-018831.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(A maximum-length boundary test sends a value shorter than the maximum)<br>`D-15`

</td>
<td align="left" valign="top">

**A maximum-length boundary test sends a value shorter than the maximum.**<br><br>Note: test_data_meta/TD-TC-018831.meta.json declares AccountNumber as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). The test is meant to send Account Number at exactly 24 characters, but '5561053414691104' has 16, so the boundary is not tested.<br><br>**Why (AI review):** Opened TD-TC-018831.json and its sidecar. The positive boundary test claims the value is exactly at its documented maximum of 24, but the file sends 16 characters, so the boundary is not exercised; a declared stand-in must still meet the test's own format.<br><br>**Review:** ❌ confirmed by the AI review on TC-018831 (results `e2b3ad0c`, `3d964eb4`, high confidence).<br><br>**Fix:** A valid value of exactly 24 characters<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357)<br>
**ATL105 2026-3, PDF p.356** (printed 13-23): definition of Element 2 Account Number (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=356)<br>
**Compendium p.56**: Element 2 Account Number, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=56)<br><br>
**Detailed report:** [easy-read card 3](<InComm_Stored_Value_Defect_Sheet_Easy_Read.md#p3>) · [technical sheet, Defect 7](<InComm_Stored_Value_Defect_Demo_Sheet.md#d7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018831** (BR17_TS2_TC1)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved"*<br>**Goal:** Account Number exactly at its documented maximum length (24 bytes) is accepted<br>**File:** `TD-TC-018831.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5561053414691104`** ❌<br>• **Card Discretionary Block Data** = **`27062014934888485210`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-018831.meta.json declares AccountNumber as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). The test is meant to send Account Number at exactly 24 characters, but '5561053414691104' has 16, so the boundary is not tested. ❌<br>• **Actual** = `5561053414691104` ❌<br>• **Expected** = A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved.<br><br>**Check by hand:** step 1, [TD-TC-018831.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018831.json#L14) → Standard Message Data Segment (Segment 100) → `AccountNumber`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r4"></a>4

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-018190 → TD-TC-018190.step1.purchase.json, TD-TC-018190.step2.reversal.json, TD-TC-018190.step3.totals.json (NEW_DEFECT `22d8e5ce`)

</td>
<td align="left" valign="top">

**Test data defect found by the AI review**<br>(not a validator group)<br>`NEW`

</td>
<td align="left" valign="top">

**Totals put stored value and ECA/TeleCheck service transactions in the wrong category.**<br><br>The totals requests of the stored value networks use the CC (MasterCard / Visa) category for stored value purchases and reversals, and the ECA/TeleCheck service network uses CK; Section 9.2 lists SV2 and ECA. The validator checks only the arithmetic of the bucket, not its label.<br><br>**Fix:** 'SV2 ' for the InComm Stored Value transactions of this flow<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.69** (printed 9-7) [AI review]: "SV2 Stored value card (POS/CAT)—Purchase/Capture; Merchandise Return" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=69>)<br><br>
**Recorded reviews:** `22d8e5ce`; **NEW_DEFECT** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<InComm_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [easy-read card 4](<InComm_Stored_Value_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018190** (BR17_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-018190.step1.purchase.json`, `TD-TC-018190.step2.reversal.json`, `TD-TC-018190.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-018190.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5565098374252963`**<br>• **Card Discretionary Block Data** = **`28092013224373987610`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-018190.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5565098374252963`**<br>• **Card Discretionary Block Data** = **`2809`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`9HM89F`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-018190.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Card Label** = **`CC  `** ❌<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`**<br>• **Grand Total** = **`00000000`**<br><br>**What is wrong.** Opened TD-TC-018190.step1.purchase.json, TD-TC-018190.step2.reversal.json, TD-TC-018190.step3.totals.json. The financial steps are InComm Stored Value transactions (Prompt Code card type 078), but the totals request (line 20) puts them in the 'CC' category; Section 9.2 lists the 'SV2' category for them. The validator checks the arithmetic of the bucket only, not its label. ❌<br>• **Actual** = `'CC  '` ❌<br>• **Expected** = 'SV2 ' for the InComm Stored Value transactions of this flow<br><br>**Corrected version.** 'SV2 ' for the InComm Stored Value transactions of this flow

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r5"></a>5

</td>
<td align="left" valign="top">

**1 TC**<br>TC-018830 → TD-TC-018830.json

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
**Detailed report:** [easy-read card 7](<InComm_Stored_Value_Defect_Sheet_Easy_Read.md#p7>) · [technical sheet, Defect 2](<InComm_Stored_Value_Defect_Demo_Sheet.md#d2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018830** (BR17_TS26_TC1)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined"*<br>**Goal:** Account Number one byte over its documented maximum length (24)<br>**File:** `TD-TC-018830.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `073`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `E` + `078`<br>• **Account Number** = **`AAAAAAAAAAAAAAAAAAAAAAAAA`**<br>• **Card Discretionary Block Data** = **empty** ⚠️<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What the checker reports.** This balance inquiry must carry the data read from the card (entry mode 07 = contactless chip read), but Card Discretionary Block Data is empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Check by hand:** step 1, [TD-TC-018830.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018830.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r6"></a>6

</td>
<td align="left" valign="top">

**36 TCs**<br>TC-018309, TC-018315, TC-018316, TC-018324, TC-018348, TC-018354<br>TC-018355, TC-018363, TC-018387, TC-018394, TC-018402, TC-018424<br>TC-018431, TC-018439, TC-018457, TC-018464, TC-018472, TC-018490<br>TC-018497, TC-018505, TC-018523, TC-018530, TC-018538, TC-018556<br>TC-018563, TC-018571<br>TC-018819 to TC-018823 (5 TCs)<br>TC-018825 to TC-018827 (3 TCs)<br>TC-018830, TC-018831<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 quote cited in the test case is not word for word on its page)<br>`Q-03`

</td>
<td align="left" valign="top">

**The ATL105 quote cited in the test case is not word for word on its page.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [easy-read card 12](<InComm_Stored_Value_Defect_Sheet_Easy_Read.md#p12>) · [technical sheet, Defect 17](<InComm_Stored_Value_Defect_Demo_Sheet.md#d17>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018309** (BR17_TS9_TC3)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Authorization Only sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-018309.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `3` + `078`<br>• **Account Number** = **`5560993276171094`**<br>• **Card Discretionary Block Data** = **`30082010687696706510`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What the checker reports.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 125](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L125)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r7"></a>7

</td>
<td align="left" valign="top">

**1 TC**<br>TC-018829 → TD-TC-018829.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The ATL105 rule exists, but the cited page does not state it)<br>`Q-04`

</td>
<td align="left" valign="top">

**The ATL105 rule exists, but the cited page does not state it.**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.77 (printed 9-13) does not say so.<br><br>**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.<br><br>**Review:** ⚠️ found by the validator; not reviewed by the AI for the listed TCs - confirm it with the example and the specification check before raising it.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203)<br><br>
**Detailed report:** [easy-read card 13](<InComm_Stored_Value_Defect_Sheet_Easy_Read.md#p13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018829** (BR17_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-018829.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5533314281176727`**<br>• **Card Discretionary Block Data** = **`29122015765745445110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**What the checker reports.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 553](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L553)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r8"></a>8

</td>
<td align="left" valign="top">

**No TC exists** for these codes<br>Source: `incomm_stored_value\test_cases\coverage_report.json` →<br>• `dimension_codes.transaction_type.missing` = `4`, `5`<br>• `dimension_codes.card_type.missing` = `079`<br>• `dimension_codes.entry_mode.missing` = `80`, `86`, `95`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(spec values never tested)

</td>
<td align="left" valign="top">

**Transaction types `4`, `5` and card type `079` and POS entry modes `80`, `86`, `95` are expected but never used by a positive test case.**<br><br>The generator's own coverage report lists, per dimension, the codes it **expects** for this BR and the codes that appear **in a positive** test:<br>• **Transaction types** (Appendix G, compendium p.276): expects 12, positive tests use 10; missing: **`4`** = *Customer-activated Purchase/Capture Customer-activated purchase completion*; **`5`** = *Customer-activated Authorization Only Customer-activated authorization only (no draft capture)*<br>• **Card types** (Appendix E-2b, compendium p.275): expects 2, positive tests use 1; missing: **`079`** = *Stored value Stored value*<br>• **POS entry modes** (Appendix J, compendium p.280): expects 12, positive tests use 9; missing: **`80`** = *Chip card capable – unaltered track data read (contact EMV fallback to swiped)*; **`86`** = *Dual interface contactless chip to contact chip*; **`95`** = *ICC read – CVV data unreliable*<br><br>**Effect:** if the host mishandles these values, no positive test of this BR would catch it.<br><br>**Fix:** add at least one happy-path TC per missing code, or record an SME decision that the code is out of scope for this BR.

</td>
<td align="left" valign="top">

**Reference test case:** **TC-018177** (BR17_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Why this one:** it is the BR's first happy path; a test for a missing code would be this message with only that code changed.<br>**File:** `TD-TC-018177.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5564258098230916`**<br>• **Card Discretionary Block Data** = **`31012013746667380410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is missing.** no positive TC uses transaction types `4`, `5` (coverage report `in_a_positive` = `0`, `3`, `7`, `A`, `E`, `K`, `L`, `M`, `N`, `Q`); no positive TC uses card types `079` (coverage report `in_a_positive` = `078`); no positive TC uses POS entry modes `80`, `86`, `95` (coverage report `in_a_positive` = `01`, `02`, `05`, `07`, `10`, `79`, `82`, `90`, `91`) ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r9"></a>9

</td>
<td align="left" valign="top">

**174 scenarios with no test cases** (no TD files exist)<br>• 58 × `@SUPERMARKET-ATTENDED`<br>• 58 × `@MAIL_ORDER-ATTENDED`<br>• 58 × `@UTILITIES-ATTENDED`<br>Source: `incomm_stored_value\test_cases\coverage_report.json` → `scenarios.without_test_cases`; `skips_by_reason`

</td>
<td align="left" valign="top">

**Coverage gap**<br>(scenarios deferred / skipped)

</td>
<td align="left" valign="top">

**174 of the 284 planned scenarios (61%) produced no test cases.**<br><br>A **scenario** is a combination of card program, transaction, entry mode and merchant context. The generator planned **284** for this BR and built test cases for **110**.<br><br>**Why the others are missing:**<br>• **58 scenarios**: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **58 scenarios**: *"deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br>• **58 scenarios**: *"deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*<br><br>**Effect:** whole merchant contexts are untested until the SME decides.<br><br>**Fix:** get the SME decision on the deferred contexts, then regenerate.

</td>
<td align="left" valign="top">

**Example scenario (no test data):** **`TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED`**<br><br>**Step 1: Is there a TC?** No. The coverage report lists it under `scenarios.without_test_cases`, so no `TD-TC-…json` file exists.<br><br>**Step 2: Why not?** The coverage report gives the reason: *"deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)"*.<br><br>**Step 3: Action.** The SME decides on the context → the generator regenerates → TCs and TDs are created.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r10"></a>10

</td>
<td align="left" valign="top">

**All 555 TCs** (rules are only checked inside other tests)<br>Source: `incomm_stored_value\test_cases\coverage_report.json` → `rules`:<br>• `linked_request_rules` = **463**<br>• `tested_by_own_test_case` = **0**<br>• `referenced_on_happy_paths` = **463**<br>• `response_check_rules` = **19**

</td>
<td align="left" valign="top">

**Coverage gap**<br>(no dedicated test per spec rule)

</td>
<td align="left" valign="top">

**None of the 463 request rules has its own dedicated test case.**<br><br>The generator linked **463** spec rules to the request messages of this BR. `referenced_on_happy_paths` = 463: they are checked as side conditions inside happy-path tests, and `tested_by_own_test_case` = **0**. This BR has 128 negative / boundary TCs (`negative_share` = 0.231).<br><br>**Effect:** a happy path proves that a correct message is accepted; it does not prove that a wrong one is rejected.<br><br>**Fix:** treat the rule coverage as indirect only, and add focused negative TCs for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry), each breaking **one** rule.

</td>
<td align="left" valign="top">

**Example test case:** **TC-018177** (BR17_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**File:** `TD-TC-018177.json`<br><br>**Step 1: What the TC carries.** **8 `rule_checks`**, for example:<br>• **`LEG-TXN-TYPE`**: Prompt Code positions 1-1 must be in `0` (*Appendix G Transaction Type of the leg (element 78 p.400-401)*); sent `0` ✅<br>• **`LEG-CARD-TYPE`**: Prompt Code positions 2-4 must be in `078` (*Appendix E card type (element 78 p.400-401)*); sent `078` ✅<br>• **`LEG-ENTRY-MODE`**: Table 005 positions 1-2 must be in `05` (*Appendix J PAN Entry Mode (Table 005 positions 1-2, p.638; follow-on 90 → 02)*); sent `05` ✅<br><br>**Step 2: What this proves.** Only that a **correct** value is accepted.<br><br>**Step 3: What is missing.** The coverage report counts `tested_by_own_test_case` = 0: no TC was built to break one of these rules on its own and expect the decline.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r11"></a>11

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-018190 → TD-TC-018190.step1.purchase.json, TD-TC-018190.step2.reversal.json, TD-TC-018190.step3.totals.json (NEEDS_SME `6ce98dc3`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (219):**<br>TC-018183 to TC-018185 (3 TCs)<br>TC-018187 to TC-018189 (3 TCs)<br>TC-018200 to TC-018202 (3 TCs)<br>TC-018204 to TC-018207 (4 TCs)<br>TC-018211<br>TC-018218 to TC-018220 (3 TCs)<br>TC-018222 to TC-018225 (4 TCs)<br>TC-018234 to TC-018236 (3 TCs)<br>TC-018238 to TC-018241 (4 TCs)<br>TC-018250 to TC-018252 (3 TCs)<br>TC-018254 to TC-018257 (4 TCs)<br>TC-018266 to TC-018268 (3 TCs)<br>TC-018270 to TC-018273 (4 TCs)<br>TC-018282 to TC-018284 (3 TCs)<br>TC-018286 to TC-018289 (4 TCs)<br>TC-018298 to TC-018300 (3 TCs)<br>TC-018302 to TC-018305 (4 TCs)<br>TC-018326, TC-018328, TC-018329, TC-018334, TC-018335, TC-018366<br>TC-018368, TC-018369, TC-018374, TC-018375, TC-018385, TC-018404<br>TC-018406, TC-018407, TC-018410, TC-018411, TC-018441, TC-018443<br>TC-018444, TC-018447, TC-018448, TC-018474, TC-018476, TC-018477<br>TC-018480, TC-018481, TC-018507, TC-018509, TC-018510, TC-018513<br>TC-018514, TC-018539, TC-018541, TC-018542, TC-018545, TC-018546<br>TC-018573, TC-018575, TC-018576, TC-018579, TC-018580<br>TC-018589 to TC-018591 (3 TCs)<br>TC-018593 to TC-018595 (3 TCs)<br>TC-018597, TC-018598, TC-018600, TC-018601, TC-018603, TC-018604<br>TC-018606, TC-018607, TC-018609, TC-018610, TC-018612, TC-018613<br>TC-018615 to TC-018617 (3 TCs)<br>TC-018619 to TC-018621 (3 TCs)<br>TC-018623, TC-018624, TC-018626, TC-018627, TC-018629, TC-018630<br>TC-018632, TC-018633, TC-018635, TC-018636, TC-018638, TC-018639<br>TC-018641, TC-018642, TC-018646, TC-018647, TC-018649, TC-018650<br>TC-018652, TC-018653, TC-018655, TC-018656, TC-018658, TC-018659<br>TC-018661, TC-018662, TC-018666, TC-018667, TC-018669, TC-018670<br>TC-018672, TC-018673, TC-018675, TC-018676, TC-018678, TC-018679<br>TC-018681, TC-018682, TC-018686, TC-018687, TC-018689, TC-018690<br>TC-018692, TC-018693, TC-018695, TC-018696, TC-018698, TC-018699<br>TC-018701, TC-018702, TC-018706, TC-018707, TC-018709, TC-018710<br>TC-018712, TC-018713, TC-018715, TC-018716, TC-018718, TC-018719<br>TC-018721, TC-018722, TC-018726, TC-018727, TC-018729, TC-018730<br>TC-018732, TC-018733, TC-018735, TC-018736, TC-018738, TC-018739<br>TC-018741, TC-018742, TC-018746, TC-018747, TC-018749, TC-018750<br>TC-018752, TC-018753, TC-018755, TC-018756, TC-018758, TC-018759<br>TC-018776, TC-018778, TC-018780, TC-018782, TC-018784, TC-018786<br>TC-018788<br>TC-018805 to TC-018811 (7 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`C-04`

</td>
<td align="left" valign="top">

**The test case accepts several response codes or leaves the expected code open.**<br><br>The definition accepts more than one Response Code (or none) for a step. Without a verified single code the test cannot fail for the right reason; the code must come from BUYPASS or a reference run.<br><br>**Action:** An operation-specific Response Code oracle<br><br>
**Recorded reviews:** `6ce98dc3`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<InComm_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 12](<InComm_Stored_Value_Defect_Demo_Sheet.md#d12>) · [easy-read card 11](<InComm_Stored_Value_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018190** (BR17_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-018190.step1.purchase.json`, `TD-TC-018190.step2.reversal.json`, `TD-TC-018190.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Expected Response Code`<br><br>**Step 2: What the test data sends / setup.** `? (FLAG)` ⚠️<br><br>**Step 3: Conclusion.** Opened the test case definition, its request(s) and sidecar(s); the definition leaves the expected Response Code open (? (FLAG)). Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-018190.step1.purchase.json, TD-TC-018190.step2.reversal.json, TD-TC-018190.step3.totals.json. ⚠️<br><br>**Step 4: Action.** An operation-specific Response Code oracle

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r12"></a>12

</td>
<td align="left" valign="top">

**1 reviewed TC** (2 results)<br>TC-018276 → TD-TC-018276.json (NEEDS_SME `5ba5ccec`, NEEDS_SME `c713de77`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Response tables that depend on a request flag cannot be checked from the request alone.**<br><br>These v2026-5 rules describe tables the host returns (K-034, K-038, K-039, K-044, K-045, K-046, K-047) only when the request sets the matching Table 049 sub-table. The opened requests were checked for the flag, but no captured host response is delivered, so the returned table's presence, value and length cannot be certified from the test data.<br><br>**Action:** Check each returned table against its request flag once a captured host response is available<br><br>**Specification check:**<br>
**ADDINFO-RULE-058** (compendium p.265) [AI review]: "Table 039 returned only when request had I-049/26" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=265>)<br>
**ADDINFO-RULE-061** (compendium p.265) [AI review]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=265>)<br><br>
**Recorded reviews:** `5ba5ccec` · `c713de77`; **NEEDS_SME** 2; confidence `medium` 2<br>**Detailed report:** [technical sheet, AI review](<InComm_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018276** (BR17_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-018276.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/26; response K-039`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; gating sub-table 26 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-018276.json and its sidecar. The request lacks Table 049 sub-table 26, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Check a returned Table 039 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r13"></a>13

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-018182 → TD-TC-018182.json (NEEDS_SME `4ed6ad91`)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**The Incremental Authorization transaction number is still a client / simulator value.**<br><br>Table 082 carries an awaited client value. A single original request with a provisional value cannot show that the number is unique per terminal or that it is repeated on every follow-on of the series.<br><br>**Action:** Unique TTN per open original IA; retained across its series<br><br>**Specification check:**<br>
**VARINFO-RULE-196** (compendium p.263) [AI review]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=263>)<br><br>
**Recorded reviews:** `4ed6ad91`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<InComm_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018182** (BR17_TS1_TC7)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-018182.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 -> Table 082`<br><br>**Step 2: What the test data sends / setup.** `3391; awaiting_client_value` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-018182.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. ⚠️<br><br>**Step 4: Action.** Unique TTN per open original IA; retained across its series

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r14"></a>14

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-018276 → TD-TC-018276.json (NEEDS_SME `e1c5d478`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (58):**<br>TC-018277 to TC-018290 (14 TCs)<br>TC-018523<br>TC-018525 to TC-018528 (4 TCs)<br>TC-018530 to TC-018551 (22 TCs)<br>TC-018555, TC-018609, TC-018610, TC-018635, TC-018636, TC-018655<br>TC-018656, TC-018675, TC-018676, TC-018695, TC-018696, TC-018715<br>TC-018716, TC-018735, TC-018736, TC-018755, TC-018756<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-01`

</td>
<td align="left" valign="top">

**The expiry format for stored credentials (entry mode 10) is not stated in ATL105.**<br><br>The requests use stored-credential entry mode 10. The only expiry-format rule read (MMYY) is for manually keyed cards and cannot decide the stored-credential layout.<br><br>**Action:** Clarify the expiry format for stored credentials<br><br>**Specification check:**<br>
**ELEM-A-RULE-036** (compendium p.80) [AI review]: "Manually keyed card → expiration date MMYY in No. 12" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=80>)<br><br>
**Recorded reviews:** `e1c5d478`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<InComm_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 11](<InComm_Stored_Value_Defect_Demo_Sheet.md#d11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018276** (BR17_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-018276.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 -> CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0131` ⚠️<br><br>**Step 3: Conclusion.** Opened TD-TC-018276.json. The opened request uses stored-credential entry mode 10, not manual entry. The cited MMYY rule is conditional on manually keyed cards and cannot decide the stored-credential layout. ⚠️<br><br>**Step 4: Action.** Clarify the expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r15"></a>15

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-018336 → TD-TC-018336.step1.auth-only.json, TD-TC-018336.step2.completion.json, TD-TC-018336.step3.totals.json (NEEDS_SME `e330a8de`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (7):**<br>TC-018376 → TD-TC-018376.step1.auth-only.json, TD-TC-018376.step2.completion.json, TD-TC-018376.step3.totals.json<br>TC-018412 → TD-TC-018412.step1.auth-only.json, TD-TC-018412.step2.completion.json, TD-TC-018412.step3.totals.json<br>TC-018449 → TD-TC-018449.step1.auth-only.json, TD-TC-018449.step2.completion.json, TD-TC-018449.step3.totals.json<br>TC-018482 → TD-TC-018482.step1.auth-only.json, TD-TC-018482.step2.completion.json, TD-TC-018482.step3.totals.json<br>TC-018515 → TD-TC-018515.step1.auth-only.json, TD-TC-018515.step2.completion.json, TD-TC-018515.step3.totals.json<br>TC-018547 → TD-TC-018547.step1.auth-only.json, TD-TC-018547.step2.completion.json, TD-TC-018547.step3.totals.json<br>TC-018581 → TD-TC-018581.step1.auth-only.json, TD-TC-018581.step2.completion.json, TD-TC-018581.step3.totals.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-02`

</td>
<td align="left" valign="top">

**The AO bucket after an Authorization Only flow is not settled.**<br><br>The grand total excludes the AO category, but the rules read do not settle a separate AO bucket after the flow; the arithmetic finding of the same flow is reviewed separately.<br><br>**Action:** Clarify the AO bucket treatment after the flow<br><br>**Specification check:**<br>
**CODE-RULE-053** (compendium p.292) [AI review]: "Grand total excludes AO, SV1, SV3, SV4, HD" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=292>)<br><br>
**Recorded reviews:** `e330a8de`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<InComm_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 15](<InComm_Stored_Value_Defect_Demo_Sheet.md#d15>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018336** (BR17_TS9_TC30)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-018336.step1.auth-only.json`, `TD-TC-018336.step2.completion.json`, `TD-TC-018336.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 -> AO bucket`<br><br>**Step 2: What the test data sends / setup.** `CC  ` ⚠️<br><br>**Step 3: Conclusion.** Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-018336.step1.auth-only.json, TD-TC-018336.step2.completion.json, TD-TC-018336.step3.totals.json. ⚠️<br><br>**Step 4: Action.** Clarify the AO bucket treatment after the flow

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r16"></a>16

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-018322 → TD-TC-018322.step1.auth-only.json, TD-TC-018322.step2.completion.json (NEEDS_SME `f99cbe45`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (21):**<br>TC-018323 → TD-TC-018323.step1.auth-only.json, TD-TC-018323.step2.completion.json<br>TC-018327 → TD-TC-018327.step1.auth-only.json, TD-TC-018327.step2.completion.json<br>TC-018328 → TD-TC-018328.step1.auth-only.json, TD-TC-018328.step2.completion.json, TD-TC-018328.step3.reversal.json<br>TC-018329 → TD-TC-018329.step1.auth-only.json, TD-TC-018329.step2.completion.json, TD-TC-018329.step3.timeout-reversal.json<br>TC-018330 → TD-TC-018330.step1.auth-only.json, TD-TC-018330.step2.completion.json<br>TC-018331 → TD-TC-018331.step1.auth-only.json, TD-TC-018331.step2.completion.json<br>TC-018332 → TD-TC-018332.step1.auth-only.json, TD-TC-018332.step2.completion.json<br>TC-018333 → TD-TC-018333.step1.auth-only.json, TD-TC-018333.step2.completion.json<br>TC-018336 → TD-TC-018336.step1.auth-only.json, TD-TC-018336.step2.completion.json, TD-TC-018336.step3.totals.json<br>TC-018342 → TD-TC-018342.step1.auth-only.json, TD-TC-018342.step2.completion.json<br>TC-018361 → TD-TC-018361.step1.auth-only.json, TD-TC-018361.step2.completion.json<br>TC-018362 → TD-TC-018362.step1.auth-only.json, TD-TC-018362.step2.completion.json<br>TC-018367 → TD-TC-018367.step1.auth-only.json, TD-TC-018367.step2.completion.json<br>TC-018368 → TD-TC-018368.step1.auth-only.json, TD-TC-018368.step2.completion.json, TD-TC-018368.step3.reversal.json<br>TC-018369 → TD-TC-018369.step1.auth-only.json, TD-TC-018369.step2.completion.json, TD-TC-018369.step3.timeout-reversal.json<br>TC-018370 → TD-TC-018370.step1.auth-only.json, TD-TC-018370.step2.completion.json<br>TC-018371 → TD-TC-018371.step1.auth-only.json, TD-TC-018371.step2.completion.json<br>TC-018372 → TD-TC-018372.step1.auth-only.json, TD-TC-018372.step2.completion.json<br>TC-018373 → TD-TC-018373.step1.auth-only.json, TD-TC-018373.step2.completion.json<br>TC-018376 → TD-TC-018376.step1.auth-only.json, TD-TC-018376.step2.completion.json, TD-TC-018376.step3.totals.json<br>TC-018380 → TD-TC-018380.step1.auth-only.json, TD-TC-018380.step2.completion.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-05`

</td>
<td align="left" valign="top">

**Chip data on an EMV completion: the requirement is to be confirmed.**<br><br>The completion of an EMV authorization carries no chip-data segment; no compendium rule read decides this completion-specific requirement.<br><br>**Action:** BUYPASS-confirmed chip-data requirements for this EMV completion<br><br>
**Recorded reviews:** `f99cbe45`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<InComm_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 14](<InComm_Stored_Value_Defect_Demo_Sheet.md#d14>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018322** (BR17_TS9_TC16)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Authorization Only → Purchase/Capture with Sequence Number not matching the original → declined<br>**File:** `TD-TC-018322.step1.auth-only.json`, `TD-TC-018322.step2.completion.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 -> Segment 130`<br><br>**Step 2: What the test data sends / setup.** `(absent)` ⚠️<br><br>**Step 3: Conclusion.** Opened the original EMV request, the completion and their sidecars. The completion carries no chip-data segment; the worklist supplies no compendium basis that decides this completion-specific requirement. Files opened: TD-TC-018322.step1.auth-only.json, TD-TC-018322.step2.completion.json. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed chip-data requirements for this EMV completion

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r17"></a>17

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-018590 → TD-TC-018590.step1.return.json, TD-TC-018590.step2.totals.json (NEEDS_SME `e7977792`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (7):**<br>TC-018594 → TD-TC-018594.step1.return.json, TD-TC-018594.step2.totals.json<br>TC-018598 → TD-TC-018598.step1.return.json, TD-TC-018598.step2.totals.json<br>TC-018601 → TD-TC-018601.step1.return.json, TD-TC-018601.step2.totals.json<br>TC-018604 → TD-TC-018604.step1.return.json, TD-TC-018604.step2.totals.json<br>TC-018607 → TD-TC-018607.step1.return.json, TD-TC-018607.step2.totals.json<br>TC-018610 → TD-TC-018610.step1.return.json, TD-TC-018610.step2.totals.json<br>TC-018613 → TD-TC-018613.step1.return.json, TD-TC-018613.step2.totals.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)<br>`S-06`

</td>
<td align="left" valign="top">

**ATL105 does not define the sign of a negative totals amount after a return.**<br><br>A Merchandise Return reduces the dollar total; no signed representation of a negative amount is defined and the sidecars await the device totals.<br><br>**Action:** BUYPASS-confirmed encoding of a negative amount after the return<br><br>**Specification check:**<br>
**CODE-RULE-052** (compendium p.292) [AI review]: "Merchandise Return +count/−amount" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=292>)<br><br>
**Recorded reviews:** `e7977792`; **NEEDS_SME** 1; confidence `medium` 1<br>**Detailed report:** [technical sheet, AI review](<InComm_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 16](<InComm_Stored_Value_Defect_Demo_Sheet.md#d16>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018590** (BR17_TS17_TC3)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-018590.step1.return.json`, `TD-TC-018590.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 -> totals`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-018590.step1.return.json, TD-TC-018590.step2.totals.json. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed encoding of a negative amount after the return

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r18"></a>18

</td>
<td align="left" valign="top">

**553 TCs** (validator rule `TERMINAL_PLACEHOLDER`)<br>TC-018177 to TC-018192 (16 TCs)<br>TC-018194 to TC-018209 (16 TCs)<br>TC-018211 to TC-018226 (16 TCs)<br>TC-018228 to TC-018242 (15 TCs)<br>TC-018244 to TC-018258 (15 TCs)<br>TC-018260 to TC-018274 (15 TCs)<br>TC-018276 to TC-018290 (15 TCs)<br>TC-018292 to TC-018306 (15 TCs)<br>TC-018308 to TC-018344 (37 TCs)<br>TC-018346 to TC-018382 (37 TCs)<br>TC-018384 to TC-018387 (4 TCs)<br>TC-018389 to TC-018392 (4 TCs)<br>TC-018394 to TC-018402 (9 TCs)<br>TC-018404 to TC-018417 (14 TCs)<br>TC-018420 to TC-018424 (5 TCs)<br>TC-018426 to TC-018429 (4 TCs)<br>TC-018431 to TC-018439 (9 TCs)<br>TC-018441 to TC-018454 (14 TCs)<br>TC-018457<br>TC-018459 to TC-018462 (4 TCs)<br>TC-018464 to TC-018472 (9 TCs)<br>TC-018474 to TC-018487 (14 TCs)<br>TC-018490<br>TC-018492 to TC-018495 (4 TCs)<br>TC-018497 to TC-018505 (9 TCs)<br>TC-018507 to TC-018520 (14 TCs)<br>TC-018523<br>TC-018525 to TC-018528 (4 TCs)<br>TC-018530 to TC-018551 (22 TCs)<br>TC-018555, TC-018556<br>TC-018558 to TC-018561 (4 TCs)<br>TC-018563 to TC-018571 (9 TCs)<br>TC-018573 to TC-018586 (14 TCs)<br>TC-018589 to TC-018591 (3 TCs)<br>TC-018593 to TC-018595 (3 TCs)<br>TC-018597, TC-018598, TC-018600, TC-018601, TC-018603, TC-018604<br>TC-018606, TC-018607, TC-018609, TC-018610, TC-018612, TC-018613<br>TC-018615 to TC-018617 (3 TCs)<br>TC-018619 to TC-018621 (3 TCs)<br>TC-018623, TC-018624, TC-018626, TC-018627, TC-018629, TC-018630<br>TC-018632, TC-018633, TC-018635, TC-018636, TC-018638, TC-018639<br>TC-018641, TC-018642<br>TC-018644 to TC-018647 (4 TCs)<br>TC-018649, TC-018650, TC-018652, TC-018653, TC-018655, TC-018656<br>TC-018658, TC-018659, TC-018661, TC-018662<br>TC-018664 to TC-018667 (4 TCs)<br>TC-018669, TC-018670, TC-018672, TC-018673, TC-018675, TC-018676<br>TC-018678, TC-018679, TC-018681, TC-018682<br>TC-018684 to TC-018687 (4 TCs)<br>TC-018689, TC-018690, TC-018692, TC-018693, TC-018695, TC-018696<br>TC-018698, TC-018699, TC-018701, TC-018702<br>TC-018704 to TC-018707 (4 TCs)<br>TC-018709, TC-018710, TC-018712, TC-018713, TC-018715, TC-018716<br>TC-018718, TC-018719, TC-018721, TC-018722<br>TC-018724 to TC-018727 (4 TCs)<br>TC-018729, TC-018730, TC-018732, TC-018733, TC-018735, TC-018736<br>TC-018738, TC-018739, TC-018741, TC-018742<br>TC-018744 to TC-018747 (4 TCs)<br>TC-018749, TC-018750, TC-018752, TC-018753, TC-018755, TC-018756<br>TC-018758, TC-018759<br>TC-018761 to TC-018790 (30 TCs)<br>TC-018792, TC-018793, TC-018795, TC-018797, TC-018799, TC-018801<br>TC-018803<br>TC-018805 to TC-018820 (16 TCs)<br>TC-018822, TC-018823<br>TC-018825 to TC-018827 (3 TCs)<br>TC-018829 to TC-018831 (3 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Terminal Identifier is a generated placeholder)<br>`I-01`

</td>
<td align="left" valign="top">

**The Terminal Identifier is a generated placeholder, yet the test cases are marked ready.**<br><br>**What the validator reports:**<br>• The Terminal Identifier is a placeholder: The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.<br><br>**BA explanation:** *"Every request uses a made-up terminal. BUYPASS only accepts terminals it has set up, so these tests cannot run until the real Terminal ID is supplied - and they should not be 'ready' until then."*<br><br>**Expected:** Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.<br><br>**How to check:** merchant_provenance = placeholder; flags MERCHANT_PLACEHOLDER.<br><br>**Action:**<br>• Client / BUYPASS supply the real Terminal Identifier of the merchant's terminal; every step uses it and the Segment 100 length is recalculated.<br>• A test case with a placeholder terminal has a status other than 'ready'.<br>• A regression check flags 'ready' test cases whose merchant is a placeholder.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "The Terminal Identifier must be assigned by and set up at BUYPASS." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code)." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br><br>
**Detailed report:** [technical sheet, Defect 5](<InComm_Stored_Value_Defect_Demo_Sheet.md#d5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018177** (BR17_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-018177.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5564258098230916`**<br>• **Card Discretionary Block Data** = **`31012013746667380410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`** ⚠️<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is awaited.** The Terminal Identifier is a placeholder ⚠️<br>• **Where** = `Standard Message Data Segment -> TerminalIdentifier (every step)`<br>• **Actual** = `JX41894821001` ⚠️<br>• **Expected** = Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location.<br><br>**Why:** The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r19"></a>19

</td>
<td align="left" valign="top">

**144 TCs** (validator rules: `EMV_CA_CHECKSUM_SAMPLE` 144, `EMV_PLACEHOLDER_CRYPTO` 144, `EMV_CONTACTLESS_TEMPLATE` 74)<br>TC-018177 to TC-018192 (16 TCs)<br>TC-018194 to TC-018209 (16 TCs)<br>TC-018308 to TC-018344 (37 TCs)<br>TC-018346 to TC-018382 (37 TCs)<br>TC-018384<br>TC-018589 to TC-018591 (3 TCs)<br>TC-018593 to TC-018595 (3 TCs)<br>TC-018615 to TC-018617 (3 TCs)<br>TC-018619 to TC-018621 (3 TCs)<br>TC-018761, TC-018762, TC-018768, TC-018769<br>TC-018775 to TC-018778 (4 TCs)<br>TC-018789, TC-018790, TC-018792, TC-018793, TC-018805, TC-018806<br>TC-018812, TC-018813<br>TC-018820 to TC-018823 (4 TCs)<br>TC-018825 to TC-018827 (3 TCs)<br>TC-018830, TC-018831<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(EMV chip data is generated, not from a card / simulator)<br>`I-04`

</td>
<td align="left" valign="top">

**EMV chip data is generated, not captured from a card or simulator.**<br><br>**What the validator reports:**<br>• The CA Public Key File Checksum is a sample value: The format is right (25 digits), but the value must be the checksum received in the device's last CA Public Key File Load; the test case marks it as a configured test-data value.<br>• Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders: ATL105 requires the exact values from the card-to-terminal interface; generated values cannot be authenticated by the issuer.<br>• Contactless chip data reuses the contact tag set: The contactless request carries the same tags as the contact requests and no contactless-specific tag (9F6E, 9F6D, 9F7C, 9F66). ATL105 Appendix R lists an example only, so this cannot be decided from the spec.<br><br>**BA explanation:** *"Cryptogram, counters and terminal results in the chip data are generated values. The issuer cannot validate them, so the test needs chip data from the client's test card or simulator."*<br><br>**Expected:** Confirm the checksum of the host's current CA Public Key file before execution. Produce the chip data with a card simulator / HSM before execution.<br><br>**How to check:** See the EMV finding text in the guide / sheet.<br><br>**Action:**<br>• Element 190 comes from the client's test card or simulator; the CA Public Key checksum comes from the current key load.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.470** (printed 13-137), Element 187 CA Public Key File Checksum (Chapter 13): "Once received, the checksum must be used for all subsequent EMV transaction requests from this device." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=470>)<br>
**ATL105 2026-3, PDF p.471** (printed 13-138), Element 190 EMV Chip Data (Chapter 13): "All data elements must contain the exact values that were present on the card to terminal interface." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=471>)<br>
**ATL105 2026-3, PDF p.690** (printed Appendix R-1), Appendix R. EMV Chip Data Example: "The below table does not contain complete list of tags." - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=690>)<br><br>
**Detailed report:** [technical sheet, Defect 9](<InComm_Stored_Value_Defect_Demo_Sheet.md#d9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018177** (BR17_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-018177.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5564258098230916`**<br>• **Card Discretionary Block Data** = **`31012013746667380410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.** ⚠️<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is awaited.** The CA Public Key File Checksum is a sample value ⚠️<br>• **Where** = `EMV Request Data Segment -> CAPublicKeyFileChecksum (every EMV request)`<br>• **Actual** = `2012091700000100000102171` ⚠️<br>• **Expected** = Confirm the checksum of the host's current CA Public Key file before execution.<br><br>**Why:** The format is right (25 digits), but the value must be the checksum received in the device's last CA Public Key File Load; the test case marks it as a configured test-data value.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r20"></a>20

</td>
<td align="left" valign="top">

**92 TCs** (validator rule `TOTALS_VERSION_PLACEHOLDER`)<br>TC-018190, TC-018191, TC-018207, TC-018208, TC-018225, TC-018226<br>TC-018241, TC-018242, TC-018257, TC-018258, TC-018273, TC-018274<br>TC-018289, TC-018290, TC-018305, TC-018306<br>TC-018335 to TC-018337 (3 TCs)<br>TC-018375 to TC-018377 (3 TCs)<br>TC-018411 to TC-018413 (3 TCs)<br>TC-018448 to TC-018450 (3 TCs)<br>TC-018481 to TC-018483 (3 TCs)<br>TC-018514 to TC-018516 (3 TCs)<br>TC-018546 to TC-018548 (3 TCs)<br>TC-018580 to TC-018582 (3 TCs)<br>TC-018590, TC-018594, TC-018598, TC-018601, TC-018604, TC-018607<br>TC-018610, TC-018613, TC-018616, TC-018620, TC-018624, TC-018627<br>TC-018630, TC-018633, TC-018636, TC-018639, TC-018642, TC-018647<br>TC-018650, TC-018653, TC-018656, TC-018659, TC-018662, TC-018667<br>TC-018670, TC-018673, TC-018676, TC-018679, TC-018682, TC-018687<br>TC-018690, TC-018693, TC-018696, TC-018699, TC-018702, TC-018707<br>TC-018710, TC-018713, TC-018716, TC-018719, TC-018722, TC-018727<br>TC-018730, TC-018733, TC-018736, TC-018739, TC-018742, TC-018747<br>TC-018750, TC-018753, TC-018756, TC-018759<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Totals Request device versions are generated placeholders)<br>`I-05`

</td>
<td align="left" valign="top">

**Totals Request device versions are generated placeholders.**<br><br>**What the validator reports:**<br>• The device version fields of the Totals Request are generated values: ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.<br><br>**Expected:** Use the versions of the certified device that runs the test.<br><br>**How to check:** Hardware/Software/Firmware Version hold random strings.<br><br>**Action:**<br>• Client to supply the versions of the certified device.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.379** (printed 13-46), Element 43 Hardware Version (Chapter 13): "Fixed length of four or eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=379>)<br>
**ATL105 2026-3, PDF p.407** (printed 13-74), Element 96 Software Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=407>)<br>
**ATL105 2026-3, PDF p.377** (printed 13-44), Element 39 Firmware Version (Chapter 13): "Fixed length of eight alphanumeric characters" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=377>)<br><br>
**Detailed report:** [technical sheet, Defect 13](<InComm_Stored_Value_Defect_Demo_Sheet.md#d13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018190** (BR17_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-018190.step1.purchase.json`, `TD-TC-018190.step2.reversal.json`, `TD-TC-018190.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-018190.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5565098374252963`**<br>• **Card Discretionary Block Data** = **`28092013224373987610`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-018190.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5565098374252963`**<br>• **Card Discretionary Block Data** = **`2809`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Approval Number** = **`9HM89F`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-018190.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`** ⚠️<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = **`990`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Totals Date** = **`111111`**<br>• **Currency Code** = **`840`**<br>• **Card Label** = **`CC  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`**<br>• **Grand Total** = **`00000000`**<br><br>**What is awaited.** The device version fields of the Totals Request are generated values ⚠️<br>• **Where** = `TD-TC-018190.step3.totals.json -> Totals Data Segment`<br>• **Actual** = `G2F09JV4, 6RTI8DPY, 244VHX1O` ⚠️<br>• **Expected** = Use the versions of the certified device that runs the test.<br><br>**Why:** ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r21"></a>21

</td>
<td align="left" valign="top">

**553 TCs** (validator rule `KB_DECLARED_STAND_IN`)<br>Reviewed by the AI: TC-018177 (CONFIRMED `c19493a4`), TC-018178 (CONFIRMED `a4adba8c`)<br>TC-018177 to TC-018192 (16 TCs)<br>TC-018194 to TC-018209 (16 TCs)<br>TC-018211 to TC-018226 (16 TCs)<br>TC-018228 to TC-018242 (15 TCs)<br>TC-018244 to TC-018258 (15 TCs)<br>TC-018260 to TC-018274 (15 TCs)<br>TC-018276 to TC-018290 (15 TCs)<br>TC-018292 to TC-018306 (15 TCs)<br>TC-018308 to TC-018344 (37 TCs)<br>TC-018346 to TC-018382 (37 TCs)<br>TC-018384 to TC-018387 (4 TCs)<br>TC-018389 to TC-018392 (4 TCs)<br>TC-018394 to TC-018402 (9 TCs)<br>TC-018404 to TC-018417 (14 TCs)<br>TC-018420 to TC-018424 (5 TCs)<br>TC-018426 to TC-018429 (4 TCs)<br>TC-018431 to TC-018439 (9 TCs)<br>TC-018441 to TC-018454 (14 TCs)<br>TC-018457<br>TC-018459 to TC-018462 (4 TCs)<br>TC-018464 to TC-018472 (9 TCs)<br>TC-018474 to TC-018487 (14 TCs)<br>TC-018490<br>TC-018492 to TC-018495 (4 TCs)<br>TC-018497 to TC-018505 (9 TCs)<br>TC-018507 to TC-018520 (14 TCs)<br>TC-018523<br>TC-018525 to TC-018528 (4 TCs)<br>TC-018530 to TC-018551 (22 TCs)<br>TC-018555, TC-018556<br>TC-018558 to TC-018561 (4 TCs)<br>TC-018563 to TC-018571 (9 TCs)<br>TC-018573 to TC-018586 (14 TCs)<br>TC-018589 to TC-018591 (3 TCs)<br>TC-018593 to TC-018595 (3 TCs)<br>TC-018597, TC-018598, TC-018600, TC-018601, TC-018603, TC-018604<br>TC-018606, TC-018607, TC-018609, TC-018610, TC-018612, TC-018613<br>TC-018615 to TC-018617 (3 TCs)<br>TC-018619 to TC-018621 (3 TCs)<br>TC-018623, TC-018624, TC-018626, TC-018627, TC-018629, TC-018630<br>TC-018632, TC-018633, TC-018635, TC-018636, TC-018638, TC-018639<br>TC-018641, TC-018642<br>TC-018644 to TC-018647 (4 TCs)<br>TC-018649, TC-018650, TC-018652, TC-018653, TC-018655, TC-018656<br>TC-018658, TC-018659, TC-018661, TC-018662<br>TC-018664 to TC-018667 (4 TCs)<br>TC-018669, TC-018670, TC-018672, TC-018673, TC-018675, TC-018676<br>TC-018678, TC-018679, TC-018681, TC-018682<br>TC-018684 to TC-018687 (4 TCs)<br>TC-018689, TC-018690, TC-018692, TC-018693, TC-018695, TC-018696<br>TC-018698, TC-018699, TC-018701, TC-018702<br>TC-018704 to TC-018707 (4 TCs)<br>TC-018709, TC-018710, TC-018712, TC-018713, TC-018715, TC-018716<br>TC-018718, TC-018719, TC-018721, TC-018722<br>TC-018724 to TC-018727 (4 TCs)<br>TC-018729, TC-018730, TC-018732, TC-018733, TC-018735, TC-018736<br>TC-018738, TC-018739, TC-018741, TC-018742<br>TC-018744 to TC-018747 (4 TCs)<br>TC-018749, TC-018750, TC-018752, TC-018753, TC-018755, TC-018756<br>TC-018758, TC-018759<br>TC-018761 to TC-018790 (30 TCs)<br>TC-018792, TC-018793, TC-018795, TC-018797, TC-018799, TC-018801<br>TC-018803<br>TC-018805 to TC-018823 (19 TCs)<br>TC-018825 to TC-018827 (3 TCs)<br>TC-018829, TC-018831<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value))<br>`I-12`

</td>
<td align="left" valign="top">

**Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value).**<br><br>**What the validator reports:**<br>• Declared stand-in (awaiting_client_value): Account Number: Declared stand-in: test_data_meta/TD-TC-018177.meta.json lists AccountNumber = '5564258098230916' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5564258098230916'.<br><br>**Why it matters:** Declared stand-in: test_data_meta/TD-TC-018245.step1.purchase.meta.json lists AccountNumber = '5567342158741041' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5567342158741041'.<br><br>**Expected:** Client to supply the value; recalculate the segment length when it is filled in.<br><br>**How to check:** Open the step's test_data_meta/&lt;file&gt;.meta.json: valueSubstitutions lists the field with kind awaiting_client_value; the test case lists it in awaiting_inputs.<br><br>**Action:**<br>• Client to supply the value; recalculate the segment length when it is filled in.<br><br>**AI review:** **CONFIRMED** for TC-018177 (`c19493a4`): Opened TD-TC-018177.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.; **CONFIRMED** for TC-018178 (`a4adba8c`): Opened TD-TC-018178.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected.<br><br>
**Detailed report:** [technical sheet, Defect 10](<InComm_Stored_Value_Defect_Demo_Sheet.md#d10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018177** (BR17_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-018177.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5564258098230916`** ⚠️<br>• **Card Discretionary Block Data** = **`31012013746667380410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is awaited.** Declared stand-in (awaiting_client_value): Account Number ⚠️<br>• **Where** = `TD-TC-018177.json -> Standard Message Data Segment -> AccountNumber`<br>• **Actual** = `5564258098230916` ⚠️<br>• **Expected** = Client to supply the value; recalculate the segment length when it is filled in.<br><br>**Why:** Declared stand-in: test_data_meta/TD-TC-018177.meta.json lists AccountNumber = '5564258098230916' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5564258098230916'.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r22"></a>22

</td>
<td align="left" valign="top">

**All 555 TCs** by status (`status` field in `test_cases.jsonl`):<br>• **`pending_sme`**: **555**<br><br>Scenario mapping (`requirements_scenarios\business_scenarios.json`): `unconfirmed` 284; open SME questions: 66<br><br>Validator result: FAIL 554 · REVIEW 1

</td>
<td align="left" valign="top">

**Execution readiness blocker**

</td>
<td align="left" valign="top">

**None of the 555 test cases is marked ready to run; every test case waits for an SME decision on the scenario mapping.**<br><br>The generator gives every TC a **status**:<br>• **`pending_sme`** (555): the TC's scenario is not confirmed (`scenario_status` = `unconfirmed` on 555 TCs, `requires_sme` = true on 555). The generator's mapping of this BR's dimension pairs waits for an SME answer: `open_pair_questions.json` lists **66** questions (`txn_category-entry_mode` 58, `program-entry_mode` 8).<br><br>**Client inputs named in the TCs** (`awaiting_inputs`, TCs that name them):<br>• Segment 151 client capability: Buypass InComm Market Basket Data format document (CI-039).: 555<br>• Segment 100 Account Number - awaiting a client-supplied value: 553<br>• Segment 100 Card Discretionary Block Data - data read from the card (p.371) of the client's test card, together with its Account Number: 553<br>• Terminal Identifier registered with BUYPASS (the merchant is a placeholder): 500<br>• Segment 105 Card Type Total Amount - the device's totals after this flow (step 1 (PURCHASE) has no card type bucket): 76<br>• Segment 105 Card Type Total Count - the device's totals after this flow (step 1 (PURCHASE) has no card type bucket): 76<br><br>**SME notes in the TCs** (`conformance_notes`): *"EMV AID for INCOMM STORED_VALUE pending SME (SME-EMV-01)"* (144 TCs)<br><br>**Effect:** the run set is generated and validated, but almost none of it can be executed yet.<br><br>**Action:** the SME answers the open mapping questions (unblocks the `pending_sme` TCs), the client supplies the awaited values (rows 18-21), and the generator rechecks the blocked TCs.

</td>
<td align="left" valign="top">

**Test case:** **TC-018177** (BR17_TS1_TC2), the BR's first happy path<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-018177.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Segment 100 (Standard Message), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5564258098230916`**<br>• **Card Discretionary Block Data** = **`31012013746667380410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Terminal Identifier** = **`JX41894821001`**<br><br>**Step 3: Segment 111 (Variable Information), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: Segment 130 (EMV Request), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Why it cannot run yet.**<br>• `status` = `pending_sme`; `scenario_status` = `unconfirmed`; `requires_sme` = `true` ⚠️<br>• Open SME question for scenario `BR17_TS1`: `Q-program-entry_mode-STORED_VALUE-EMV_CONTACT` (pair `program-entry_mode`: *Stored Value* × *EMV Contact Chip*) ⚠️<br>• Awaiting: *"Terminal Identifier of merchant M01 registered with the host (merchants.json terminal_id); JX41894821001 is a same-layout generated value"* ⚠️<br>• Awaiting: *"step 1: 100 Account Number - awaiting a client-supplied value"* ⚠️<br>• Awaiting: *"step 1: 100 Card Discretionary Block Data - data read from the card (p.371) of the client's test card, together with its Account Number"* ⚠️<br>• Awaiting: *"step 1: segment 151 PENDING_CLIENT_CAPABILITY - Buypass InComm Market Basket Data format document (CI-039)."* ⚠️

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r23"></a>23

</td>
<td align="left" valign="top">

**554 TCs** affected; **931 findings** (no test-data change for the rejected examples)<br>Validator rule → findings / TCs:<br>• `FIELD_78` (D-09/D-11) → 831 / 554<br>• `FIELD_105_13` (D-11) → 8 / 8<br>• `COF_INDICATORS_MISSING` (D-09/D-11) → 91 / 59<br>• `X_NEG_PREMISE` (C-02) → 1 / 1

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(rules written for MasterCard Credit)

</td>
<td align="left" valign="top">

**The validator applies MasterCard Credit rules to this stored value BR, so these findings do not fit the card family under test.**<br><br>Validator result of this BR: FAIL 554 of 555 TCs (MasterCard Credit itself: FAIL 34 of 839). The rules concerned:<br>• **`FIELD_78`** expects Prompt Code card type 020 (Credit) on every request (row 24)<br>• **`FIELD_105_13`** expects the CC (MasterCard / Visa) bucket on every Totals Request (row 26)<br>• **`COF_INDICATORS_MISSING`** expects the MasterCard MIT/CIT table (Table 056 sub-table 09) on credential-on-file requests (row 25)<br>• **`X_NEG_PREMISE`** checks the 'not supported' premise of negative tests against the credit card list (row 28)<br><br>**Review:** the AI review rejected the reviewed example of each rule (rows named above). The other findings of the same rules were not reviewed one by one; they stay listed in the easy-read sheet. This is a validator limitation, not proof that every listed request is correct.<br><br>**Action (framework owners):** make these rules network-aware before the next run. **Don't raise them as test-data defects** without checking the card family's own rules.

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** network-specific validation<br><br>**Step 1: Which rules?** The 4 validator rules in column 2. ⚠️<br><br>**Step 2: What was checked.** One reviewed example per rule, rejected with the evidence in its own row.<br><br>**Step 3: What is missing.** The other findings of those rules were not reviewed one by one.<br><br>**Step 4: Action.** Read the rows named in the description, then check the remaining TCs of a rule only if the rule is made network-aware.

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r24"></a>24

</td>
<td align="left" valign="top">

**2 reviewed TCs**<br>TC-018178 → TD-TC-018178.step1.purchase.json, TD-TC-018178.step2.reversal.json (REJECTED `2be3fec3`)<br>TC-018177 → TD-TC-018177.json (REJECTED `83282add`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (552):**<br>TC-018179 to TC-018192 (14 TCs)<br>TC-018194 to TC-018209 (16 TCs)<br>TC-018211 to TC-018226 (16 TCs)<br>TC-018228 to TC-018242 (15 TCs)<br>TC-018244 to TC-018258 (15 TCs)<br>TC-018260 to TC-018274 (15 TCs)<br>TC-018276 to TC-018290 (15 TCs)<br>TC-018292 to TC-018306 (15 TCs)<br>TC-018308 to TC-018344 (37 TCs)<br>TC-018346 to TC-018382 (37 TCs)<br>TC-018384 to TC-018387 (4 TCs)<br>TC-018389 to TC-018392 (4 TCs)<br>TC-018394 to TC-018402 (9 TCs)<br>TC-018404 to TC-018417 (14 TCs)<br>TC-018420 to TC-018424 (5 TCs)<br>TC-018426 to TC-018429 (4 TCs)<br>TC-018431 to TC-018439 (9 TCs)<br>TC-018441 to TC-018454 (14 TCs)<br>TC-018457<br>TC-018459 to TC-018462 (4 TCs)<br>TC-018464 to TC-018472 (9 TCs)<br>TC-018474 to TC-018487 (14 TCs)<br>TC-018490<br>TC-018492 to TC-018495 (4 TCs)<br>TC-018497 to TC-018505 (9 TCs)<br>TC-018507 to TC-018520 (14 TCs)<br>TC-018523<br>TC-018525 to TC-018528 (4 TCs)<br>TC-018530 to TC-018551 (22 TCs)<br>TC-018555, TC-018556<br>TC-018558 to TC-018561 (4 TCs)<br>TC-018563 to TC-018571 (9 TCs)<br>TC-018573 to TC-018586 (14 TCs)<br>TC-018589 to TC-018591 (3 TCs)<br>TC-018593 to TC-018595 (3 TCs)<br>TC-018597, TC-018598, TC-018600, TC-018601, TC-018603, TC-018604<br>TC-018606, TC-018607, TC-018609, TC-018610, TC-018612, TC-018613<br>TC-018615 to TC-018617 (3 TCs)<br>TC-018619 to TC-018621 (3 TCs)<br>TC-018623, TC-018624, TC-018626, TC-018627, TC-018629, TC-018630<br>TC-018632, TC-018633, TC-018635, TC-018636, TC-018638, TC-018639<br>TC-018641, TC-018642<br>TC-018644 to TC-018647 (4 TCs)<br>TC-018649, TC-018650, TC-018652, TC-018653, TC-018655, TC-018656<br>TC-018658, TC-018659, TC-018661, TC-018662<br>TC-018664 to TC-018667 (4 TCs)<br>TC-018669, TC-018670, TC-018672, TC-018673, TC-018675, TC-018676<br>TC-018678, TC-018679, TC-018681, TC-018682<br>TC-018684 to TC-018687 (4 TCs)<br>TC-018689, TC-018690, TC-018692, TC-018693, TC-018695, TC-018696<br>TC-018698, TC-018699, TC-018701, TC-018702<br>TC-018704 to TC-018707 (4 TCs)<br>TC-018709, TC-018710, TC-018712, TC-018713, TC-018715, TC-018716<br>TC-018718, TC-018719, TC-018721, TC-018722<br>TC-018724 to TC-018727 (4 TCs)<br>TC-018729, TC-018730, TC-018732, TC-018733, TC-018735, TC-018736<br>TC-018738, TC-018739, TC-018741, TC-018742<br>TC-018744 to TC-018747 (4 TCs)<br>TC-018749, TC-018750, TC-018752, TC-018753, TC-018755, TC-018756<br>TC-018758, TC-018759<br>TC-018761 to TC-018790 (30 TCs)<br>TC-018792, TC-018793, TC-018795, TC-018797, TC-018799, TC-018801<br>TC-018803<br>TC-018805 to TC-018823 (19 TCs)<br>TC-018825 to TC-018827 (3 TCs)<br>TC-018829 to TC-018831 (3 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-09`, `D-11`

</td>
<td align="left" valign="top">

**The card type belongs to this card family; 020 Credit is not required.**<br><br>The validator expects Prompt Code card type 020 (Credit) on every request; Appendix E-2b lists the sent card type in the network's own card family (debit, EBT, fleet, proprietary, stored value, check, loyalty).<br><br>**Conclusion:** An Appendix E-2b financial card type of the stored value card (SVC) family (078 is listed as '078 Phone Stored value'); not 020 Credit<br><br>**Specification check:**<br>
**compendium p.275** [AI review]: "078 Phone Stored value" - [open compendium](<../../ATL105_Reference_Compendium.pdf#page=275>)<br><br>
**Recorded reviews:** `2be3fec3` · `83282add`; **REJECTED** 2; confidence `high` 2<br>**Detailed report:** [technical sheet, AI review](<InComm_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 2](<InComm_Stored_Value_Defect_Demo_Sheet.md#d2>) · [technical sheet, Defect 6](<InComm_Stored_Value_Defect_Demo_Sheet.md#d6>) · [easy-read card 5](<InComm_Stored_Value_Defect_Sheet_Easy_Read.md#p5>) · [easy-read card 8](<InComm_Stored_Value_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018178** (BR17_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-018178.step1.purchase.json`, `TD-TC-018178.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 -> PromptCode -> CardType`<br><br>**Step 2: What the test data sends / setup.** `0078 (card type 078)` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-018178.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is an InComm Stored Value test and Appendix E-2b lists 078 as a financial Prompt Code card type of the stored value card (SVC) family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** An Appendix E-2b financial card type of the stored value card (SVC) family (078 is listed as '078 Phone Stored value'); not 020 Credit

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r25"></a>25

</td>
<td align="left" valign="top">

**2 reviewed TCs**<br>TC-018277 → TD-TC-018277.step1.purchase.json, TD-TC-018277.step2.reversal.json (REJECTED `a1c1563e`)<br>TC-018276 → TD-TC-018276.json (REJECTED `394fc85e`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (57):**<br>TC-018278 to TC-018290 (13 TCs)<br>TC-018523<br>TC-018525 to TC-018528 (4 TCs)<br>TC-018530 to TC-018551 (22 TCs)<br>TC-018555, TC-018609, TC-018610, TC-018635, TC-018636, TC-018655<br>TC-018656, TC-018675, TC-018676, TC-018695, TC-018696, TC-018715<br>TC-018716, TC-018735, TC-018736, TC-018755, TC-018756<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-09`, `D-11`

</td>
<td align="left" valign="top">

**The MasterCard MIT/CIT table is not required for this card brand.**<br><br>The credential-on-file requests already send Table 032/08 and Table 049/02; the only missing item the validator names is Table 056 sub-table 09, which ATL105 describes for the MasterCard card type.<br><br>**Conclusion:** No Table 056 sub-table 09 for an InComm Stored Value card; the COF indicators 032/08 and 049/02 are sent<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.142** (printed 10-65) [AI review]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=142>)<br><br>
**Recorded reviews:** `a1c1563e` · `394fc85e`; **REJECTED** 2; confidence `high` 2<br>**Detailed report:** [technical sheet, AI review](<InComm_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 6](<InComm_Stored_Value_Defect_Demo_Sheet.md#d6>) · [technical sheet, Defect 2](<InComm_Stored_Value_Defect_Demo_Sheet.md#d2>) · [easy-read card 6](<InComm_Stored_Value_Defect_Sheet_Easy_Read.md#p6>) · [easy-read card 9](<InComm_Stored_Value_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018277** (BR17_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-018277.step1.purchase.json`, `TD-TC-018277.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 1 Segment 111 -> Table 056 sub-table 09`<br><br>**Step 2: What the test data sends / setup.** `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-018277.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is an InComm Stored Value test.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** No Table 056 sub-table 09 for an InComm Stored Value card; the COF indicators 032/08 and 049/02 are sent

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r26"></a>26

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-018337 → TD-TC-018337.step1.auth-only.json, TD-TC-018337.step2.totals.json (REJECTED `62417e3b`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (7):**<br>TC-018377 → TD-TC-018377.step1.auth-only.json, TD-TC-018377.step2.totals.json<br>TC-018413 → TD-TC-018413.step1.auth-only.json, TD-TC-018413.step2.totals.json<br>TC-018450 → TD-TC-018450.step1.auth-only.json, TD-TC-018450.step2.totals.json<br>TC-018483 → TD-TC-018483.step1.auth-only.json, TD-TC-018483.step2.totals.json<br>TC-018516 → TD-TC-018516.step1.auth-only.json, TD-TC-018516.step2.totals.json<br>TC-018548 → TD-TC-018548.step1.auth-only.json, TD-TC-018548.step2.totals.json<br>TC-018582 → TD-TC-018582.step1.auth-only.json, TD-TC-018582.step2.totals.json

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`D-11`

</td>
<td align="left" valign="top">

**The totals card label matches this card family; the CC bucket does not apply.**<br><br>The validator expects the CC bucket of a MasterCard Credit card on every Totals Request; Section 9.2 lists the category that the reviewed label names (AO, TE, DS, DB, FL, PR, CK, EF).<br><br>**Conclusion:** 'AO' (Section 9.2 category of this flow), as sent<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.69** (printed 9-7) [AI review]: "AO Authorization only" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=69>)<br><br>
**Recorded reviews:** `62417e3b`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<InComm_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 6](<InComm_Stored_Value_Defect_Demo_Sheet.md#d6>) · [easy-read card 10](<InComm_Stored_Value_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018337** (BR17_TS9_TC31)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only approved → Totals Request<br>**File:** `TD-TC-018337.step1.auth-only.json`, `TD-TC-018337.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 105 -> CardLabel`<br><br>**Step 2: What the test data sends / setup.** `'AO'` ✅ *verified as sent; the reported problem does not apply*<br><br>**Step 3: Conclusion.** Opened TD-TC-018337.step1.auth-only.json, TD-TC-018337.step2.totals.json. The totals request (line 20) uses the 'AO' category and every financial step is an Authorization Only, which Section 9.2 groups under 'AO'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** 'AO' (Section 9.2 category of this flow), as sent

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r27"></a>27

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-018179 → TD-TC-018179.step1.purchase.json, TD-TC-018179.step2.reversal.json (REJECTED `e955527c`)<br><br>**Other TCs with the same validator finding, not reviewed one by one (33):**<br>TC-018181, TC-018196, TC-018198, TC-018214, TC-018216, TC-018230<br>TC-018232, TC-018246, TC-018248, TC-018262, TC-018264, TC-018278<br>TC-018280, TC-018294, TC-018296, TC-018321, TC-018323, TC-018360<br>TC-018362, TC-018399, TC-018401, TC-018436, TC-018438, TC-018469<br>TC-018471, TC-018502, TC-018504, TC-018535, TC-018537, TC-018568<br>TC-018570, TC-018821, TC-018828<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`C-07`

</td>
<td align="left" valign="top">

**The 'different terminal' is an environment value, not a test-data defect.**<br><br>The second terminal of a different-terminal test is generated; the recorded BA/dev decision classes it as an environment value assigned by BUYPASS. Where Segment 100 is deliberately omitted there is no terminal at all.<br><br>**Conclusion:** A second terminal assigned and set up by BUYPASS for execution<br><br>
**Recorded reviews:** `e955527c`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<InComm_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 8](<InComm_Stored_Value_Defect_Demo_Sheet.md#d8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018179** (BR17_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-018179.step1.purchase.json`, `TD-TC-018179.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 -> TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1 JX41894821001)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened TD-TC-018179.step1.purchase.json, TD-TC-018179.step2.reversal.json and their sidecars. The different-terminal step deliberately uses a second generated Terminal Identifier (JX41894821002); the recorded BA/dev decision for C-07 classes this generated terminal as an environment value that BUYPASS assigns at execution, not a test-data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** A second terminal assigned and set up by BUYPASS for execution

</td>
</tr>
<tr>
<td align="left" valign="top">

<a id="r28"></a>28

</td>
<td align="left" valign="top">

**1 reviewed TC**<br>TC-018423 → TD-TC-018423.json (REJECTED `ddb80ac1`)

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(finding rejected for the reviewed example; no TD change)<br>`C-02`

</td>
<td align="left" valign="top">

**The 'not supported' premise of the negative test is grounded for this card family.**<br><br>The validator checks the premise against the credit card list of Section 10.1.2; the card family's own list of supported transactions does not include the transaction under test.<br><br>**Conclusion:** Keep the negative test: Mail/Phone Reversal is not a supported stored value card (SVC) transaction<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.126** (printed 10-49) [AI review]: "The following point-of-sale transactions are supported for SVC processing:" - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=126>)<br><br>
**Recorded reviews:** `ddb80ac1`; **REJECTED** 1; confidence `high` 1<br>**Detailed report:** [technical sheet, AI review](<InComm_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>) · [technical sheet, Defect 4](<InComm_Stored_Value_Defect_Demo_Sheet.md#d4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018423** (BR17_TS11_TC34)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 InComm Stored Value card (transaction not supported) → declined<br>**File:** `TD-TC-018423.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Test objective (negative premise)`<br><br>**Step 2: What the test data sends / setup.** `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 InComm Stored Value card (transaction not supported) ->` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Opened TD-TC-018423.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of InComm Stored Value: the stored value card (SVC) list of supported transactions does not include Mail/Phone Reversal, so the negative premise is grounded.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to the test data for this finding.<br><br>**Step 4: Action.** Keep the negative test: Mail/Phone Reversal is not a supported stored value card (SVC) transaction

</td>
</tr>
</tbody>
</table>
