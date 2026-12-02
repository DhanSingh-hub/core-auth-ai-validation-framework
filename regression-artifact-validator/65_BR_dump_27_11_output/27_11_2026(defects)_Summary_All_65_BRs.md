# Run Set 27-11-2026 (65 BR dump): Defect Summary of all 65 BRs (ATL105 2026-4)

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

Run folder

</td>
<td align="left" valign="top">

[`65_BR_dump_27_11`](<../../../../../../Downloads/65_BR_dump_27_11>) - 65 BRs (BR1-BR65, one network folder per BR): 25,541 TCs, 41,828 TD files

</td>
</tr>
<tr>
<td align="left" valign="top">

Specification

</td>
<td align="left" valign="top">

BUYPASS Platform ATL105 Message Format Specifications **2026-4** (the builds' spec version); PDF pages as the knowledge base prints them, rules from the ATL105 v2026-5 compendium

</td>
</tr>
<tr>
<td align="left" valign="top">

Build

</td>
<td align="left" valign="top">

65 builds `atl105-full-generated-…` of one generator run: run id `20261127T140204857886Z` (65); state `CANDIDATE` (65)

</td>
</tr>
<tr>
<td align="left" valign="top">

Per-BR defect sheets

</td>
<td align="left" valign="top">

**65**, one in each BR folder (`<network>\27_11_2026(defects)_BRnn_<Brand>.md`), in the layout of `24_11_2026(defects).md`; 1,644 rows in total; links in section 1

</td>
</tr>
<tr>
<td align="left" valign="top">

Consolidated sheet

</td>
<td align="left" valign="top">

[Final Defect Sheet_All_Networks.md](<Final Defect Sheet_All_Networks.md>) (all BRs in one table, layout of the MasterCard final defect sheet)

</td>
</tr>
<tr>
<td align="left" valign="top">

Validation

</td>
<td align="left" valign="top">

validator (sum of the BRs): FAIL 23,693 · BLOCKED 1,806 · REVIEW 42; AI review: 1,659 recorded results (NEEDS_SME 728 · REJECTED 360 · CONFIRMED 281 · COMPLIANT 280 · NEW_DEFECT 10); `finalize` citation problems 0 in 65 of 65 BRs

</td>
</tr>
</tbody>
</table>

**How to read this summary:** section 1 has one line per BR: the number of rows of each group in its defect sheet, the confirmed defects and the link to the sheet. Sections 2-7 take each kind of defect across the BRs, with links straight to the row of each BR sheet (`BRn rN` = BR n, row N). Every BR sheet uses the same row groups:

<table>
<thead>
<tr>
<th align="left" valign="top">Group</th>
<th align="left" valign="top">Who acts</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

**Test data defects**: the message itself breaks the spec (confirmed by the AI review, or reported by the validator and still to be confirmed)

</td>
<td align="left" valign="top">

Generator team fixes the test data

</td>
</tr>
<tr>
<td align="left" valign="top">

**Test design / labelling defects**: the test case is built, labelled or cited wrongly

</td>
<td align="left" valign="top">

Generator team fixes the test case

</td>
</tr>
<tr>
<td align="left" valign="top">

**Coverage gaps**: spec codes, scenarios or rules that are not tested (the generator's own coverage report)

</td>
<td align="left" valign="top">

Generator team adds TCs, or SME records an exclusion

</td>
</tr>
<tr>
<td align="left" valign="top">

**Open items**: cannot be decided from the spec alone, or waiting for client values

</td>
<td align="left" valign="top">

SME / client

</td>
</tr>
<tr>
<td align="left" valign="top">

**Validator (framework) defects**: the checking tool wrongly flagged correct data (rejected by the AI review for the reviewed example)

</td>
<td align="left" valign="top">

Framework owners (no test-data change)

</td>
</tr>
</tbody>
</table>

## 1. Defects per BR

<table>
<thead>
<tr>
<th align="left" valign="top">BR</th>
<th align="left" valign="top">Network (card family)</th>
<th align="left" valign="top">TCs / TD files</th>
<th align="left" valign="top">Validator result</th>
<th align="left" valign="top">Test data defects</th>
<th align="left" valign="top">Test design / labelling</th>
<th align="left" valign="top">Coverage gaps</th>
<th align="left" valign="top">Open items</th>
<th align="left" valign="top">Validator defects</th>
<th align="left" valign="top">Ready to run</th>
<th align="left" valign="top">Confirmed defects (rows)</th>
<th align="left" valign="top">Defect sheet</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

**BR1**

</td>
<td align="left" valign="top">

American Express Credit (Credit)

</td>
<td align="left" valign="top">

811 / 1,404

</td>
<td align="left" valign="top">

FAIL 810 · REVIEW 1

</td>
<td align="left" valign="top">

1 confirmed, 0 reported

</td>
<td align="left" valign="top">

0 confirmed, 3 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

3 of 811

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 28 TCs) - [BR1 r1](<american_express_credit/27_11_2026(defects)_BR01_American_Express_Credit.md#r1>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR01_American_Express_Credit.md](<american_express_credit/27_11_2026(defects)_BR01_American_Express_Credit.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR2**

</td>
<td align="left" valign="top">

Visa Credit (Credit)

</td>
<td align="left" valign="top">

844 / 1,437

</td>
<td align="left" valign="top">

FAIL 843 · REVIEW 1

</td>
<td align="left" valign="top">

1 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 3 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

1 of 844

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 28 TCs) - [BR2 r1](<visa_credit/27_11_2026(defects)_BR02_Visa_Credit.md#r1>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR02_Visa_Credit.md](<visa_credit/27_11_2026(defects)_BR02_Visa_Credit.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR3**

</td>
<td align="left" valign="top">

MasterCard Credit (Credit)

</td>
<td align="left" valign="top">

839 / 1,440

</td>
<td align="left" valign="top">

BLOCKED 804 · FAIL 34 · REVIEW 1

</td>
<td align="left" valign="top">

2 confirmed, 2 reported

</td>
<td align="left" valign="top">

0 confirmed, 4 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

1 of 839

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 28 TCs) - [BR3 r1](<mastercard_credit/27_11_2026(defects)_BR03_MasterCard_Credit.md#r1>)<br>A stored-card purchase is missing its transaction-initiation indicator (`D-11`, 1 TC) - [BR3 r2](<mastercard_credit/27_11_2026(defects)_BR03_MasterCard_Credit.md#r2>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR03_MasterCard_Credit.md](<mastercard_credit/27_11_2026(defects)_BR03_MasterCard_Credit.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR4**

</td>
<td align="left" valign="top">

MasterCard Fleet (Fleet)

</td>
<td align="left" valign="top">

559 / 851

</td>
<td align="left" valign="top">

BLOCKED 3 · FAIL 555 · REVIEW 1

</td>
<td align="left" valign="top">

4 confirmed, 3 reported

</td>
<td align="left" valign="top">

0 confirmed, 4 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

3 of 559

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 16 TCs) - [BR4 r1](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r1>)<br>A negative test also leaves out Table 030, a second violation (`D-09`, 1 TC) - [BR4 r2](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r2>)<br>A stored-card purchase is missing its transaction-initiation indicator (`D-11`, 1 TC) - [BR4 r3](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r3>)<br>A maximum-length boundary test sends a value shorter than the maximum (`D-15`, 1 TC) - [BR4 r4](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r4>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR04_MasterCard_Fleet.md](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR5**

</td>
<td align="left" valign="top">

Discover Network Credit (Credit)

</td>
<td align="left" valign="top">

820 / 1,413

</td>
<td align="left" valign="top">

FAIL 819 · REVIEW 1

</td>
<td align="left" valign="top">

1 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 3 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

3 of 820

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 28 TCs) - [BR5 r1](<discover_network_credit/27_11_2026(defects)_BR05_Discover_Network_Credit.md#r1>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR05_Discover_Network_Credit.md](<discover_network_credit/27_11_2026(defects)_BR05_Discover_Network_Credit.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR6**

</td>
<td align="left" valign="top">

Valero Fleet (Fleet)

</td>
<td align="left" valign="top">

378 / 619

</td>
<td align="left" valign="top">

BLOCKED 2 · FAIL 376

</td>
<td align="left" valign="top">

2 confirmed, 2 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

0 of 378

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 18 TCs) - [BR6 r1](<valero_fleet/27_11_2026(defects)_BR06_Valero_Fleet.md#r1>)<br>A negative test also leaves out Table 030, a second violation (`D-09`, 1 TC) - [BR6 r2](<valero_fleet/27_11_2026(defects)_BR06_Valero_Fleet.md#r2>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR06_Valero_Fleet.md](<valero_fleet/27_11_2026(defects)_BR06_Valero_Fleet.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR7**

</td>
<td align="left" valign="top">

Valero Proprietary (Proprietary)

</td>
<td align="left" valign="top">

373 / 663

</td>
<td align="left" valign="top">

BLOCKED 1 · FAIL 372

</td>
<td align="left" valign="top">

2 confirmed, 2 reported

</td>
<td align="left" valign="top">

0 confirmed, 1 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

0 of 373

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 22 TCs) - [BR7 r1](<valero_proprietary/27_11_2026(defects)_BR07_Valero_Proprietary.md#r1>)<br>A negative test also leaves out Table 030, a second violation (`D-09`, 1 TC) - [BR7 r2](<valero_proprietary/27_11_2026(defects)_BR07_Valero_Proprietary.md#r2>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR07_Valero_Proprietary.md](<valero_proprietary/27_11_2026(defects)_BR07_Valero_Proprietary.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR8**

</td>
<td align="left" valign="top">

PULSE Debit (Debit)

</td>
<td align="left" valign="top">

412 / 714

</td>
<td align="left" valign="top">

FAIL 411 · REVIEW 1

</td>
<td align="left" valign="top">

1 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

1 of 412

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 18 TCs) - [BR8 r1](<pulse_debit/27_11_2026(defects)_BR08_PULSE_Debit.md#r1>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR08_PULSE_Debit.md](<pulse_debit/27_11_2026(defects)_BR08_PULSE_Debit.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR9**

</td>
<td align="left" valign="top">

PULSE PINless (PINless debit)

</td>
<td align="left" valign="top">

280 / 384

</td>
<td align="left" valign="top">

BLOCKED 4 · FAIL 275 · REVIEW 1

</td>
<td align="left" valign="top">

2 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

0 of 280

</td>
<td align="left" valign="top">

PINless debit requests send the BUYPASS fleet card type 001 (`D-11`, 174 TCs) - [BR9 r1](<pulse_pinless_debit/27_11_2026(defects)_BR09_PULSE_PINless.md#r1>)<br>PINless debit negative tests also send the BUYPASS fleet card type 001 (`D-09`, 20 TCs) - [BR9 r2](<pulse_pinless_debit/27_11_2026(defects)_BR09_PULSE_PINless.md#r2>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR09_PULSE_PINless.md](<pulse_pinless_debit/27_11_2026(defects)_BR09_PULSE_PINless.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR10**

</td>
<td align="left" valign="top">

STAR Debit (Debit)

</td>
<td align="left" valign="top">

447 / 767

</td>
<td align="left" valign="top">

FAIL 446 · REVIEW 1

</td>
<td align="left" valign="top">

2 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

1 of 447

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 18 TCs) - [BR10 r1](<star_debit/27_11_2026(defects)_BR10_STAR_Debit.md#r1>)<br>A negative test also leaves out Table 030, a second violation (`D-09`, 4 TCs) - [BR10 r2](<star_debit/27_11_2026(defects)_BR10_STAR_Debit.md#r2>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR10_STAR_Debit.md](<star_debit/27_11_2026(defects)_BR10_STAR_Debit.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR11**

</td>
<td align="left" valign="top">

STAR PINless (PINless debit)

</td>
<td align="left" valign="top">

280 / 384

</td>
<td align="left" valign="top">

BLOCKED 4 · FAIL 275 · REVIEW 1

</td>
<td align="left" valign="top">

2 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

0 of 280

</td>
<td align="left" valign="top">

PINless debit requests send the BUYPASS fleet card type 001 (`D-11`, 174 TCs) - [BR11 r1](<star_pinless_debit/27_11_2026(defects)_BR11_STAR_PINless.md#r1>)<br>PINless debit negative tests also send the BUYPASS fleet card type 001 (`D-09`, 20 TCs) - [BR11 r2](<star_pinless_debit/27_11_2026(defects)_BR11_STAR_PINless.md#r2>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR11_STAR_PINless.md](<star_pinless_debit/27_11_2026(defects)_BR11_STAR_PINless.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR12**

</td>
<td align="left" valign="top">

Certegy Check (Check)

</td>
<td align="left" valign="top">

177 / 185

</td>
<td align="left" valign="top">

BLOCKED 3 · FAIL 173 · REVIEW 1

</td>
<td align="left" valign="top">

0 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

0 of 177

</td>
<td align="left" valign="top">

none

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR12_Certegy_Check.md](<certegy_check/27_11_2026(defects)_BR12_Certegy_Check.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR13**

</td>
<td align="left" valign="top">

ECA/ TeleCheck Service Check (Check)

</td>
<td align="left" valign="top">

178 / 186

</td>
<td align="left" valign="top">

FAIL 177 · REVIEW 1

</td>
<td align="left" valign="top">

1 confirmed, 2 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

0 of 178

</td>
<td align="left" valign="top">

Totals put stored value and ECA/TeleCheck service transactions in the wrong category (`NEW`, 1 TC) - [BR13 r1](<eca_telecheck_service_check/27_11_2026(defects)_BR13_ECA_TeleCheck_Service_Check.md#r1>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR13_ECA_TeleCheck_Service_Check.md](<eca_telecheck_service_check/27_11_2026(defects)_BR13_ECA_TeleCheck_Service_Check.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR14**

</td>
<td align="left" valign="top">

Moneris (Canada) Credit (Credit)

</td>
<td align="left" valign="top">

476 / 836

</td>
<td align="left" valign="top">

BLOCKED 129 · FAIL 347

</td>
<td align="left" valign="top">

4 confirmed, 0 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

0 of 476

</td>
<td align="left" valign="top">

The card data of a card-read request is only a 4-digit expiry instead of the Track 2 data (`D-13`, 262 TCs) - [BR14 r1](<moneris_canada_credit/27_11_2026(defects)_BR14_Moneris_(Canada)_Credit.md#r1>)<br>A follow-on step repeats the keyed expiry as MMYY instead of YYMM (`D-16`, 196 TCs) - [BR14 r2](<moneris_canada_credit/27_11_2026(defects)_BR14_Moneris_(Canada)_Credit.md#r2>)<br>The final totals do not add up the approved transactions of the flow (`D-01`, 17 TCs) - [BR14 r3](<moneris_canada_credit/27_11_2026(defects)_BR14_Moneris_(Canada)_Credit.md#r3>)<br>The test data contradicts the test case's own rule check (`D-07`, 13 TCs) - [BR14 r4](<moneris_canada_credit/27_11_2026(defects)_BR14_Moneris_(Canada)_Credit.md#r4>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR14_Moneris_(Canada)_Credit.md](<moneris_canada_credit/27_11_2026(defects)_BR14_Moneris_(Canada)_Credit.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR15**

</td>
<td align="left" valign="top">

BUYPASS Fleet (Fleet)

</td>
<td align="left" valign="top">

380 / 621

</td>
<td align="left" valign="top">

BLOCKED 2 · FAIL 378

</td>
<td align="left" valign="top">

2 confirmed, 2 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

0 of 380

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 18 TCs) - [BR15 r1](<buypass_fleet/27_11_2026(defects)_BR15_BUYPASS_Fleet.md#r1>)<br>A negative test also leaves out Table 030, a second violation (`D-09`, 1 TC) - [BR15 r2](<buypass_fleet/27_11_2026(defects)_BR15_BUYPASS_Fleet.md#r2>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR15_BUYPASS_Fleet.md](<buypass_fleet/27_11_2026(defects)_BR15_BUYPASS_Fleet.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR16**

</td>
<td align="left" valign="top">

Fleetcor2 Fleet (Fleet)

</td>
<td align="left" valign="top">

378 / 619

</td>
<td align="left" valign="top">

BLOCKED 2 · FAIL 376

</td>
<td align="left" valign="top">

2 confirmed, 2 reported

</td>
<td align="left" valign="top">

0 confirmed, 1 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

0 of 378

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 18 TCs) - [BR16 r1](<fleetcor2_fleet/27_11_2026(defects)_BR16_Fleetcor2_Fleet.md#r1>)<br>A negative test also leaves out Table 030, a second violation (`D-09`, 1 TC) - [BR16 r2](<fleetcor2_fleet/27_11_2026(defects)_BR16_Fleetcor2_Fleet.md#r2>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR16_Fleetcor2_Fleet.md](<fleetcor2_fleet/27_11_2026(defects)_BR16_Fleetcor2_Fleet.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR17**

</td>
<td align="left" valign="top">

InComm Stored Value (Stored value)

</td>
<td align="left" valign="top">

555 / 924

</td>
<td align="left" valign="top">

FAIL 554 · REVIEW 1

</td>
<td align="left" valign="top">

4 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

0 of 555

</td>
<td align="left" valign="top">

A follow-on step repeats the keyed expiry as MMYY instead of YYMM (`D-16`, 59 TCs) - [BR17 r1](<incomm_stored_value/27_11_2026(defects)_BR17_InComm_Stored_Value.md#r1>)<br>The final totals do not add up the approved transactions of the flow (`D-01`, 32 TCs) - [BR17 r2](<incomm_stored_value/27_11_2026(defects)_BR17_InComm_Stored_Value.md#r2>)<br>A maximum-length boundary test sends a value shorter than the maximum (`D-15`, 1 TC) - [BR17 r3](<incomm_stored_value/27_11_2026(defects)_BR17_InComm_Stored_Value.md#r3>)<br>Totals put stored value and ECA/TeleCheck service transactions in the wrong category (`NEW`, 1 TC) - [BR17 r4](<incomm_stored_value/27_11_2026(defects)_BR17_InComm_Stored_Value.md#r4>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR17_InComm_Stored_Value.md](<incomm_stored_value/27_11_2026(defects)_BR17_InComm_Stored_Value.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR18**

</td>
<td align="left" valign="top">

Safeway Stored Value (Stored value)

</td>
<td align="left" valign="top">

542 / 905

</td>
<td align="left" valign="top">

FAIL 541 · REVIEW 1

</td>
<td align="left" valign="top">

5 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

0 of 542

</td>
<td align="left" valign="top">

A follow-on step repeats the keyed expiry as MMYY instead of YYMM (`D-16`, 59 TCs) - [BR18 r1](<safeway_stored_value/27_11_2026(defects)_BR18_Safeway_Stored_Value.md#r1>)<br>The final totals do not add up the approved transactions of the flow (`D-01`, 32 TCs) - [BR18 r2](<safeway_stored_value/27_11_2026(defects)_BR18_Safeway_Stored_Value.md#r2>)<br>A negative test also leaves out Table 030, a second violation (`D-09`, 1 TC) - [BR18 r3](<safeway_stored_value/27_11_2026(defects)_BR18_Safeway_Stored_Value.md#r3>)<br>A maximum-length boundary test sends a value shorter than the maximum (`D-15`, 1 TC) - [BR18 r4](<safeway_stored_value/27_11_2026(defects)_BR18_Safeway_Stored_Value.md#r4>)<br>Totals put stored value and ECA/TeleCheck service transactions in the wrong category (`NEW`, 1 TC) - [BR18 r5](<safeway_stored_value/27_11_2026(defects)_BR18_Safeway_Stored_Value.md#r5>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR18_Safeway_Stored_Value.md](<safeway_stored_value/27_11_2026(defects)_BR18_Safeway_Stored_Value.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR19**

</td>
<td align="left" valign="top">

Accel Debit (Debit)

</td>
<td align="left" valign="top">

446 / 766

</td>
<td align="left" valign="top">

FAIL 445 · REVIEW 1

</td>
<td align="left" valign="top">

2 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

1 of 446

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 18 TCs) - [BR19 r1](<accel_debit/27_11_2026(defects)_BR19_Accel_Debit.md#r1>)<br>A negative test also leaves out Table 030, a second violation (`D-09`, 4 TCs) - [BR19 r2](<accel_debit/27_11_2026(defects)_BR19_Accel_Debit.md#r2>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR19_Accel_Debit.md](<accel_debit/27_11_2026(defects)_BR19_Accel_Debit.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR20**

</td>
<td align="left" valign="top">

Accel PINless (PINless debit)

</td>
<td align="left" valign="top">

279 / 383

</td>
<td align="left" valign="top">

BLOCKED 4 · FAIL 274 · REVIEW 1

</td>
<td align="left" valign="top">

2 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

0 of 279

</td>
<td align="left" valign="top">

PINless debit requests send the BUYPASS fleet card type 001 (`D-11`, 173 TCs) - [BR20 r1](<accel_pinless_debit/27_11_2026(defects)_BR20_Accel_PINless.md#r1>)<br>PINless debit negative tests also send the BUYPASS fleet card type 001 (`D-09`, 20 TCs) - [BR20 r2](<accel_pinless_debit/27_11_2026(defects)_BR20_Accel_PINless.md#r2>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR20_Accel_PINless.md](<accel_pinless_debit/27_11_2026(defects)_BR20_Accel_PINless.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR21**

</td>
<td align="left" valign="top">

Texaco Proprietary (Proprietary)

</td>
<td align="left" valign="top">

373 / 663

</td>
<td align="left" valign="top">

BLOCKED 1 · FAIL 372

</td>
<td align="left" valign="top">

2 confirmed, 2 reported

</td>
<td align="left" valign="top">

0 confirmed, 1 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

0 of 373

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 22 TCs) - [BR21 r1](<texaco_proprietary/27_11_2026(defects)_BR21_Texaco_Proprietary.md#r1>)<br>A negative test also leaves out Table 030, a second violation (`D-09`, 1 TC) - [BR21 r2](<texaco_proprietary/27_11_2026(defects)_BR21_Texaco_Proprietary.md#r2>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR21_Texaco_Proprietary.md](<texaco_proprietary/27_11_2026(defects)_BR21_Texaco_Proprietary.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR22**

</td>
<td align="left" valign="top">

FleetCor Fleet (Fleet)

</td>
<td align="left" valign="top">

329 / 521

</td>
<td align="left" valign="top">

BLOCKED 2 · FAIL 327

</td>
<td align="left" valign="top">

2 confirmed, 2 reported

</td>
<td align="left" valign="top">

0 confirmed, 1 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

0 of 329

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 12 TCs) - [BR22 r1](<fleetcor_fleet/27_11_2026(defects)_BR22_FleetCor_Fleet.md#r1>)<br>A negative test also leaves out Table 030, a second violation (`D-09`, 2 TCs) - [BR22 r2](<fleetcor_fleet/27_11_2026(defects)_BR22_FleetCor_Fleet.md#r2>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR22_FleetCor_Fleet.md](<fleetcor_fleet/27_11_2026(defects)_BR22_FleetCor_Fleet.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR23**

</td>
<td align="left" valign="top">

NetSpend Stored Value (Stored value)

</td>
<td align="left" valign="top">

542 / 905

</td>
<td align="left" valign="top">

FAIL 541 · REVIEW 1

</td>
<td align="left" valign="top">

5 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

0 of 542

</td>
<td align="left" valign="top">

A follow-on step repeats the keyed expiry as MMYY instead of YYMM (`D-16`, 59 TCs) - [BR23 r1](<netspend_stored_value/27_11_2026(defects)_BR23_NetSpend_Stored_Value.md#r1>)<br>The final totals do not add up the approved transactions of the flow (`D-01`, 32 TCs) - [BR23 r2](<netspend_stored_value/27_11_2026(defects)_BR23_NetSpend_Stored_Value.md#r2>)<br>A negative test also leaves out Table 030, a second violation (`D-09`, 1 TC) - [BR23 r3](<netspend_stored_value/27_11_2026(defects)_BR23_NetSpend_Stored_Value.md#r3>)<br>A maximum-length boundary test sends a value shorter than the maximum (`D-15`, 1 TC) - [BR23 r4](<netspend_stored_value/27_11_2026(defects)_BR23_NetSpend_Stored_Value.md#r4>)<br>Totals put stored value and ECA/TeleCheck service transactions in the wrong category (`NEW`, 1 TC) - [BR23 r5](<netspend_stored_value/27_11_2026(defects)_BR23_NetSpend_Stored_Value.md#r5>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR23_NetSpend_Stored_Value.md](<netspend_stored_value/27_11_2026(defects)_BR23_NetSpend_Stored_Value.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR24**

</td>
<td align="left" valign="top">

ESI Loyalty (Canada) Stored Value (Stored value)

</td>
<td align="left" valign="top">

542 / 905

</td>
<td align="left" valign="top">

FAIL 541 · REVIEW 1

</td>
<td align="left" valign="top">

5 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

0 of 542

</td>
<td align="left" valign="top">

A follow-on step repeats the keyed expiry as MMYY instead of YYMM (`D-16`, 59 TCs) - [BR24 r1](<esi_loyalty_canada_stored_value/27_11_2026(defects)_BR24_ESI_Loyalty_(Canada)_Stored_Value.md#r1>)<br>The final totals do not add up the approved transactions of the flow (`D-01`, 32 TCs) - [BR24 r2](<esi_loyalty_canada_stored_value/27_11_2026(defects)_BR24_ESI_Loyalty_(Canada)_Stored_Value.md#r2>)<br>A negative test also leaves out Table 030, a second violation (`D-09`, 1 TC) - [BR24 r3](<esi_loyalty_canada_stored_value/27_11_2026(defects)_BR24_ESI_Loyalty_(Canada)_Stored_Value.md#r3>)<br>A maximum-length boundary test sends a value shorter than the maximum (`D-15`, 1 TC) - [BR24 r4](<esi_loyalty_canada_stored_value/27_11_2026(defects)_BR24_ESI_Loyalty_(Canada)_Stored_Value.md#r4>)<br>Totals put stored value and ECA/TeleCheck service transactions in the wrong category (`NEW`, 1 TC) - [BR24 r5](<esi_loyalty_canada_stored_value/27_11_2026(defects)_BR24_ESI_Loyalty_(Canada)_Stored_Value.md#r5>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR24_ESI_Loyalty_(Canada)_Stored_Value.md](<esi_loyalty_canada_stored_value/27_11_2026(defects)_BR24_ESI_Loyalty_(Canada)_Stored_Value.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR25**

</td>
<td align="left" valign="top">

Everywhere Gift Card Stored Value (Stored value)

</td>
<td align="left" valign="top">

542 / 905

</td>
<td align="left" valign="top">

FAIL 541 · REVIEW 1

</td>
<td align="left" valign="top">

5 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

0 of 542

</td>
<td align="left" valign="top">

A follow-on step repeats the keyed expiry as MMYY instead of YYMM (`D-16`, 59 TCs) - [BR25 r1](<everywhere_gift_card_stored_value/27_11_2026(defects)_BR25_Everywhere_Gift_Card_Stored_Value.md#r1>)<br>The final totals do not add up the approved transactions of the flow (`D-01`, 32 TCs) - [BR25 r2](<everywhere_gift_card_stored_value/27_11_2026(defects)_BR25_Everywhere_Gift_Card_Stored_Value.md#r2>)<br>A negative test also leaves out Table 030, a second violation (`D-09`, 1 TC) - [BR25 r3](<everywhere_gift_card_stored_value/27_11_2026(defects)_BR25_Everywhere_Gift_Card_Stored_Value.md#r3>)<br>A maximum-length boundary test sends a value shorter than the maximum (`D-15`, 1 TC) - [BR25 r4](<everywhere_gift_card_stored_value/27_11_2026(defects)_BR25_Everywhere_Gift_Card_Stored_Value.md#r4>)<br>Totals put stored value and ECA/TeleCheck service transactions in the wrong category (`NEW`, 1 TC) - [BR25 r5](<everywhere_gift_card_stored_value/27_11_2026(defects)_BR25_Everywhere_Gift_Card_Stored_Value.md#r5>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR25_Everywhere_Gift_Card_Stored_Value.md](<everywhere_gift_card_stored_value/27_11_2026(defects)_BR25_Everywhere_Gift_Card_Stored_Value.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR26**

</td>
<td align="left" valign="top">

NYCE Debit (Debit)

</td>
<td align="left" valign="top">

412 / 714

</td>
<td align="left" valign="top">

FAIL 411 · REVIEW 1

</td>
<td align="left" valign="top">

1 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

1 of 412

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 18 TCs) - [BR26 r1](<nyce_debit/27_11_2026(defects)_BR26_NYCE_Debit.md#r1>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR26_NYCE_Debit.md](<nyce_debit/27_11_2026(defects)_BR26_NYCE_Debit.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR27**

</td>
<td align="left" valign="top">

NYCE PINless (PINless debit)

</td>
<td align="left" valign="top">

280 / 384

</td>
<td align="left" valign="top">

BLOCKED 4 · FAIL 275 · REVIEW 1

</td>
<td align="left" valign="top">

2 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

0 of 280

</td>
<td align="left" valign="top">

PINless debit requests send the BUYPASS fleet card type 001 (`D-11`, 174 TCs) - [BR27 r1](<nyce_pinless_debit/27_11_2026(defects)_BR27_NYCE_PINless.md#r1>)<br>PINless debit negative tests also send the BUYPASS fleet card type 001 (`D-09`, 20 TCs) - [BR27 r2](<nyce_pinless_debit/27_11_2026(defects)_BR27_NYCE_PINless.md#r2>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR27_NYCE_PINless.md](<nyce_pinless_debit/27_11_2026(defects)_BR27_NYCE_PINless.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR28**

</td>
<td align="left" valign="top">

Cardlock (BP PayPoint) Fleet (Fleet)

</td>
<td align="left" valign="top">

378 / 619

</td>
<td align="left" valign="top">

BLOCKED 2 · FAIL 376

</td>
<td align="left" valign="top">

2 confirmed, 2 reported

</td>
<td align="left" valign="top">

0 confirmed, 1 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

0 of 378

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 18 TCs) - [BR28 r1](<cardlock_bp_paypoint_fleet/27_11_2026(defects)_BR28_Cardlock_(BP_PayPoint)_Fleet.md#r1>)<br>A negative test also leaves out Table 030, a second violation (`D-09`, 1 TC) - [BR28 r2](<cardlock_bp_paypoint_fleet/27_11_2026(defects)_BR28_Cardlock_(BP_PayPoint)_Fleet.md#r2>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR28_Cardlock_(BP_PayPoint)_Fleet.md](<cardlock_bp_paypoint_fleet/27_11_2026(defects)_BR28_Cardlock_(BP_PayPoint)_Fleet.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR29**

</td>
<td align="left" valign="top">

Acormida (BP PayPoint) Fleet (Fleet)

</td>
<td align="left" valign="top">

378 / 619

</td>
<td align="left" valign="top">

BLOCKED 2 · FAIL 376

</td>
<td align="left" valign="top">

2 confirmed, 2 reported

</td>
<td align="left" valign="top">

0 confirmed, 1 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

0 of 378

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 18 TCs) - [BR29 r1](<acormida_bp_paypoint_fleet/27_11_2026(defects)_BR29_Acormida_(BP_PayPoint)_Fleet.md#r1>)<br>A negative test also leaves out Table 030, a second violation (`D-09`, 1 TC) - [BR29 r2](<acormida_bp_paypoint_fleet/27_11_2026(defects)_BR29_Acormida_(BP_PayPoint)_Fleet.md#r2>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR29_Acormida_(BP_PayPoint)_Fleet.md](<acormida_bp_paypoint_fleet/27_11_2026(defects)_BR29_Acormida_(BP_PayPoint)_Fleet.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR30**

</td>
<td align="left" valign="top">

Citi Proprietary (Proprietary)

</td>
<td align="left" valign="top">

373 / 663

</td>
<td align="left" valign="top">

BLOCKED 1 · FAIL 372

</td>
<td align="left" valign="top">

2 confirmed, 2 reported

</td>
<td align="left" valign="top">

0 confirmed, 1 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

0 of 373

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 22 TCs) - [BR30 r1](<citi_proprietary/27_11_2026(defects)_BR30_Citi_Proprietary.md#r1>)<br>A negative test also leaves out Table 030, a second violation (`D-09`, 1 TC) - [BR30 r2](<citi_proprietary/27_11_2026(defects)_BR30_Citi_Proprietary.md#r2>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR30_Citi_Proprietary.md](<citi_proprietary/27_11_2026(defects)_BR30_Citi_Proprietary.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR31**

</td>
<td align="left" valign="top">

COMDATA Fleet Fleet (Fleet)

</td>
<td align="left" valign="top">

368 / 609

</td>
<td align="left" valign="top">

BLOCKED 1 · FAIL 367

</td>
<td align="left" valign="top">

2 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 1 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

0 of 368

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 12 TCs) - [BR31 r1](<comdata_fleet_fleet/27_11_2026(defects)_BR31_COMDATA_Fleet_Fleet.md#r1>)<br>A negative test also leaves out Table 030, a second violation (`D-09`, 3 TCs) - [BR31 r2](<comdata_fleet_fleet/27_11_2026(defects)_BR31_COMDATA_Fleet_Fleet.md#r2>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR31_COMDATA_Fleet_Fleet.md](<comdata_fleet_fleet/27_11_2026(defects)_BR31_COMDATA_Fleet_Fleet.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR32**

</td>
<td align="left" valign="top">

Sun Oil Proprietary (Proprietary)

</td>
<td align="left" valign="top">

373 / 663

</td>
<td align="left" valign="top">

BLOCKED 1 · FAIL 372

</td>
<td align="left" valign="top">

2 confirmed, 2 reported

</td>
<td align="left" valign="top">

0 confirmed, 1 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

0 of 373

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 22 TCs) - [BR32 r1](<sun_oil_proprietary/27_11_2026(defects)_BR32_Sun_Oil_Proprietary.md#r1>)<br>A negative test also leaves out Table 030, a second violation (`D-09`, 1 TC) - [BR32 r2](<sun_oil_proprietary/27_11_2026(defects)_BR32_Sun_Oil_Proprietary.md#r2>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR32_Sun_Oil_Proprietary.md](<sun_oil_proprietary/27_11_2026(defects)_BR32_Sun_Oil_Proprietary.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR33**

</td>
<td align="left" valign="top">

First Data Loyalty solutions Loyalty (Loyalty)

</td>
<td align="left" valign="top">

234 / 391

</td>
<td align="left" valign="top">

BLOCKED 2 · FAIL 231 · REVIEW 1

</td>
<td align="left" valign="top">

2 confirmed, 3 reported

</td>
<td align="left" valign="top">

2 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

0 of 234

</td>
<td align="left" valign="top">

The test data contradicts the test case's own rule check (`D-07`, 106 TCs) - [BR33 r1](<first_data_loyalty_solutions_loyalty/27_11_2026(defects)_BR33_First_Data_Loyalty_solutions_Loyalty.md#r1>)<br>The final totals do not add up the approved transactions of the flow (`D-01`, 10 TCs) - [BR33 r2](<first_data_loyalty_solutions_loyalty/27_11_2026(defects)_BR33_First_Data_Loyalty_solutions_Loyalty.md#r2>)<br>The test claims Table 029 but its requests do not send it (`C-10`, 1 TC) - [BR33 r6](<first_data_loyalty_solutions_loyalty/27_11_2026(defects)_BR33_First_Data_Loyalty_solutions_Loyalty.md#r6>)<br>Two tests send the same request but expect different response codes (`C-08`, 1 TC) - [BR33 r7](<first_data_loyalty_solutions_loyalty/27_11_2026(defects)_BR33_First_Data_Loyalty_solutions_Loyalty.md#r7>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR33_First_Data_Loyalty_solutions_Loyalty.md](<first_data_loyalty_solutions_loyalty/27_11_2026(defects)_BR33_First_Data_Loyalty_solutions_Loyalty.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR34**

</td>
<td align="left" valign="top">

ECA/TeleCheck Debit Proprietary (Proprietary)

</td>
<td align="left" valign="top">

373 / 663

</td>
<td align="left" valign="top">

BLOCKED 1 · FAIL 372

</td>
<td align="left" valign="top">

2 confirmed, 2 reported

</td>
<td align="left" valign="top">

0 confirmed, 1 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

0 of 373

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 22 TCs) - [BR34 r1](<eca_telecheck_debit_proprietary/27_11_2026(defects)_BR34_ECA_TeleCheck_Debit_Proprietary.md#r1>)<br>A negative test also leaves out Table 030, a second violation (`D-09`, 1 TC) - [BR34 r2](<eca_telecheck_debit_proprietary/27_11_2026(defects)_BR34_ECA_TeleCheck_Debit_Proprietary.md#r2>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR34_ECA_TeleCheck_Debit_Proprietary.md](<eca_telecheck_debit_proprietary/27_11_2026(defects)_BR34_ECA_TeleCheck_Debit_Proprietary.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR35**

</td>
<td align="left" valign="top">

HSBC Direct Proprietary (Proprietary)

</td>
<td align="left" valign="top">

373 / 663

</td>
<td align="left" valign="top">

BLOCKED 1 · FAIL 372

</td>
<td align="left" valign="top">

2 confirmed, 2 reported

</td>
<td align="left" valign="top">

0 confirmed, 1 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

0 of 373

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 22 TCs) - [BR35 r1](<hsbc_direct_proprietary/27_11_2026(defects)_BR35_HSBC_Direct_Proprietary.md#r1>)<br>A negative test also leaves out Table 030, a second violation (`D-09`, 1 TC) - [BR35 r2](<hsbc_direct_proprietary/27_11_2026(defects)_BR35_HSBC_Direct_Proprietary.md#r2>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR35_HSBC_Direct_Proprietary.md](<hsbc_direct_proprietary/27_11_2026(defects)_BR35_HSBC_Direct_Proprietary.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR36**

</td>
<td align="left" valign="top">

A Toda Hora Banco Popular Debit (Debit)

</td>
<td align="left" valign="top">

253 / 453

</td>
<td align="left" valign="top">

FAIL 253

</td>
<td align="left" valign="top">

1 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 1 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

0 of 253

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 12 TCs) - [BR36 r1](<a_toda_hora_banco_popular_debit/27_11_2026(defects)_BR36_A_Toda_Hora_Banco_Popular_Debit.md#r1>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR36_A_Toda_Hora_Banco_Popular_Debit.md](<a_toda_hora_banco_popular_debit/27_11_2026(defects)_BR36_A_Toda_Hora_Banco_Popular_Debit.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR37**

</td>
<td align="left" valign="top">

A Toda Hora Banco Popular PINless (PINless debit)

</td>
<td align="left" valign="top">

279 / 383

</td>
<td align="left" valign="top">

BLOCKED 4 · FAIL 274 · REVIEW 1

</td>
<td align="left" valign="top">

2 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

0 of 279

</td>
<td align="left" valign="top">

PINless debit requests send the BUYPASS fleet card type 001 (`D-11`, 173 TCs) - [BR37 r1](<a_toda_hora_banco_popular_pinless_debit/27_11_2026(defects)_BR37_A_Toda_Hora_Banco_Popular_PINless.md#r1>)<br>PINless debit negative tests also send the BUYPASS fleet card type 001 (`D-09`, 20 TCs) - [BR37 r2](<a_toda_hora_banco_popular_pinless_debit/27_11_2026(defects)_BR37_A_Toda_Hora_Banco_Popular_PINless.md#r2>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR37_A_Toda_Hora_Banco_Popular_PINless.md](<a_toda_hora_banco_popular_pinless_debit/27_11_2026(defects)_BR37_A_Toda_Hora_Banco_Popular_PINless.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR38**

</td>
<td align="left" valign="top">

A Toda Hora Banco Popular EBT (EBT)

</td>
<td align="left" valign="top">

365 / 589

</td>
<td align="left" valign="top">

BLOCKED 1 · FAIL 363 · REVIEW 1

</td>
<td align="left" valign="top">

1 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

0 of 365

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 8 TCs) - [BR38 r1](<a_toda_hora_banco_popular_ebt/27_11_2026(defects)_BR38_A_Toda_Hora_Banco_Popular_EBT.md#r1>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR38_A_Toda_Hora_Banco_Popular_EBT.md](<a_toda_hora_banco_popular_ebt/27_11_2026(defects)_BR38_A_Toda_Hora_Banco_Popular_EBT.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR39**

</td>
<td align="left" valign="top">

Car Care Proprietary (Proprietary)

</td>
<td align="left" valign="top">

373 / 663

</td>
<td align="left" valign="top">

BLOCKED 1 · FAIL 372

</td>
<td align="left" valign="top">

2 confirmed, 2 reported

</td>
<td align="left" valign="top">

0 confirmed, 1 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

0 of 373

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 22 TCs) - [BR39 r1](<car_care_proprietary/27_11_2026(defects)_BR39_Car_Care_Proprietary.md#r1>)<br>A negative test also leaves out Table 030, a second violation (`D-09`, 1 TC) - [BR39 r2](<car_care_proprietary/27_11_2026(defects)_BR39_Car_Care_Proprietary.md#r2>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR39_Car_Care_Proprietary.md](<car_care_proprietary/27_11_2026(defects)_BR39_Car_Care_Proprietary.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR40**

</td>
<td align="left" valign="top">

Maestro Direct Debit (Debit)

</td>
<td align="left" valign="top">

424 / 730

</td>
<td align="left" valign="top">

BLOCKED 397 · FAIL 26 · REVIEW 1

</td>
<td align="left" valign="top">

2 confirmed, 0 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

1 of 424

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 18 TCs) - [BR40 r1](<maestro_direct_debit/27_11_2026(defects)_BR40_Maestro_Direct_Debit.md#r1>)<br>A Time-out Reversal is sent for a debit Completion, which ATL105 does not support (`D-11`, 6 TCs) - [BR40 r2](<maestro_direct_debit/27_11_2026(defects)_BR40_Maestro_Direct_Debit.md#r2>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR40_Maestro_Direct_Debit.md](<maestro_direct_debit/27_11_2026(defects)_BR40_Maestro_Direct_Debit.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR41**

</td>
<td align="left" valign="top">

Maestro Direct PINless (PINless debit)

</td>
<td align="left" valign="top">

288 / 392

</td>
<td align="left" valign="top">

BLOCKED 4 · FAIL 283 · REVIEW 1

</td>
<td align="left" valign="top">

2 confirmed, 3 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

0 of 288

</td>
<td align="left" valign="top">

PINless debit requests send the BUYPASS fleet card type 001 (`D-11`, 182 TCs) - [BR41 r1](<maestro_direct_pinless_debit/27_11_2026(defects)_BR41_Maestro_Direct_PINless.md#r1>)<br>PINless debit negative tests also send the BUYPASS fleet card type 001 (`D-09`, 20 TCs) - [BR41 r2](<maestro_direct_pinless_debit/27_11_2026(defects)_BR41_Maestro_Direct_PINless.md#r2>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR41_Maestro_Direct_PINless.md](<maestro_direct_pinless_debit/27_11_2026(defects)_BR41_Maestro_Direct_PINless.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR42**

</td>
<td align="left" valign="top">

Bank of America PayPoint Debit (Debit)

</td>
<td align="left" valign="top">

253 / 453

</td>
<td align="left" valign="top">

FAIL 253

</td>
<td align="left" valign="top">

1 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 1 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

0 of 253

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 12 TCs) - [BR42 r1](<bank_of_america_paypoint_debit/27_11_2026(defects)_BR42_Bank_of_America_PayPoint_Debit.md#r1>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR42_Bank_of_America_PayPoint_Debit.md](<bank_of_america_paypoint_debit/27_11_2026(defects)_BR42_Bank_of_America_PayPoint_Debit.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR43**

</td>
<td align="left" valign="top">

Bank of America PayPoint PINless (PINless debit)

</td>
<td align="left" valign="top">

279 / 383

</td>
<td align="left" valign="top">

BLOCKED 4 · FAIL 274 · REVIEW 1

</td>
<td align="left" valign="top">

2 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

0 of 279

</td>
<td align="left" valign="top">

PINless debit requests send the BUYPASS fleet card type 001 (`D-11`, 173 TCs) - [BR43 r1](<bank_of_america_paypoint_pinless_debit/27_11_2026(defects)_BR43_Bank_of_America_PayPoint_PINless.md#r1>)<br>PINless debit negative tests also send the BUYPASS fleet card type 001 (`D-09`, 20 TCs) - [BR43 r2](<bank_of_america_paypoint_pinless_debit/27_11_2026(defects)_BR43_Bank_of_America_PayPoint_PINless.md#r2>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR43_Bank_of_America_PayPoint_PINless.md](<bank_of_america_paypoint_pinless_debit/27_11_2026(defects)_BR43_Bank_of_America_PayPoint_PINless.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR44**

</td>
<td align="left" valign="top">

Wells Fargo PayPoint Debit (Debit)

</td>
<td align="left" valign="top">

253 / 453

</td>
<td align="left" valign="top">

FAIL 253

</td>
<td align="left" valign="top">

1 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 1 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

0 of 253

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 12 TCs) - [BR44 r1](<wells_fargo_paypoint_debit/27_11_2026(defects)_BR44_Wells_Fargo_PayPoint_Debit.md#r1>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR44_Wells_Fargo_PayPoint_Debit.md](<wells_fargo_paypoint_debit/27_11_2026(defects)_BR44_Wells_Fargo_PayPoint_Debit.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR45**

</td>
<td align="left" valign="top">

Wells Fargo PayPoint PINless (PINless debit)

</td>
<td align="left" valign="top">

279 / 383

</td>
<td align="left" valign="top">

BLOCKED 4 · FAIL 274 · REVIEW 1

</td>
<td align="left" valign="top">

2 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

0 of 279

</td>
<td align="left" valign="top">

PINless debit requests send the BUYPASS fleet card type 001 (`D-11`, 173 TCs) - [BR45 r1](<wells_fargo_paypoint_pinless_debit/27_11_2026(defects)_BR45_Wells_Fargo_PayPoint_PINless.md#r1>)<br>PINless debit negative tests also send the BUYPASS fleet card type 001 (`D-09`, 20 TCs) - [BR45 r2](<wells_fargo_paypoint_pinless_debit/27_11_2026(defects)_BR45_Wells_Fargo_PayPoint_PINless.md#r2>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR45_Wells_Fargo_PayPoint_PINless.md](<wells_fargo_paypoint_pinless_debit/27_11_2026(defects)_BR45_Wells_Fargo_PayPoint_PINless.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR46**

</td>
<td align="left" valign="top">

Bank of America Direct Debit (Debit)

</td>
<td align="left" valign="top">

253 / 453

</td>
<td align="left" valign="top">

FAIL 253

</td>
<td align="left" valign="top">

1 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 1 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

0 of 253

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 12 TCs) - [BR46 r1](<bank_of_america_direct_debit/27_11_2026(defects)_BR46_Bank_of_America_Direct_Debit.md#r1>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR46_Bank_of_America_Direct_Debit.md](<bank_of_america_direct_debit/27_11_2026(defects)_BR46_Bank_of_America_Direct_Debit.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR47**

</td>
<td align="left" valign="top">

Bank of America Direct PINless (PINless debit)

</td>
<td align="left" valign="top">

279 / 383

</td>
<td align="left" valign="top">

BLOCKED 4 · FAIL 274 · REVIEW 1

</td>
<td align="left" valign="top">

2 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

0 of 279

</td>
<td align="left" valign="top">

PINless debit requests send the BUYPASS fleet card type 001 (`D-11`, 173 TCs) - [BR47 r1](<bank_of_america_direct_pinless_debit/27_11_2026(defects)_BR47_Bank_of_America_Direct_PINless.md#r1>)<br>PINless debit negative tests also send the BUYPASS fleet card type 001 (`D-09`, 20 TCs) - [BR47 r2](<bank_of_america_direct_pinless_debit/27_11_2026(defects)_BR47_Bank_of_America_Direct_PINless.md#r2>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR47_Bank_of_America_Direct_PINless.md](<bank_of_america_direct_pinless_debit/27_11_2026(defects)_BR47_Bank_of_America_Direct_PINless.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR48**

</td>
<td align="left" valign="top">

ConnectPay Debit (Debit)

</td>
<td align="left" valign="top">

253 / 453

</td>
<td align="left" valign="top">

FAIL 253

</td>
<td align="left" valign="top">

1 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 1 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

0 of 253

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 12 TCs) - [BR48 r1](<connectpay_debit/27_11_2026(defects)_BR48_ConnectPay_Debit.md#r1>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR48_ConnectPay_Debit.md](<connectpay_debit/27_11_2026(defects)_BR48_ConnectPay_Debit.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR49**

</td>
<td align="left" valign="top">

ConnectPay PINless (PINless debit)

</td>
<td align="left" valign="top">

279 / 383

</td>
<td align="left" valign="top">

BLOCKED 4 · FAIL 274 · REVIEW 1

</td>
<td align="left" valign="top">

2 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

0 of 279

</td>
<td align="left" valign="top">

PINless debit requests send the BUYPASS fleet card type 001 (`D-11`, 173 TCs) - [BR49 r1](<connectpay_pinless_debit/27_11_2026(defects)_BR49_ConnectPay_PINless.md#r1>)<br>PINless debit negative tests also send the BUYPASS fleet card type 001 (`D-09`, 20 TCs) - [BR49 r2](<connectpay_pinless_debit/27_11_2026(defects)_BR49_ConnectPay_PINless.md#r2>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR49_ConnectPay_PINless.md](<connectpay_pinless_debit/27_11_2026(defects)_BR49_ConnectPay_PINless.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR50**

</td>
<td align="left" valign="top">

Wells Fargo Direct Debit (Debit)

</td>
<td align="left" valign="top">

253 / 453

</td>
<td align="left" valign="top">

FAIL 253

</td>
<td align="left" valign="top">

1 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 1 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

0 of 253

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 12 TCs) - [BR50 r1](<wells_fargo_direct_debit/27_11_2026(defects)_BR50_Wells_Fargo_Direct_Debit.md#r1>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR50_Wells_Fargo_Direct_Debit.md](<wells_fargo_direct_debit/27_11_2026(defects)_BR50_Wells_Fargo_Direct_Debit.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR51**

</td>
<td align="left" valign="top">

Wells Fargo Direct PINless (PINless debit)

</td>
<td align="left" valign="top">

279 / 383

</td>
<td align="left" valign="top">

BLOCKED 4 · FAIL 274 · REVIEW 1

</td>
<td align="left" valign="top">

2 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

0 of 279

</td>
<td align="left" valign="top">

PINless debit requests send the BUYPASS fleet card type 001 (`D-11`, 173 TCs) - [BR51 r1](<wells_fargo_direct_pinless_debit/27_11_2026(defects)_BR51_Wells_Fargo_Direct_PINless.md#r1>)<br>PINless debit negative tests also send the BUYPASS fleet card type 001 (`D-09`, 20 TCs) - [BR51 r2](<wells_fargo_direct_pinless_debit/27_11_2026(defects)_BR51_Wells_Fargo_Direct_PINless.md#r2>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR51_Wells_Fargo_Direct_PINless.md](<wells_fargo_direct_pinless_debit/27_11_2026(defects)_BR51_Wells_Fargo_Direct_PINless.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR52**

</td>
<td align="left" valign="top">

PayPoint Stored Value (Stored value)

</td>
<td align="left" valign="top">

542 / 905

</td>
<td align="left" valign="top">

FAIL 541 · REVIEW 1

</td>
<td align="left" valign="top">

5 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

0 of 542

</td>
<td align="left" valign="top">

A follow-on step repeats the keyed expiry as MMYY instead of YYMM (`D-16`, 59 TCs) - [BR52 r1](<paypoint_stored_value/27_11_2026(defects)_BR52_PayPoint_Stored_Value.md#r1>)<br>The final totals do not add up the approved transactions of the flow (`D-01`, 32 TCs) - [BR52 r2](<paypoint_stored_value/27_11_2026(defects)_BR52_PayPoint_Stored_Value.md#r2>)<br>A negative test also leaves out Table 030, a second violation (`D-09`, 1 TC) - [BR52 r3](<paypoint_stored_value/27_11_2026(defects)_BR52_PayPoint_Stored_Value.md#r3>)<br>A maximum-length boundary test sends a value shorter than the maximum (`D-15`, 1 TC) - [BR52 r4](<paypoint_stored_value/27_11_2026(defects)_BR52_PayPoint_Stored_Value.md#r4>)<br>Totals put stored value and ECA/TeleCheck service transactions in the wrong category (`NEW`, 1 TC) - [BR52 r5](<paypoint_stored_value/27_11_2026(defects)_BR52_PayPoint_Stored_Value.md#r5>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR52_PayPoint_Stored_Value.md](<paypoint_stored_value/27_11_2026(defects)_BR52_PayPoint_Stored_Value.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR53**

</td>
<td align="left" valign="top">

PayPoint Check (Check)

</td>
<td align="left" valign="top">

177 / 185

</td>
<td align="left" valign="top">

BLOCKED 3 · FAIL 173 · REVIEW 1

</td>
<td align="left" valign="top">

0 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

0 of 177

</td>
<td align="left" valign="top">

none

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR53_PayPoint_Check.md](<paypoint_check/27_11_2026(defects)_BR53_PayPoint_Check.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR54**

</td>
<td align="left" valign="top">

Interlink Debit (Debit)

</td>
<td align="left" valign="top">

413 / 715

</td>
<td align="left" valign="top">

BLOCKED 386 · FAIL 26 · REVIEW 1

</td>
<td align="left" valign="top">

2 confirmed, 0 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

1 of 413

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 18 TCs) - [BR54 r1](<interlink_debit/27_11_2026(defects)_BR54_Interlink_Debit.md#r1>)<br>A Time-out Reversal is sent for a debit Completion, which ATL105 does not support (`D-11`, 6 TCs) - [BR54 r2](<interlink_debit/27_11_2026(defects)_BR54_Interlink_Debit.md#r2>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR54_Interlink_Debit.md](<interlink_debit/27_11_2026(defects)_BR54_Interlink_Debit.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR55**

</td>
<td align="left" valign="top">

Interlink PINless (PINless debit)

</td>
<td align="left" valign="top">

279 / 383

</td>
<td align="left" valign="top">

BLOCKED 4 · FAIL 274 · REVIEW 1

</td>
<td align="left" valign="top">

2 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

0 of 279

</td>
<td align="left" valign="top">

PINless debit requests send the BUYPASS fleet card type 001 (`D-11`, 173 TCs) - [BR55 r1](<interlink_pinless_debit/27_11_2026(defects)_BR55_Interlink_PINless.md#r1>)<br>PINless debit negative tests also send the BUYPASS fleet card type 001 (`D-09`, 20 TCs) - [BR55 r2](<interlink_pinless_debit/27_11_2026(defects)_BR55_Interlink_PINless.md#r2>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR55_Interlink_PINless.md](<interlink_pinless_debit/27_11_2026(defects)_BR55_Interlink_PINless.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR56**

</td>
<td align="left" valign="top">

HRS Stored Value (Stored value)

</td>
<td align="left" valign="top">

542 / 905

</td>
<td align="left" valign="top">

FAIL 541 · REVIEW 1

</td>
<td align="left" valign="top">

5 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

0 of 542

</td>
<td align="left" valign="top">

A follow-on step repeats the keyed expiry as MMYY instead of YYMM (`D-16`, 59 TCs) - [BR56 r1](<hrs_stored_value/27_11_2026(defects)_BR56_HRS_Stored_Value.md#r1>)<br>The final totals do not add up the approved transactions of the flow (`D-01`, 32 TCs) - [BR56 r2](<hrs_stored_value/27_11_2026(defects)_BR56_HRS_Stored_Value.md#r2>)<br>A negative test also leaves out Table 030, a second violation (`D-09`, 1 TC) - [BR56 r3](<hrs_stored_value/27_11_2026(defects)_BR56_HRS_Stored_Value.md#r3>)<br>A maximum-length boundary test sends a value shorter than the maximum (`D-15`, 1 TC) - [BR56 r4](<hrs_stored_value/27_11_2026(defects)_BR56_HRS_Stored_Value.md#r4>)<br>Totals put stored value and ECA/TeleCheck service transactions in the wrong category (`NEW`, 1 TC) - [BR56 r5](<hrs_stored_value/27_11_2026(defects)_BR56_HRS_Stored_Value.md#r5>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR56_HRS_Stored_Value.md](<hrs_stored_value/27_11_2026(defects)_BR56_HRS_Stored_Value.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR57**

</td>
<td align="left" valign="top">

Walmart MDEX EBT (EBT)

</td>
<td align="left" valign="top">

365 / 589

</td>
<td align="left" valign="top">

BLOCKED 1 · FAIL 363 · REVIEW 1

</td>
<td align="left" valign="top">

1 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

0 of 365

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 8 TCs) - [BR57 r1](<walmart_mdex_ebt/27_11_2026(defects)_BR57_Walmart_MDEX_EBT.md#r1>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR57_Walmart_MDEX_EBT.md](<walmart_mdex_ebt/27_11_2026(defects)_BR57_Walmart_MDEX_EBT.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR58**

</td>
<td align="left" valign="top">

Bank of America/Deluxe EBT (EBT)

</td>
<td align="left" valign="top">

365 / 589

</td>
<td align="left" valign="top">

BLOCKED 1 · FAIL 363 · REVIEW 1

</td>
<td align="left" valign="top">

1 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

0 of 365

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 8 TCs) - [BR58 r1](<bank_of_america_deluxe_ebt/27_11_2026(defects)_BR58_Bank_of_America_Deluxe_EBT.md#r1>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR58_Bank_of_America_Deluxe_EBT.md](<bank_of_america_deluxe_ebt/27_11_2026(defects)_BR58_Bank_of_America_Deluxe_EBT.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR59**

</td>
<td align="left" valign="top">

Transactive EBT (Texas) EBT (EBT)

</td>
<td align="left" valign="top">

365 / 589

</td>
<td align="left" valign="top">

BLOCKED 1 · FAIL 363 · REVIEW 1

</td>
<td align="left" valign="top">

1 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

0 of 365

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 8 TCs) - [BR59 r1](<transactive_ebt_texas_ebt/27_11_2026(defects)_BR59_Transactive_EBT_(Texas)_EBT.md#r1>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR59_Transactive_EBT_(Texas)_EBT.md](<transactive_ebt_texas_ebt/27_11_2026(defects)_BR59_Transactive_EBT_(Texas)_EBT.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR60**

</td>
<td align="left" valign="top">

The Home Depot Gift Card Stored Value (Stored value)

</td>
<td align="left" valign="top">

542 / 905

</td>
<td align="left" valign="top">

FAIL 541 · REVIEW 1

</td>
<td align="left" valign="top">

5 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

0 of 542

</td>
<td align="left" valign="top">

A follow-on step repeats the keyed expiry as MMYY instead of YYMM (`D-16`, 59 TCs) - [BR60 r1](<the_home_depot_gift_card_stored_value/27_11_2026(defects)_BR60_The_Home_Depot_Gift_Card_Stored_Value.md#r1>)<br>The final totals do not add up the approved transactions of the flow (`D-01`, 32 TCs) - [BR60 r2](<the_home_depot_gift_card_stored_value/27_11_2026(defects)_BR60_The_Home_Depot_Gift_Card_Stored_Value.md#r2>)<br>A negative test also leaves out Table 030, a second violation (`D-09`, 1 TC) - [BR60 r3](<the_home_depot_gift_card_stored_value/27_11_2026(defects)_BR60_The_Home_Depot_Gift_Card_Stored_Value.md#r3>)<br>A maximum-length boundary test sends a value shorter than the maximum (`D-15`, 1 TC) - [BR60 r4](<the_home_depot_gift_card_stored_value/27_11_2026(defects)_BR60_The_Home_Depot_Gift_Card_Stored_Value.md#r4>)<br>Totals put stored value and ECA/TeleCheck service transactions in the wrong category (`NEW`, 1 TC) - [BR60 r5](<the_home_depot_gift_card_stored_value/27_11_2026(defects)_BR60_The_Home_Depot_Gift_Card_Stored_Value.md#r5>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR60_The_Home_Depot_Gift_Card_Stored_Value.md](<the_home_depot_gift_card_stored_value/27_11_2026(defects)_BR60_The_Home_Depot_Gift_Card_Stored_Value.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR61**

</td>
<td align="left" valign="top">

First Data Standard Gift Card Stored Value (Stored value)

</td>
<td align="left" valign="top">

542 / 905

</td>
<td align="left" valign="top">

FAIL 541 · REVIEW 1

</td>
<td align="left" valign="top">

5 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

0 of 542

</td>
<td align="left" valign="top">

A follow-on step repeats the keyed expiry as MMYY instead of YYMM (`D-16`, 59 TCs) - [BR61 r1](<first_data_standard_gift_card_stored_value/27_11_2026(defects)_BR61_First_Data_Standard_Gift_Card_Stored_Value.md#r1>)<br>The final totals do not add up the approved transactions of the flow (`D-01`, 32 TCs) - [BR61 r2](<first_data_standard_gift_card_stored_value/27_11_2026(defects)_BR61_First_Data_Standard_Gift_Card_Stored_Value.md#r2>)<br>A negative test also leaves out Table 030, a second violation (`D-09`, 1 TC) - [BR61 r3](<first_data_standard_gift_card_stored_value/27_11_2026(defects)_BR61_First_Data_Standard_Gift_Card_Stored_Value.md#r3>)<br>A maximum-length boundary test sends a value shorter than the maximum (`D-15`, 1 TC) - [BR61 r4](<first_data_standard_gift_card_stored_value/27_11_2026(defects)_BR61_First_Data_Standard_Gift_Card_Stored_Value.md#r4>)<br>Totals put stored value and ECA/TeleCheck service transactions in the wrong category (`NEW`, 1 TC) - [BR61 r5](<first_data_standard_gift_card_stored_value/27_11_2026(defects)_BR61_First_Data_Standard_Gift_Card_Stored_Value.md#r5>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR61_First_Data_Standard_Gift_Card_Stored_Value.md](<first_data_standard_gift_card_stored_value/27_11_2026(defects)_BR61_First_Data_Standard_Gift_Card_Stored_Value.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR62**

</td>
<td align="left" valign="top">

HSBC PayPoint Proprietary (Proprietary)

</td>
<td align="left" valign="top">

373 / 663

</td>
<td align="left" valign="top">

BLOCKED 1 · FAIL 372

</td>
<td align="left" valign="top">

2 confirmed, 2 reported

</td>
<td align="left" valign="top">

0 confirmed, 1 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

0 of 373

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 22 TCs) - [BR62 r1](<hsbc_paypoint_proprietary/27_11_2026(defects)_BR62_HSBC_PayPoint_Proprietary.md#r1>)<br>A negative test also leaves out Table 030, a second violation (`D-09`, 1 TC) - [BR62 r2](<hsbc_paypoint_proprietary/27_11_2026(defects)_BR62_HSBC_PayPoint_Proprietary.md#r2>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR62_HSBC_PayPoint_Proprietary.md](<hsbc_paypoint_proprietary/27_11_2026(defects)_BR62_HSBC_PayPoint_Proprietary.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR63**

</td>
<td align="left" valign="top">

WEX ISO Fleet (Fleet)

</td>
<td align="left" valign="top">

379 / 620

</td>
<td align="left" valign="top">

BLOCKED 2 · FAIL 377

</td>
<td align="left" valign="top">

2 confirmed, 2 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

0 of 379

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 18 TCs) - [BR63 r1](<wex_iso_fleet/27_11_2026(defects)_BR63_WEX_ISO_Fleet.md#r1>)<br>A negative test also leaves out Table 030, a second violation (`D-09`, 1 TC) - [BR63 r2](<wex_iso_fleet/27_11_2026(defects)_BR63_WEX_ISO_Fleet.md#r2>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR63_WEX_ISO_Fleet.md](<wex_iso_fleet/27_11_2026(defects)_BR63_WEX_ISO_Fleet.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR64**

</td>
<td align="left" valign="top">

Shazam Debit (Debit)

</td>
<td align="left" valign="top">

412 / 714

</td>
<td align="left" valign="top">

FAIL 411 · REVIEW 1

</td>
<td align="left" valign="top">

1 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

1 of 412

</td>
<td align="left" valign="top">

The final totals do not add up the approved transactions of the flow (`D-01`, 18 TCs) - [BR64 r1](<shazam_debit/27_11_2026(defects)_BR64_Shazam_Debit.md#r1>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR64_Shazam_Debit.md](<shazam_debit/27_11_2026(defects)_BR64_Shazam_Debit.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**BR65**

</td>
<td align="left" valign="top">

Shazam PINless (PINless debit)

</td>
<td align="left" valign="top">

279 / 383

</td>
<td align="left" valign="top">

BLOCKED 4 · FAIL 274 · REVIEW 1

</td>
<td align="left" valign="top">

2 confirmed, 1 reported

</td>
<td align="left" valign="top">

0 confirmed, 2 reported

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

0 of 279

</td>
<td align="left" valign="top">

PINless debit requests send the BUYPASS fleet card type 001 (`D-11`, 173 TCs) - [BR65 r1](<shazam_pinless_debit/27_11_2026(defects)_BR65_Shazam_PINless.md#r1>)<br>PINless debit negative tests also send the BUYPASS fleet card type 001 (`D-09`, 20 TCs) - [BR65 r2](<shazam_pinless_debit/27_11_2026(defects)_BR65_Shazam_PINless.md#r2>)

</td>
<td align="left" valign="top">

[27_11_2026(defects)_BR65_Shazam_PINless.md](<shazam_pinless_debit/27_11_2026(defects)_BR65_Shazam_PINless.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**Total**

</td>
<td align="left" valign="top">

65 BRs

</td>
<td align="left" valign="top">

25,541 / 41,828

</td>
<td align="left" valign="top">

FAIL 23,693 · BLOCKED 1,806 · REVIEW 42

</td>
<td align="left" valign="top">

139 confirmed, 84 reported

</td>
<td align="left" valign="top">

2 confirmed, 118 reported

</td>
<td align="left" valign="top">

195

</td>
<td align="left" valign="top">

781

</td>
<td align="left" valign="top">

325

</td>
<td align="left" valign="top">

18 of 25,541

</td>
<td align="left" valign="top">

see section 2

</td>
<td align="left" valign="top">

65 sheets

</td>
</tr>
</tbody>
</table>

## 2. Confirmed defects across the BRs (fix the test data / test case)

Confirmed by the AI review on a reviewed example of each BR; the other TCs of the row carry the same validator finding (see each row).

<table>
<thead>
<tr>
<th align="left" valign="top">#</th>
<th align="left" valign="top">Defect</th>
<th align="left" valign="top">Id</th>
<th align="left" valign="top">BRs</th>
<th align="left" valign="top">TCs in the rows</th>
<th align="left" valign="top">Rows</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

1

</td>
<td align="left" valign="top">

**The final totals do not add up the approved transactions of the flow**

</td>
<td align="left" valign="top">

`D-01`

</td>
<td align="left" valign="top">

49: BR1, BR2, BR3, BR4, BR5, BR6, BR7, BR8, BR10, BR14, BR15, BR16, BR17, BR18, BR19, BR21, BR22, BR23, BR24, BR25, BR26, BR28, BR29, BR30, BR31, BR32, BR33, BR34, BR35, BR36, BR38, BR39, BR40, BR42, BR44, BR46, BR48, BR50, BR52, BR54, BR56, BR57, BR58, BR59, BR60, BR61, BR62, BR63, BR64

</td>
<td align="left" valign="top">

981

</td>
<td align="left" valign="top">

[BR1 r1](<american_express_credit/27_11_2026(defects)_BR01_American_Express_Credit.md#r1>) · [BR2 r1](<visa_credit/27_11_2026(defects)_BR02_Visa_Credit.md#r1>) · [BR3 r1](<mastercard_credit/27_11_2026(defects)_BR03_MasterCard_Credit.md#r1>) · [BR4 r1](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r1>) · [BR5 r1](<discover_network_credit/27_11_2026(defects)_BR05_Discover_Network_Credit.md#r1>) · [BR6 r1](<valero_fleet/27_11_2026(defects)_BR06_Valero_Fleet.md#r1>) · [BR7 r1](<valero_proprietary/27_11_2026(defects)_BR07_Valero_Proprietary.md#r1>) · [BR8 r1](<pulse_debit/27_11_2026(defects)_BR08_PULSE_Debit.md#r1>) · [BR10 r1](<star_debit/27_11_2026(defects)_BR10_STAR_Debit.md#r1>) · [BR14 r3](<moneris_canada_credit/27_11_2026(defects)_BR14_Moneris_(Canada)_Credit.md#r3>) · [BR15 r1](<buypass_fleet/27_11_2026(defects)_BR15_BUYPASS_Fleet.md#r1>) · [BR16 r1](<fleetcor2_fleet/27_11_2026(defects)_BR16_Fleetcor2_Fleet.md#r1>) · [BR17 r2](<incomm_stored_value/27_11_2026(defects)_BR17_InComm_Stored_Value.md#r2>) · [BR18 r2](<safeway_stored_value/27_11_2026(defects)_BR18_Safeway_Stored_Value.md#r2>) · [BR19 r1](<accel_debit/27_11_2026(defects)_BR19_Accel_Debit.md#r1>) · [BR21 r1](<texaco_proprietary/27_11_2026(defects)_BR21_Texaco_Proprietary.md#r1>) · [BR22 r1](<fleetcor_fleet/27_11_2026(defects)_BR22_FleetCor_Fleet.md#r1>) · [BR23 r2](<netspend_stored_value/27_11_2026(defects)_BR23_NetSpend_Stored_Value.md#r2>) · [BR24 r2](<esi_loyalty_canada_stored_value/27_11_2026(defects)_BR24_ESI_Loyalty_(Canada)_Stored_Value.md#r2>) · [BR25 r2](<everywhere_gift_card_stored_value/27_11_2026(defects)_BR25_Everywhere_Gift_Card_Stored_Value.md#r2>) · [BR26 r1](<nyce_debit/27_11_2026(defects)_BR26_NYCE_Debit.md#r1>) · [BR28 r1](<cardlock_bp_paypoint_fleet/27_11_2026(defects)_BR28_Cardlock_(BP_PayPoint)_Fleet.md#r1>) · [BR29 r1](<acormida_bp_paypoint_fleet/27_11_2026(defects)_BR29_Acormida_(BP_PayPoint)_Fleet.md#r1>) · [BR30 r1](<citi_proprietary/27_11_2026(defects)_BR30_Citi_Proprietary.md#r1>) · [BR31 r1](<comdata_fleet_fleet/27_11_2026(defects)_BR31_COMDATA_Fleet_Fleet.md#r1>) · [BR32 r1](<sun_oil_proprietary/27_11_2026(defects)_BR32_Sun_Oil_Proprietary.md#r1>) · [BR33 r2](<first_data_loyalty_solutions_loyalty/27_11_2026(defects)_BR33_First_Data_Loyalty_solutions_Loyalty.md#r2>) · [BR34 r1](<eca_telecheck_debit_proprietary/27_11_2026(defects)_BR34_ECA_TeleCheck_Debit_Proprietary.md#r1>) · [BR35 r1](<hsbc_direct_proprietary/27_11_2026(defects)_BR35_HSBC_Direct_Proprietary.md#r1>) · [BR36 r1](<a_toda_hora_banco_popular_debit/27_11_2026(defects)_BR36_A_Toda_Hora_Banco_Popular_Debit.md#r1>) · [BR38 r1](<a_toda_hora_banco_popular_ebt/27_11_2026(defects)_BR38_A_Toda_Hora_Banco_Popular_EBT.md#r1>) · [BR39 r1](<car_care_proprietary/27_11_2026(defects)_BR39_Car_Care_Proprietary.md#r1>) · [BR40 r1](<maestro_direct_debit/27_11_2026(defects)_BR40_Maestro_Direct_Debit.md#r1>) · [BR42 r1](<bank_of_america_paypoint_debit/27_11_2026(defects)_BR42_Bank_of_America_PayPoint_Debit.md#r1>) · [BR44 r1](<wells_fargo_paypoint_debit/27_11_2026(defects)_BR44_Wells_Fargo_PayPoint_Debit.md#r1>) · [BR46 r1](<bank_of_america_direct_debit/27_11_2026(defects)_BR46_Bank_of_America_Direct_Debit.md#r1>) · [BR48 r1](<connectpay_debit/27_11_2026(defects)_BR48_ConnectPay_Debit.md#r1>) · [BR50 r1](<wells_fargo_direct_debit/27_11_2026(defects)_BR50_Wells_Fargo_Direct_Debit.md#r1>) · [BR52 r2](<paypoint_stored_value/27_11_2026(defects)_BR52_PayPoint_Stored_Value.md#r2>) · [BR54 r1](<interlink_debit/27_11_2026(defects)_BR54_Interlink_Debit.md#r1>) · [BR56 r2](<hrs_stored_value/27_11_2026(defects)_BR56_HRS_Stored_Value.md#r2>) · [BR57 r1](<walmart_mdex_ebt/27_11_2026(defects)_BR57_Walmart_MDEX_EBT.md#r1>) · [BR58 r1](<bank_of_america_deluxe_ebt/27_11_2026(defects)_BR58_Bank_of_America_Deluxe_EBT.md#r1>) · [BR59 r1](<transactive_ebt_texas_ebt/27_11_2026(defects)_BR59_Transactive_EBT_(Texas)_EBT.md#r1>) · [BR60 r2](<the_home_depot_gift_card_stored_value/27_11_2026(defects)_BR60_The_Home_Depot_Gift_Card_Stored_Value.md#r2>) · [BR61 r2](<first_data_standard_gift_card_stored_value/27_11_2026(defects)_BR61_First_Data_Standard_Gift_Card_Stored_Value.md#r2>) · [BR62 r1](<hsbc_paypoint_proprietary/27_11_2026(defects)_BR62_HSBC_PayPoint_Proprietary.md#r1>) · [BR63 r1](<wex_iso_fleet/27_11_2026(defects)_BR63_WEX_ISO_Fleet.md#r1>) · [BR64 r1](<shazam_debit/27_11_2026(defects)_BR64_Shazam_Debit.md#r1>)

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**A negative test also leaves out Table 030, a second violation**

</td>
<td align="left" valign="top">

`D-09`

</td>
<td align="left" valign="top">

27: BR4, BR6, BR7, BR10, BR15, BR16, BR18, BR19, BR21, BR22, BR23, BR24, BR25, BR28, BR29, BR30, BR31, BR32, BR34, BR35, BR39, BR52, BR56, BR60, BR61, BR62, BR63

</td>
<td align="left" valign="top">

36

</td>
<td align="left" valign="top">

[BR4 r2](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r2>) · [BR6 r2](<valero_fleet/27_11_2026(defects)_BR06_Valero_Fleet.md#r2>) · [BR7 r2](<valero_proprietary/27_11_2026(defects)_BR07_Valero_Proprietary.md#r2>) · [BR10 r2](<star_debit/27_11_2026(defects)_BR10_STAR_Debit.md#r2>) · [BR15 r2](<buypass_fleet/27_11_2026(defects)_BR15_BUYPASS_Fleet.md#r2>) · [BR16 r2](<fleetcor2_fleet/27_11_2026(defects)_BR16_Fleetcor2_Fleet.md#r2>) · [BR18 r3](<safeway_stored_value/27_11_2026(defects)_BR18_Safeway_Stored_Value.md#r3>) · [BR19 r2](<accel_debit/27_11_2026(defects)_BR19_Accel_Debit.md#r2>) · [BR21 r2](<texaco_proprietary/27_11_2026(defects)_BR21_Texaco_Proprietary.md#r2>) · [BR22 r2](<fleetcor_fleet/27_11_2026(defects)_BR22_FleetCor_Fleet.md#r2>) · [BR23 r3](<netspend_stored_value/27_11_2026(defects)_BR23_NetSpend_Stored_Value.md#r3>) · [BR24 r3](<esi_loyalty_canada_stored_value/27_11_2026(defects)_BR24_ESI_Loyalty_(Canada)_Stored_Value.md#r3>) · [BR25 r3](<everywhere_gift_card_stored_value/27_11_2026(defects)_BR25_Everywhere_Gift_Card_Stored_Value.md#r3>) · [BR28 r2](<cardlock_bp_paypoint_fleet/27_11_2026(defects)_BR28_Cardlock_(BP_PayPoint)_Fleet.md#r2>) · [BR29 r2](<acormida_bp_paypoint_fleet/27_11_2026(defects)_BR29_Acormida_(BP_PayPoint)_Fleet.md#r2>) · [BR30 r2](<citi_proprietary/27_11_2026(defects)_BR30_Citi_Proprietary.md#r2>) · [BR31 r2](<comdata_fleet_fleet/27_11_2026(defects)_BR31_COMDATA_Fleet_Fleet.md#r2>) · [BR32 r2](<sun_oil_proprietary/27_11_2026(defects)_BR32_Sun_Oil_Proprietary.md#r2>) · [BR34 r2](<eca_telecheck_debit_proprietary/27_11_2026(defects)_BR34_ECA_TeleCheck_Debit_Proprietary.md#r2>) · [BR35 r2](<hsbc_direct_proprietary/27_11_2026(defects)_BR35_HSBC_Direct_Proprietary.md#r2>) · [BR39 r2](<car_care_proprietary/27_11_2026(defects)_BR39_Car_Care_Proprietary.md#r2>) · [BR52 r3](<paypoint_stored_value/27_11_2026(defects)_BR52_PayPoint_Stored_Value.md#r3>) · [BR56 r3](<hrs_stored_value/27_11_2026(defects)_BR56_HRS_Stored_Value.md#r3>) · [BR60 r3](<the_home_depot_gift_card_stored_value/27_11_2026(defects)_BR60_The_Home_Depot_Gift_Card_Stored_Value.md#r3>) · [BR61 r3](<first_data_standard_gift_card_stored_value/27_11_2026(defects)_BR61_First_Data_Standard_Gift_Card_Stored_Value.md#r3>) · [BR62 r2](<hsbc_paypoint_proprietary/27_11_2026(defects)_BR62_HSBC_PayPoint_Proprietary.md#r2>) · [BR63 r2](<wex_iso_fleet/27_11_2026(defects)_BR63_WEX_ISO_Fleet.md#r2>)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**PINless debit requests send the BUYPASS fleet card type 001**

</td>
<td align="left" valign="top">

`D-11`

</td>
<td align="left" valign="top">

13: BR9, BR11, BR20, BR27, BR37, BR41, BR43, BR45, BR47, BR49, BR51, BR55, BR65

</td>
<td align="left" valign="top">

2,261

</td>
<td align="left" valign="top">

[BR9 r1](<pulse_pinless_debit/27_11_2026(defects)_BR09_PULSE_PINless.md#r1>) · [BR11 r1](<star_pinless_debit/27_11_2026(defects)_BR11_STAR_PINless.md#r1>) · [BR20 r1](<accel_pinless_debit/27_11_2026(defects)_BR20_Accel_PINless.md#r1>) · [BR27 r1](<nyce_pinless_debit/27_11_2026(defects)_BR27_NYCE_PINless.md#r1>) · [BR37 r1](<a_toda_hora_banco_popular_pinless_debit/27_11_2026(defects)_BR37_A_Toda_Hora_Banco_Popular_PINless.md#r1>) · [BR41 r1](<maestro_direct_pinless_debit/27_11_2026(defects)_BR41_Maestro_Direct_PINless.md#r1>) · [BR43 r1](<bank_of_america_paypoint_pinless_debit/27_11_2026(defects)_BR43_Bank_of_America_PayPoint_PINless.md#r1>) · [BR45 r1](<wells_fargo_paypoint_pinless_debit/27_11_2026(defects)_BR45_Wells_Fargo_PayPoint_PINless.md#r1>) · [BR47 r1](<bank_of_america_direct_pinless_debit/27_11_2026(defects)_BR47_Bank_of_America_Direct_PINless.md#r1>) · [BR49 r1](<connectpay_pinless_debit/27_11_2026(defects)_BR49_ConnectPay_PINless.md#r1>) · [BR51 r1](<wells_fargo_direct_pinless_debit/27_11_2026(defects)_BR51_Wells_Fargo_Direct_PINless.md#r1>) · [BR55 r1](<interlink_pinless_debit/27_11_2026(defects)_BR55_Interlink_PINless.md#r1>) · [BR65 r1](<shazam_pinless_debit/27_11_2026(defects)_BR65_Shazam_PINless.md#r1>)

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**PINless debit negative tests also send the BUYPASS fleet card type 001**

</td>
<td align="left" valign="top">

`D-09`

</td>
<td align="left" valign="top">

13: BR9, BR11, BR20, BR27, BR37, BR41, BR43, BR45, BR47, BR49, BR51, BR55, BR65

</td>
<td align="left" valign="top">

260

</td>
<td align="left" valign="top">

[BR9 r2](<pulse_pinless_debit/27_11_2026(defects)_BR09_PULSE_PINless.md#r2>) · [BR11 r2](<star_pinless_debit/27_11_2026(defects)_BR11_STAR_PINless.md#r2>) · [BR20 r2](<accel_pinless_debit/27_11_2026(defects)_BR20_Accel_PINless.md#r2>) · [BR27 r2](<nyce_pinless_debit/27_11_2026(defects)_BR27_NYCE_PINless.md#r2>) · [BR37 r2](<a_toda_hora_banco_popular_pinless_debit/27_11_2026(defects)_BR37_A_Toda_Hora_Banco_Popular_PINless.md#r2>) · [BR41 r2](<maestro_direct_pinless_debit/27_11_2026(defects)_BR41_Maestro_Direct_PINless.md#r2>) · [BR43 r2](<bank_of_america_paypoint_pinless_debit/27_11_2026(defects)_BR43_Bank_of_America_PayPoint_PINless.md#r2>) · [BR45 r2](<wells_fargo_paypoint_pinless_debit/27_11_2026(defects)_BR45_Wells_Fargo_PayPoint_PINless.md#r2>) · [BR47 r2](<bank_of_america_direct_pinless_debit/27_11_2026(defects)_BR47_Bank_of_America_Direct_PINless.md#r2>) · [BR49 r2](<connectpay_pinless_debit/27_11_2026(defects)_BR49_ConnectPay_PINless.md#r2>) · [BR51 r2](<wells_fargo_direct_pinless_debit/27_11_2026(defects)_BR51_Wells_Fargo_Direct_PINless.md#r2>) · [BR55 r2](<interlink_pinless_debit/27_11_2026(defects)_BR55_Interlink_PINless.md#r2>) · [BR65 r2](<shazam_pinless_debit/27_11_2026(defects)_BR65_Shazam_PINless.md#r2>)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**A follow-on step repeats the keyed expiry as MMYY instead of YYMM**

</td>
<td align="left" valign="top">

`D-16`

</td>
<td align="left" valign="top">

10: BR14, BR17, BR18, BR23, BR24, BR25, BR52, BR56, BR60, BR61

</td>
<td align="left" valign="top">

727

</td>
<td align="left" valign="top">

[BR14 r2](<moneris_canada_credit/27_11_2026(defects)_BR14_Moneris_(Canada)_Credit.md#r2>) · [BR17 r1](<incomm_stored_value/27_11_2026(defects)_BR17_InComm_Stored_Value.md#r1>) · [BR18 r1](<safeway_stored_value/27_11_2026(defects)_BR18_Safeway_Stored_Value.md#r1>) · [BR23 r1](<netspend_stored_value/27_11_2026(defects)_BR23_NetSpend_Stored_Value.md#r1>) · [BR24 r1](<esi_loyalty_canada_stored_value/27_11_2026(defects)_BR24_ESI_Loyalty_(Canada)_Stored_Value.md#r1>) · [BR25 r1](<everywhere_gift_card_stored_value/27_11_2026(defects)_BR25_Everywhere_Gift_Card_Stored_Value.md#r1>) · [BR52 r1](<paypoint_stored_value/27_11_2026(defects)_BR52_PayPoint_Stored_Value.md#r1>) · [BR56 r1](<hrs_stored_value/27_11_2026(defects)_BR56_HRS_Stored_Value.md#r1>) · [BR60 r1](<the_home_depot_gift_card_stored_value/27_11_2026(defects)_BR60_The_Home_Depot_Gift_Card_Stored_Value.md#r1>) · [BR61 r1](<first_data_standard_gift_card_stored_value/27_11_2026(defects)_BR61_First_Data_Standard_Gift_Card_Stored_Value.md#r1>)

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**A maximum-length boundary test sends a value shorter than the maximum**

</td>
<td align="left" valign="top">

`D-15`

</td>
<td align="left" valign="top">

10: BR4, BR17, BR18, BR23, BR24, BR25, BR52, BR56, BR60, BR61

</td>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

[BR4 r4](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r4>) · [BR17 r3](<incomm_stored_value/27_11_2026(defects)_BR17_InComm_Stored_Value.md#r3>) · [BR18 r4](<safeway_stored_value/27_11_2026(defects)_BR18_Safeway_Stored_Value.md#r4>) · [BR23 r4](<netspend_stored_value/27_11_2026(defects)_BR23_NetSpend_Stored_Value.md#r4>) · [BR24 r4](<esi_loyalty_canada_stored_value/27_11_2026(defects)_BR24_ESI_Loyalty_(Canada)_Stored_Value.md#r4>) · [BR25 r4](<everywhere_gift_card_stored_value/27_11_2026(defects)_BR25_Everywhere_Gift_Card_Stored_Value.md#r4>) · [BR52 r4](<paypoint_stored_value/27_11_2026(defects)_BR52_PayPoint_Stored_Value.md#r4>) · [BR56 r4](<hrs_stored_value/27_11_2026(defects)_BR56_HRS_Stored_Value.md#r4>) · [BR60 r4](<the_home_depot_gift_card_stored_value/27_11_2026(defects)_BR60_The_Home_Depot_Gift_Card_Stored_Value.md#r4>) · [BR61 r4](<first_data_standard_gift_card_stored_value/27_11_2026(defects)_BR61_First_Data_Standard_Gift_Card_Stored_Value.md#r4>)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**Totals put stored value and ECA/TeleCheck service transactions in the wrong category**

</td>
<td align="left" valign="top">

`NEW`

</td>
<td align="left" valign="top">

10: BR13, BR17, BR18, BR23, BR24, BR25, BR52, BR56, BR60, BR61

</td>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

[BR13 r1](<eca_telecheck_service_check/27_11_2026(defects)_BR13_ECA_TeleCheck_Service_Check.md#r1>) · [BR17 r4](<incomm_stored_value/27_11_2026(defects)_BR17_InComm_Stored_Value.md#r4>) · [BR18 r5](<safeway_stored_value/27_11_2026(defects)_BR18_Safeway_Stored_Value.md#r5>) · [BR23 r5](<netspend_stored_value/27_11_2026(defects)_BR23_NetSpend_Stored_Value.md#r5>) · [BR24 r5](<esi_loyalty_canada_stored_value/27_11_2026(defects)_BR24_ESI_Loyalty_(Canada)_Stored_Value.md#r5>) · [BR25 r5](<everywhere_gift_card_stored_value/27_11_2026(defects)_BR25_Everywhere_Gift_Card_Stored_Value.md#r5>) · [BR52 r5](<paypoint_stored_value/27_11_2026(defects)_BR52_PayPoint_Stored_Value.md#r5>) · [BR56 r5](<hrs_stored_value/27_11_2026(defects)_BR56_HRS_Stored_Value.md#r5>) · [BR60 r5](<the_home_depot_gift_card_stored_value/27_11_2026(defects)_BR60_The_Home_Depot_Gift_Card_Stored_Value.md#r5>) · [BR61 r5](<first_data_standard_gift_card_stored_value/27_11_2026(defects)_BR61_First_Data_Standard_Gift_Card_Stored_Value.md#r5>)

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**The test data contradicts the test case's own rule check**

</td>
<td align="left" valign="top">

`D-07`

</td>
<td align="left" valign="top">

2: BR14, BR33

</td>
<td align="left" valign="top">

119

</td>
<td align="left" valign="top">

[BR14 r4](<moneris_canada_credit/27_11_2026(defects)_BR14_Moneris_(Canada)_Credit.md#r4>) · [BR33 r1](<first_data_loyalty_solutions_loyalty/27_11_2026(defects)_BR33_First_Data_Loyalty_solutions_Loyalty.md#r1>)

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**A Time-out Reversal is sent for a debit Completion, which ATL105 does not support**

</td>
<td align="left" valign="top">

`D-11`

</td>
<td align="left" valign="top">

2: BR40, BR54

</td>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

[BR40 r2](<maestro_direct_debit/27_11_2026(defects)_BR40_Maestro_Direct_Debit.md#r2>) · [BR54 r2](<interlink_debit/27_11_2026(defects)_BR54_Interlink_Debit.md#r2>)

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**A stored-card purchase is missing its transaction-initiation indicator**

</td>
<td align="left" valign="top">

`D-11`

</td>
<td align="left" valign="top">

2: BR3, BR4

</td>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

[BR3 r2](<mastercard_credit/27_11_2026(defects)_BR03_MasterCard_Credit.md#r2>) · [BR4 r3](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r3>)

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**The card data of a card-read request is only a 4-digit expiry instead of the Track 2 data**

</td>
<td align="left" valign="top">

`D-13`

</td>
<td align="left" valign="top">

1: BR14

</td>
<td align="left" valign="top">

262

</td>
<td align="left" valign="top">

[BR14 r1](<moneris_canada_credit/27_11_2026(defects)_BR14_Moneris_(Canada)_Credit.md#r1>)

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**The test claims Table 029 but its requests do not send it**

</td>
<td align="left" valign="top">

`C-10`

</td>
<td align="left" valign="top">

1: BR33

</td>
<td align="left" valign="top">

1

</td>
<td align="left" valign="top">

[BR33 r6](<first_data_loyalty_solutions_loyalty/27_11_2026(defects)_BR33_First_Data_Loyalty_solutions_Loyalty.md#r6>)

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Two tests send the same request but expect different response codes**

</td>
<td align="left" valign="top">

`C-08`

</td>
<td align="left" valign="top">

1: BR33

</td>
<td align="left" valign="top">

1

</td>
<td align="left" valign="top">

[BR33 r7](<first_data_loyalty_solutions_loyalty/27_11_2026(defects)_BR33_First_Data_Loyalty_solutions_Loyalty.md#r7>)

</td>
</tr>
</tbody>
</table>

## 3. Reported findings awaiting review (validator; not reviewed by the AI)

Found by the validator; confirm with the example of the row before raising it.

<table>
<thead>
<tr>
<th align="left" valign="top">#</th>
<th align="left" valign="top">Finding</th>
<th align="left" valign="top">Id</th>
<th align="left" valign="top">BRs</th>
<th align="left" valign="top">TCs in the rows</th>
<th align="left" valign="top">Rows</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

1

</td>
<td align="left" valign="top">

**The ATL105 quote cited in the test case is not word for word on its page**

</td>
<td align="left" valign="top">

`Q-03`

</td>
<td align="left" valign="top">

65: BR1, BR2, BR3, BR4, BR5, BR6, BR7, BR8, BR9, BR10, BR11, BR12, BR13, BR14, BR15, BR16, BR17, BR18, BR19, BR20, BR21, BR22, BR23, BR24, BR25, BR26, BR27, BR28, BR29, BR30, BR31, BR32, BR33, BR34, BR35, BR36, BR37, BR38, BR39, BR40, BR41, BR42, BR43, BR44, BR45, BR46, BR47, BR48, BR49, BR50, BR51, BR52, BR53, BR54, BR55, BR56, BR57, BR58, BR59, BR60, BR61, BR62, BR63, BR64, BR65

</td>
<td align="left" valign="top">

2,041

</td>
<td align="left" valign="top">

[BR1 r3](<american_express_credit/27_11_2026(defects)_BR01_American_Express_Credit.md#r3>) · [BR2 r4](<visa_credit/27_11_2026(defects)_BR02_Visa_Credit.md#r4>) · [BR3 r6](<mastercard_credit/27_11_2026(defects)_BR03_MasterCard_Credit.md#r6>) · [BR4 r8](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r8>) · [BR5 r4](<discover_network_credit/27_11_2026(defects)_BR05_Discover_Network_Credit.md#r4>) · [BR6 r5](<valero_fleet/27_11_2026(defects)_BR06_Valero_Fleet.md#r5>) · [BR7 r5](<valero_proprietary/27_11_2026(defects)_BR07_Valero_Proprietary.md#r5>) · [BR8 r3](<pulse_debit/27_11_2026(defects)_BR08_PULSE_Debit.md#r3>) · [BR9 r4](<pulse_pinless_debit/27_11_2026(defects)_BR09_PULSE_PINless.md#r4>) · [BR10 r4](<star_debit/27_11_2026(defects)_BR10_STAR_Debit.md#r4>) · [BR11 r4](<star_pinless_debit/27_11_2026(defects)_BR11_STAR_PINless.md#r4>) · [BR12 r2](<certegy_check/27_11_2026(defects)_BR12_Certegy_Check.md#r2>) · [BR13 r4](<eca_telecheck_service_check/27_11_2026(defects)_BR13_ECA_TeleCheck_Service_Check.md#r4>) · [BR14 r6](<moneris_canada_credit/27_11_2026(defects)_BR14_Moneris_(Canada)_Credit.md#r6>) · [BR15 r5](<buypass_fleet/27_11_2026(defects)_BR15_BUYPASS_Fleet.md#r5>) · [BR16 r5](<fleetcor2_fleet/27_11_2026(defects)_BR16_Fleetcor2_Fleet.md#r5>) · [BR17 r6](<incomm_stored_value/27_11_2026(defects)_BR17_InComm_Stored_Value.md#r6>) · [BR18 r7](<safeway_stored_value/27_11_2026(defects)_BR18_Safeway_Stored_Value.md#r7>) · [BR19 r4](<accel_debit/27_11_2026(defects)_BR19_Accel_Debit.md#r4>) · [BR20 r4](<accel_pinless_debit/27_11_2026(defects)_BR20_Accel_PINless.md#r4>) · [BR21 r5](<texaco_proprietary/27_11_2026(defects)_BR21_Texaco_Proprietary.md#r5>) · [BR22 r5](<fleetcor_fleet/27_11_2026(defects)_BR22_FleetCor_Fleet.md#r5>) · [BR23 r7](<netspend_stored_value/27_11_2026(defects)_BR23_NetSpend_Stored_Value.md#r7>) · [BR24 r7](<esi_loyalty_canada_stored_value/27_11_2026(defects)_BR24_ESI_Loyalty_(Canada)_Stored_Value.md#r7>) · [BR25 r7](<everywhere_gift_card_stored_value/27_11_2026(defects)_BR25_Everywhere_Gift_Card_Stored_Value.md#r7>) · [BR26 r3](<nyce_debit/27_11_2026(defects)_BR26_NYCE_Debit.md#r3>) · [BR27 r4](<nyce_pinless_debit/27_11_2026(defects)_BR27_NYCE_PINless.md#r4>) · [BR28 r5](<cardlock_bp_paypoint_fleet/27_11_2026(defects)_BR28_Cardlock_(BP_PayPoint)_Fleet.md#r5>) · [BR29 r5](<acormida_bp_paypoint_fleet/27_11_2026(defects)_BR29_Acormida_(BP_PayPoint)_Fleet.md#r5>) · [BR30 r5](<citi_proprietary/27_11_2026(defects)_BR30_Citi_Proprietary.md#r5>) · [BR31 r4](<comdata_fleet_fleet/27_11_2026(defects)_BR31_COMDATA_Fleet_Fleet.md#r4>) · [BR32 r5](<sun_oil_proprietary/27_11_2026(defects)_BR32_Sun_Oil_Proprietary.md#r5>) · [BR33 r8](<first_data_loyalty_solutions_loyalty/27_11_2026(defects)_BR33_First_Data_Loyalty_solutions_Loyalty.md#r8>) · [BR34 r5](<eca_telecheck_debit_proprietary/27_11_2026(defects)_BR34_ECA_TeleCheck_Debit_Proprietary.md#r5>) · [BR35 r5](<hsbc_direct_proprietary/27_11_2026(defects)_BR35_HSBC_Direct_Proprietary.md#r5>) · [BR36 r3](<a_toda_hora_banco_popular_debit/27_11_2026(defects)_BR36_A_Toda_Hora_Banco_Popular_Debit.md#r3>) · [BR37 r4](<a_toda_hora_banco_popular_pinless_debit/27_11_2026(defects)_BR37_A_Toda_Hora_Banco_Popular_PINless.md#r4>) · [BR38 r3](<a_toda_hora_banco_popular_ebt/27_11_2026(defects)_BR38_A_Toda_Hora_Banco_Popular_EBT.md#r3>) · [BR39 r5](<car_care_proprietary/27_11_2026(defects)_BR39_Car_Care_Proprietary.md#r5>) · [BR40 r3](<maestro_direct_debit/27_11_2026(defects)_BR40_Maestro_Direct_Debit.md#r3>) · [BR41 r6](<maestro_direct_pinless_debit/27_11_2026(defects)_BR41_Maestro_Direct_PINless.md#r6>) · [BR42 r3](<bank_of_america_paypoint_debit/27_11_2026(defects)_BR42_Bank_of_America_PayPoint_Debit.md#r3>) · [BR43 r4](<bank_of_america_paypoint_pinless_debit/27_11_2026(defects)_BR43_Bank_of_America_PayPoint_PINless.md#r4>) · [BR44 r3](<wells_fargo_paypoint_debit/27_11_2026(defects)_BR44_Wells_Fargo_PayPoint_Debit.md#r3>) · [BR45 r4](<wells_fargo_paypoint_pinless_debit/27_11_2026(defects)_BR45_Wells_Fargo_PayPoint_PINless.md#r4>) · [BR46 r3](<bank_of_america_direct_debit/27_11_2026(defects)_BR46_Bank_of_America_Direct_Debit.md#r3>) · [BR47 r4](<bank_of_america_direct_pinless_debit/27_11_2026(defects)_BR47_Bank_of_America_Direct_PINless.md#r4>) · [BR48 r3](<connectpay_debit/27_11_2026(defects)_BR48_ConnectPay_Debit.md#r3>) · [BR49 r4](<connectpay_pinless_debit/27_11_2026(defects)_BR49_ConnectPay_PINless.md#r4>) · [BR50 r3](<wells_fargo_direct_debit/27_11_2026(defects)_BR50_Wells_Fargo_Direct_Debit.md#r3>) · [BR51 r4](<wells_fargo_direct_pinless_debit/27_11_2026(defects)_BR51_Wells_Fargo_Direct_PINless.md#r4>) · [BR52 r7](<paypoint_stored_value/27_11_2026(defects)_BR52_PayPoint_Stored_Value.md#r7>) · [BR53 r2](<paypoint_check/27_11_2026(defects)_BR53_PayPoint_Check.md#r2>) · [BR54 r3](<interlink_debit/27_11_2026(defects)_BR54_Interlink_Debit.md#r3>) · [BR55 r4](<interlink_pinless_debit/27_11_2026(defects)_BR55_Interlink_PINless.md#r4>) · [BR56 r7](<hrs_stored_value/27_11_2026(defects)_BR56_HRS_Stored_Value.md#r7>) · [BR57 r3](<walmart_mdex_ebt/27_11_2026(defects)_BR57_Walmart_MDEX_EBT.md#r3>) · [BR58 r3](<bank_of_america_deluxe_ebt/27_11_2026(defects)_BR58_Bank_of_America_Deluxe_EBT.md#r3>) · [BR59 r3](<transactive_ebt_texas_ebt/27_11_2026(defects)_BR59_Transactive_EBT_(Texas)_EBT.md#r3>) · [BR60 r7](<the_home_depot_gift_card_stored_value/27_11_2026(defects)_BR60_The_Home_Depot_Gift_Card_Stored_Value.md#r7>) · [BR61 r7](<first_data_standard_gift_card_stored_value/27_11_2026(defects)_BR61_First_Data_Standard_Gift_Card_Stored_Value.md#r7>) · [BR62 r5](<hsbc_paypoint_proprietary/27_11_2026(defects)_BR62_HSBC_PayPoint_Proprietary.md#r5>) · [BR63 r5](<wex_iso_fleet/27_11_2026(defects)_BR63_WEX_ISO_Fleet.md#r5>) · [BR64 r3](<shazam_debit/27_11_2026(defects)_BR64_Shazam_Debit.md#r3>) · [BR65 r4](<shazam_pinless_debit/27_11_2026(defects)_BR65_Shazam_PINless.md#r4>)

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**The ATL105 rule exists, but the cited page does not state it**

</td>
<td align="left" valign="top">

`Q-04`

</td>
<td align="left" valign="top">

42: BR1, BR2, BR3, BR4, BR5, BR8, BR9, BR10, BR11, BR12, BR13, BR17, BR18, BR19, BR20, BR23, BR24, BR25, BR26, BR27, BR33, BR37, BR38, BR40, BR41, BR43, BR45, BR47, BR49, BR51, BR52, BR53, BR54, BR55, BR56, BR57, BR58, BR59, BR60, BR61, BR64, BR65

</td>
<td align="left" valign="top">

42

</td>
<td align="left" valign="top">

[BR1 r4](<american_express_credit/27_11_2026(defects)_BR01_American_Express_Credit.md#r4>) · [BR2 r5](<visa_credit/27_11_2026(defects)_BR02_Visa_Credit.md#r5>) · [BR3 r7](<mastercard_credit/27_11_2026(defects)_BR03_MasterCard_Credit.md#r7>) · [BR4 r11](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r11>) · [BR5 r5](<discover_network_credit/27_11_2026(defects)_BR05_Discover_Network_Credit.md#r5>) · [BR8 r4](<pulse_debit/27_11_2026(defects)_BR08_PULSE_Debit.md#r4>) · [BR9 r5](<pulse_pinless_debit/27_11_2026(defects)_BR09_PULSE_PINless.md#r5>) · [BR10 r5](<star_debit/27_11_2026(defects)_BR10_STAR_Debit.md#r5>) · [BR11 r5](<star_pinless_debit/27_11_2026(defects)_BR11_STAR_PINless.md#r5>) · [BR12 r3](<certegy_check/27_11_2026(defects)_BR12_Certegy_Check.md#r3>) · [BR13 r5](<eca_telecheck_service_check/27_11_2026(defects)_BR13_ECA_TeleCheck_Service_Check.md#r5>) · [BR17 r7](<incomm_stored_value/27_11_2026(defects)_BR17_InComm_Stored_Value.md#r7>) · [BR18 r8](<safeway_stored_value/27_11_2026(defects)_BR18_Safeway_Stored_Value.md#r8>) · [BR19 r5](<accel_debit/27_11_2026(defects)_BR19_Accel_Debit.md#r5>) · [BR20 r5](<accel_pinless_debit/27_11_2026(defects)_BR20_Accel_PINless.md#r5>) · [BR23 r8](<netspend_stored_value/27_11_2026(defects)_BR23_NetSpend_Stored_Value.md#r8>) · [BR24 r8](<esi_loyalty_canada_stored_value/27_11_2026(defects)_BR24_ESI_Loyalty_(Canada)_Stored_Value.md#r8>) · [BR25 r8](<everywhere_gift_card_stored_value/27_11_2026(defects)_BR25_Everywhere_Gift_Card_Stored_Value.md#r8>) · [BR26 r4](<nyce_debit/27_11_2026(defects)_BR26_NYCE_Debit.md#r4>) · [BR27 r5](<nyce_pinless_debit/27_11_2026(defects)_BR27_NYCE_PINless.md#r5>) · [BR33 r9](<first_data_loyalty_solutions_loyalty/27_11_2026(defects)_BR33_First_Data_Loyalty_solutions_Loyalty.md#r9>) · [BR37 r5](<a_toda_hora_banco_popular_pinless_debit/27_11_2026(defects)_BR37_A_Toda_Hora_Banco_Popular_PINless.md#r5>) · [BR38 r4](<a_toda_hora_banco_popular_ebt/27_11_2026(defects)_BR38_A_Toda_Hora_Banco_Popular_EBT.md#r4>) · [BR40 r4](<maestro_direct_debit/27_11_2026(defects)_BR40_Maestro_Direct_Debit.md#r4>) · [BR41 r7](<maestro_direct_pinless_debit/27_11_2026(defects)_BR41_Maestro_Direct_PINless.md#r7>) · [BR43 r5](<bank_of_america_paypoint_pinless_debit/27_11_2026(defects)_BR43_Bank_of_America_PayPoint_PINless.md#r5>) · [BR45 r5](<wells_fargo_paypoint_pinless_debit/27_11_2026(defects)_BR45_Wells_Fargo_PayPoint_PINless.md#r5>) · [BR47 r5](<bank_of_america_direct_pinless_debit/27_11_2026(defects)_BR47_Bank_of_America_Direct_PINless.md#r5>) · [BR49 r5](<connectpay_pinless_debit/27_11_2026(defects)_BR49_ConnectPay_PINless.md#r5>) · [BR51 r5](<wells_fargo_direct_pinless_debit/27_11_2026(defects)_BR51_Wells_Fargo_Direct_PINless.md#r5>) · [BR52 r8](<paypoint_stored_value/27_11_2026(defects)_BR52_PayPoint_Stored_Value.md#r8>) · [BR53 r3](<paypoint_check/27_11_2026(defects)_BR53_PayPoint_Check.md#r3>) · [BR54 r4](<interlink_debit/27_11_2026(defects)_BR54_Interlink_Debit.md#r4>) · [BR55 r5](<interlink_pinless_debit/27_11_2026(defects)_BR55_Interlink_PINless.md#r5>) · [BR56 r8](<hrs_stored_value/27_11_2026(defects)_BR56_HRS_Stored_Value.md#r8>) · [BR57 r4](<walmart_mdex_ebt/27_11_2026(defects)_BR57_Walmart_MDEX_EBT.md#r4>) · [BR58 r4](<bank_of_america_deluxe_ebt/27_11_2026(defects)_BR58_Bank_of_America_Deluxe_EBT.md#r4>) · [BR59 r4](<transactive_ebt_texas_ebt/27_11_2026(defects)_BR59_Transactive_EBT_(Texas)_EBT.md#r4>) · [BR60 r8](<the_home_depot_gift_card_stored_value/27_11_2026(defects)_BR60_The_Home_Depot_Gift_Card_Stored_Value.md#r8>) · [BR61 r8](<first_data_standard_gift_card_stored_value/27_11_2026(defects)_BR61_First_Data_Standard_Gift_Card_Stored_Value.md#r8>) · [BR64 r4](<shazam_debit/27_11_2026(defects)_BR64_Shazam_Debit.md#r4>) · [BR65 r5](<shazam_pinless_debit/27_11_2026(defects)_BR65_Shazam_PINless.md#r5>)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**The Approval Number is empty where the checker expects one**

</td>
<td align="left" valign="top">

`D-11`

</td>
<td align="left" valign="top">

35: BR4, BR6, BR7, BR9, BR11, BR12, BR15, BR16, BR20, BR21, BR22, BR27, BR28, BR29, BR30, BR32, BR34, BR35, BR37, BR38, BR39, BR41, BR43, BR45, BR47, BR49, BR51, BR53, BR55, BR57, BR58, BR59, BR62, BR63, BR65

</td>
<td align="left" valign="top">

83

</td>
<td align="left" valign="top">

[BR4 r5](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r5>) · [BR6 r3](<valero_fleet/27_11_2026(defects)_BR06_Valero_Fleet.md#r3>) · [BR7 r3](<valero_proprietary/27_11_2026(defects)_BR07_Valero_Proprietary.md#r3>) · [BR9 r3](<pulse_pinless_debit/27_11_2026(defects)_BR09_PULSE_PINless.md#r3>) · [BR11 r3](<star_pinless_debit/27_11_2026(defects)_BR11_STAR_PINless.md#r3>) · [BR12 r1](<certegy_check/27_11_2026(defects)_BR12_Certegy_Check.md#r1>) · [BR15 r3](<buypass_fleet/27_11_2026(defects)_BR15_BUYPASS_Fleet.md#r3>) · [BR16 r3](<fleetcor2_fleet/27_11_2026(defects)_BR16_Fleetcor2_Fleet.md#r3>) · [BR20 r3](<accel_pinless_debit/27_11_2026(defects)_BR20_Accel_PINless.md#r3>) · [BR21 r3](<texaco_proprietary/27_11_2026(defects)_BR21_Texaco_Proprietary.md#r3>) · [BR22 r3](<fleetcor_fleet/27_11_2026(defects)_BR22_FleetCor_Fleet.md#r3>) · [BR27 r3](<nyce_pinless_debit/27_11_2026(defects)_BR27_NYCE_PINless.md#r3>) · [BR28 r3](<cardlock_bp_paypoint_fleet/27_11_2026(defects)_BR28_Cardlock_(BP_PayPoint)_Fleet.md#r3>) · [BR29 r3](<acormida_bp_paypoint_fleet/27_11_2026(defects)_BR29_Acormida_(BP_PayPoint)_Fleet.md#r3>) · [BR30 r3](<citi_proprietary/27_11_2026(defects)_BR30_Citi_Proprietary.md#r3>) · [BR32 r3](<sun_oil_proprietary/27_11_2026(defects)_BR32_Sun_Oil_Proprietary.md#r3>) · [BR34 r3](<eca_telecheck_debit_proprietary/27_11_2026(defects)_BR34_ECA_TeleCheck_Debit_Proprietary.md#r3>) · [BR35 r3](<hsbc_direct_proprietary/27_11_2026(defects)_BR35_HSBC_Direct_Proprietary.md#r3>) · [BR37 r3](<a_toda_hora_banco_popular_pinless_debit/27_11_2026(defects)_BR37_A_Toda_Hora_Banco_Popular_PINless.md#r3>) · [BR38 r2](<a_toda_hora_banco_popular_ebt/27_11_2026(defects)_BR38_A_Toda_Hora_Banco_Popular_EBT.md#r2>) · [BR39 r3](<car_care_proprietary/27_11_2026(defects)_BR39_Car_Care_Proprietary.md#r3>) · [BR41 r5](<maestro_direct_pinless_debit/27_11_2026(defects)_BR41_Maestro_Direct_PINless.md#r5>) · [BR43 r3](<bank_of_america_paypoint_pinless_debit/27_11_2026(defects)_BR43_Bank_of_America_PayPoint_PINless.md#r3>) · [BR45 r3](<wells_fargo_paypoint_pinless_debit/27_11_2026(defects)_BR45_Wells_Fargo_PayPoint_PINless.md#r3>) · [BR47 r3](<bank_of_america_direct_pinless_debit/27_11_2026(defects)_BR47_Bank_of_America_Direct_PINless.md#r3>) · [BR49 r3](<connectpay_pinless_debit/27_11_2026(defects)_BR49_ConnectPay_PINless.md#r3>) · [BR51 r3](<wells_fargo_direct_pinless_debit/27_11_2026(defects)_BR51_Wells_Fargo_Direct_PINless.md#r3>) · [BR53 r1](<paypoint_check/27_11_2026(defects)_BR53_PayPoint_Check.md#r1>) · [BR55 r3](<interlink_pinless_debit/27_11_2026(defects)_BR55_Interlink_PINless.md#r3>) · [BR57 r2](<walmart_mdex_ebt/27_11_2026(defects)_BR57_Walmart_MDEX_EBT.md#r2>) · [BR58 r2](<bank_of_america_deluxe_ebt/27_11_2026(defects)_BR58_Bank_of_America_Deluxe_EBT.md#r2>) · [BR59 r2](<transactive_ebt_texas_ebt/27_11_2026(defects)_BR59_Transactive_EBT_(Texas)_EBT.md#r2>) · [BR62 r3](<hsbc_paypoint_proprietary/27_11_2026(defects)_BR62_HSBC_PayPoint_Proprietary.md#r3>) · [BR63 r3](<wex_iso_fleet/27_11_2026(defects)_BR63_WEX_ISO_Fleet.md#r3>) · [BR65 r3](<shazam_pinless_debit/27_11_2026(defects)_BR65_Shazam_PINless.md#r3>)

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**The entry mode of a negative test is not one the checker accepts**

</td>
<td align="left" valign="top">

`D-09`

</td>
<td align="left" valign="top">

24: BR2, BR4, BR6, BR7, BR15, BR16, BR21, BR22, BR28, BR29, BR30, BR31, BR32, BR34, BR35, BR36, BR39, BR42, BR44, BR46, BR48, BR50, BR62, BR63

</td>
<td align="left" valign="top">

31

</td>
<td align="left" valign="top">

[BR2 r2](<visa_credit/27_11_2026(defects)_BR02_Visa_Credit.md#r2>) · [BR4 r7](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r7>) · [BR6 r4](<valero_fleet/27_11_2026(defects)_BR06_Valero_Fleet.md#r4>) · [BR7 r4](<valero_proprietary/27_11_2026(defects)_BR07_Valero_Proprietary.md#r4>) · [BR15 r4](<buypass_fleet/27_11_2026(defects)_BR15_BUYPASS_Fleet.md#r4>) · [BR16 r4](<fleetcor2_fleet/27_11_2026(defects)_BR16_Fleetcor2_Fleet.md#r4>) · [BR21 r4](<texaco_proprietary/27_11_2026(defects)_BR21_Texaco_Proprietary.md#r4>) · [BR22 r4](<fleetcor_fleet/27_11_2026(defects)_BR22_FleetCor_Fleet.md#r4>) · [BR28 r4](<cardlock_bp_paypoint_fleet/27_11_2026(defects)_BR28_Cardlock_(BP_PayPoint)_Fleet.md#r4>) · [BR29 r4](<acormida_bp_paypoint_fleet/27_11_2026(defects)_BR29_Acormida_(BP_PayPoint)_Fleet.md#r4>) · [BR30 r4](<citi_proprietary/27_11_2026(defects)_BR30_Citi_Proprietary.md#r4>) · [BR31 r3](<comdata_fleet_fleet/27_11_2026(defects)_BR31_COMDATA_Fleet_Fleet.md#r3>) · [BR32 r4](<sun_oil_proprietary/27_11_2026(defects)_BR32_Sun_Oil_Proprietary.md#r4>) · [BR34 r4](<eca_telecheck_debit_proprietary/27_11_2026(defects)_BR34_ECA_TeleCheck_Debit_Proprietary.md#r4>) · [BR35 r4](<hsbc_direct_proprietary/27_11_2026(defects)_BR35_HSBC_Direct_Proprietary.md#r4>) · [BR36 r2](<a_toda_hora_banco_popular_debit/27_11_2026(defects)_BR36_A_Toda_Hora_Banco_Popular_Debit.md#r2>) · [BR39 r4](<car_care_proprietary/27_11_2026(defects)_BR39_Car_Care_Proprietary.md#r4>) · [BR42 r2](<bank_of_america_paypoint_debit/27_11_2026(defects)_BR42_Bank_of_America_PayPoint_Debit.md#r2>) · [BR44 r2](<wells_fargo_paypoint_debit/27_11_2026(defects)_BR44_Wells_Fargo_PayPoint_Debit.md#r2>) · [BR46 r2](<bank_of_america_direct_debit/27_11_2026(defects)_BR46_Bank_of_America_Direct_Debit.md#r2>) · [BR48 r2](<connectpay_debit/27_11_2026(defects)_BR48_ConnectPay_Debit.md#r2>) · [BR50 r2](<wells_fargo_direct_debit/27_11_2026(defects)_BR50_Wells_Fargo_Direct_Debit.md#r2>) · [BR62 r4](<hsbc_paypoint_proprietary/27_11_2026(defects)_BR62_HSBC_PayPoint_Proprietary.md#r4>) · [BR63 r4](<wex_iso_fleet/27_11_2026(defects)_BR63_WEX_ISO_Fleet.md#r4>)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**A negative test also sends empty card data**

</td>
<td align="left" valign="top">

`D-09`

</td>
<td align="left" valign="top">

14: BR8, BR10, BR17, BR18, BR19, BR23, BR24, BR25, BR26, BR52, BR56, BR60, BR61, BR64

</td>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

[BR8 r2](<pulse_debit/27_11_2026(defects)_BR08_PULSE_Debit.md#r2>) · [BR10 r3](<star_debit/27_11_2026(defects)_BR10_STAR_Debit.md#r3>) · [BR17 r5](<incomm_stored_value/27_11_2026(defects)_BR17_InComm_Stored_Value.md#r5>) · [BR18 r6](<safeway_stored_value/27_11_2026(defects)_BR18_Safeway_Stored_Value.md#r6>) · [BR19 r3](<accel_debit/27_11_2026(defects)_BR19_Accel_Debit.md#r3>) · [BR23 r6](<netspend_stored_value/27_11_2026(defects)_BR23_NetSpend_Stored_Value.md#r6>) · [BR24 r6](<esi_loyalty_canada_stored_value/27_11_2026(defects)_BR24_ESI_Loyalty_(Canada)_Stored_Value.md#r6>) · [BR25 r6](<everywhere_gift_card_stored_value/27_11_2026(defects)_BR25_Everywhere_Gift_Card_Stored_Value.md#r6>) · [BR26 r2](<nyce_debit/27_11_2026(defects)_BR26_NYCE_Debit.md#r2>) · [BR52 r6](<paypoint_stored_value/27_11_2026(defects)_BR52_PayPoint_Stored_Value.md#r6>) · [BR56 r6](<hrs_stored_value/27_11_2026(defects)_BR56_HRS_Stored_Value.md#r6>) · [BR60 r6](<the_home_depot_gift_card_stored_value/27_11_2026(defects)_BR60_The_Home_Depot_Gift_Card_Stored_Value.md#r6>) · [BR61 r6](<first_data_standard_gift_card_stored_value/27_11_2026(defects)_BR61_First_Data_Standard_Gift_Card_Stored_Value.md#r6>) · [BR64 r2](<shazam_debit/27_11_2026(defects)_BR64_Shazam_Debit.md#r2>)

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**The ATL105 quote cited in the test case comes from an unrelated section**

</td>
<td align="left" valign="top">

`Q-04`

</td>
<td align="left" valign="top">

5: BR1, BR2, BR3, BR5, BR14

</td>
<td align="left" valign="top">

231

</td>
<td align="left" valign="top">

[BR1 r2](<american_express_credit/27_11_2026(defects)_BR01_American_Express_Credit.md#r2>) · [BR2 r3](<visa_credit/27_11_2026(defects)_BR02_Visa_Credit.md#r3>) · [BR3 r5](<mastercard_credit/27_11_2026(defects)_BR03_MasterCard_Credit.md#r5>) · [BR5 r3](<discover_network_credit/27_11_2026(defects)_BR05_Discover_Network_Credit.md#r3>) · [BR14 r5](<moneris_canada_credit/27_11_2026(defects)_BR14_Moneris_(Canada)_Credit.md#r5>)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**The ATL105 quote cited in the test case is on the neighbouring page**

</td>
<td align="left" valign="top">

`Q-02`

</td>
<td align="left" valign="top">

4: BR4, BR6, BR15, BR63

</td>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

[BR4 r9](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r9>) · [BR6 r6](<valero_fleet/27_11_2026(defects)_BR06_Valero_Fleet.md#r6>) · [BR15 r6](<buypass_fleet/27_11_2026(defects)_BR15_BUYPASS_Fleet.md#r6>) · [BR63 r6](<wex_iso_fleet/27_11_2026(defects)_BR63_WEX_ISO_Fleet.md#r6>)

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**The checker expects a Financial Transaction Request, but the file is another request type**

</td>
<td align="left" valign="top">

`D-11`

</td>
<td align="left" valign="top">

2: BR13, BR33

</td>
<td align="left" valign="top">

219

</td>
<td align="left" valign="top">

[BR13 r2](<eca_telecheck_service_check/27_11_2026(defects)_BR13_ECA_TeleCheck_Service_Check.md#r2>) · [BR33 r3](<first_data_loyalty_solutions_loyalty/27_11_2026(defects)_BR33_First_Data_Loyalty_solutions_Loyalty.md#r3>)

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**The checker reports missing Credential on File indicators in a negative test**

</td>
<td align="left" valign="top">

`D-09`

</td>
<td align="left" valign="top">

2: BR4, BR41

</td>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

[BR4 r6](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r6>) · [BR41 r4](<maestro_direct_pinless_debit/27_11_2026(defects)_BR41_Maestro_Direct_PINless.md#r4>)

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**The entry-mode capability digit and the terminal capability disagree**

</td>
<td align="left" valign="top">

`D-09`

</td>
<td align="left" valign="top">

2: BR3, BR5

</td>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

[BR3 r4](<mastercard_credit/27_11_2026(defects)_BR03_MasterCard_Credit.md#r4>) · [BR5 r2](<discover_network_credit/27_11_2026(defects)_BR05_Discover_Network_Credit.md#r2>)

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**The checker expects a Financial Transaction Request in a negative test, but the file is another request type**

</td>
<td align="left" valign="top">

`D-09`

</td>
<td align="left" valign="top">

1: BR33

</td>
<td align="left" valign="top">

41

</td>
<td align="left" valign="top">

[BR33 r4](<first_data_loyalty_solutions_loyalty/27_11_2026(defects)_BR33_First_Data_Loyalty_solutions_Loyalty.md#r4>)

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**A negative test also breaks its own entry-mode rule check**

</td>
<td align="left" valign="top">

`D-09`

</td>
<td align="left" valign="top">

1: BR33

</td>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

[BR33 r5](<first_data_loyalty_solutions_loyalty/27_11_2026(defects)_BR33_First_Data_Loyalty_solutions_Loyalty.md#r5>)

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**The checker reports missing Credential on File indicators**

</td>
<td align="left" valign="top">

`D-11`

</td>
<td align="left" valign="top">

1: BR41

</td>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

[BR41 r3](<maestro_direct_pinless_debit/27_11_2026(defects)_BR41_Maestro_Direct_PINless.md#r3>)

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**The checker reports the Prompt Code card type of a negative test**

</td>
<td align="left" valign="top">

`D-09`

</td>
<td align="left" valign="top">

1: BR13

</td>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

[BR13 r3](<eca_telecheck_service_check/27_11_2026(defects)_BR13_ECA_TeleCheck_Service_Check.md#r3>)

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**The quote cited in the test case is not in ATL105**

</td>
<td align="left" valign="top">

`Q-01`

</td>
<td align="left" valign="top">

1: BR4

</td>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

[BR4 r10](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r10>)

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**The oversized table data has no declared table length**

</td>
<td align="left" valign="top">

`D-09`

</td>
<td align="left" valign="top">

1: BR3

</td>
<td align="left" valign="top">

1

</td>
<td align="left" valign="top">

[BR3 r3](<mastercard_credit/27_11_2026(defects)_BR03_MasterCard_Credit.md#r3>)

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**An outdated page is cited for the POS Entry Mode table**

</td>
<td align="left" valign="top">

`Q-02`

</td>
<td align="left" valign="top">

1: BR3

</td>
<td align="left" valign="top">

1

</td>
<td align="left" valign="top">

[BR3 r8](<mastercard_credit/27_11_2026(defects)_BR03_MasterCard_Credit.md#r8>)

</td>
</tr>
</tbody>
</table>

## 4. Open items for BUYPASS / SME / client

Not confirmed defects: points the specification alone cannot decide, and values only the client can supply.

<table>
<thead>
<tr>
<th align="left" valign="top">#</th>
<th align="left" valign="top">Open item</th>
<th align="left" valign="top">Id</th>
<th align="left" valign="top">BRs</th>
<th align="left" valign="top">Reviewed TCs</th>
<th align="left" valign="top">TCs in the rows</th>
<th align="left" valign="top">Rows</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

1

</td>
<td align="left" valign="top">

**The Terminal Identifier is a generated placeholder, yet the test cases are marked ready**

</td>
<td align="left" valign="top">

`I-01`

</td>
<td align="left" valign="top">

65: BR1, BR2, BR3, BR4, BR5, BR6, BR7, BR8, BR9, BR10, BR11, BR12, BR13, BR14, BR15, BR16, BR17, BR18, BR19, BR20, BR21, BR22, BR23, BR24, BR25, BR26, BR27, BR28, BR29, BR30, BR31, BR32, BR33, BR34, BR35, BR36, BR37, BR38, BR39, BR40, BR41, BR42, BR43, BR44, BR45, BR46, BR47, BR48, BR49, BR50, BR51, BR52, BR53, BR54, BR55, BR56, BR57, BR58, BR59, BR60, BR61, BR62, BR63, BR64, BR65

</td>
<td align="left" valign="top">

0

</td>
<td align="left" valign="top">

25,198

</td>
<td align="left" valign="top">

[BR1 r18](<american_express_credit/27_11_2026(defects)_BR01_American_Express_Credit.md#r18>) · [BR2 r19](<visa_credit/27_11_2026(defects)_BR02_Visa_Credit.md#r19>) · [BR3 r23](<mastercard_credit/27_11_2026(defects)_BR03_MasterCard_Credit.md#r23>) · [BR4 r26](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r26>) · [BR5 r19](<discover_network_credit/27_11_2026(defects)_BR05_Discover_Network_Credit.md#r19>) · [BR6 r19](<valero_fleet/27_11_2026(defects)_BR06_Valero_Fleet.md#r19>) · [BR7 r17](<valero_proprietary/27_11_2026(defects)_BR07_Valero_Proprietary.md#r17>) · [BR8 r13](<pulse_debit/27_11_2026(defects)_BR08_PULSE_Debit.md#r13>) · [BR9 r17](<pulse_pinless_debit/27_11_2026(defects)_BR09_PULSE_PINless.md#r17>) · [BR10 r16](<star_debit/27_11_2026(defects)_BR10_STAR_Debit.md#r16>) · [BR11 r16](<star_pinless_debit/27_11_2026(defects)_BR11_STAR_PINless.md#r16>) · [BR12 r10](<certegy_check/27_11_2026(defects)_BR12_Certegy_Check.md#r10>) · [BR13 r12](<eca_telecheck_service_check/27_11_2026(defects)_BR13_ECA_TeleCheck_Service_Check.md#r12>) · [BR14 r17](<moneris_canada_credit/27_11_2026(defects)_BR14_Moneris_(Canada)_Credit.md#r17>) · [BR15 r19](<buypass_fleet/27_11_2026(defects)_BR15_BUYPASS_Fleet.md#r19>) · [BR16 r18](<fleetcor2_fleet/27_11_2026(defects)_BR16_Fleetcor2_Fleet.md#r18>) · [BR17 r18](<incomm_stored_value/27_11_2026(defects)_BR17_InComm_Stored_Value.md#r18>) · [BR18 r19](<safeway_stored_value/27_11_2026(defects)_BR18_Safeway_Stored_Value.md#r19>) · [BR19 r16](<accel_debit/27_11_2026(defects)_BR19_Accel_Debit.md#r16>) · [BR20 r16](<accel_pinless_debit/27_11_2026(defects)_BR20_Accel_PINless.md#r16>) · [BR21 r18](<texaco_proprietary/27_11_2026(defects)_BR21_Texaco_Proprietary.md#r18>) · [BR22 r17](<fleetcor_fleet/27_11_2026(defects)_BR22_FleetCor_Fleet.md#r17>) · [BR23 r20](<netspend_stored_value/27_11_2026(defects)_BR23_NetSpend_Stored_Value.md#r20>) · [BR24 r20](<esi_loyalty_canada_stored_value/27_11_2026(defects)_BR24_ESI_Loyalty_(Canada)_Stored_Value.md#r20>) · [BR25 r20](<everywhere_gift_card_stored_value/27_11_2026(defects)_BR25_Everywhere_Gift_Card_Stored_Value.md#r20>) · [BR26 r13](<nyce_debit/27_11_2026(defects)_BR26_NYCE_Debit.md#r13>) · [BR27 r17](<nyce_pinless_debit/27_11_2026(defects)_BR27_NYCE_PINless.md#r17>) · [BR28 r19](<cardlock_bp_paypoint_fleet/27_11_2026(defects)_BR28_Cardlock_(BP_PayPoint)_Fleet.md#r19>) · [BR29 r19](<acormida_bp_paypoint_fleet/27_11_2026(defects)_BR29_Acormida_(BP_PayPoint)_Fleet.md#r19>) · [BR30 r18](<citi_proprietary/27_11_2026(defects)_BR30_Citi_Proprietary.md#r18>) · [BR31 r16](<comdata_fleet_fleet/27_11_2026(defects)_BR31_COMDATA_Fleet_Fleet.md#r16>) · [BR32 r18](<sun_oil_proprietary/27_11_2026(defects)_BR32_Sun_Oil_Proprietary.md#r18>) · [BR33 r16](<first_data_loyalty_solutions_loyalty/27_11_2026(defects)_BR33_First_Data_Loyalty_solutions_Loyalty.md#r16>) · [BR34 r18](<eca_telecheck_debit_proprietary/27_11_2026(defects)_BR34_ECA_TeleCheck_Debit_Proprietary.md#r18>) · [BR35 r18](<hsbc_direct_proprietary/27_11_2026(defects)_BR35_HSBC_Direct_Proprietary.md#r18>) · [BR36 r11](<a_toda_hora_banco_popular_debit/27_11_2026(defects)_BR36_A_Toda_Hora_Banco_Popular_Debit.md#r11>) · [BR37 r17](<a_toda_hora_banco_popular_pinless_debit/27_11_2026(defects)_BR37_A_Toda_Hora_Banco_Popular_PINless.md#r17>) · [BR38 r14](<a_toda_hora_banco_popular_ebt/27_11_2026(defects)_BR38_A_Toda_Hora_Banco_Popular_EBT.md#r14>) · [BR39 r18](<car_care_proprietary/27_11_2026(defects)_BR39_Car_Care_Proprietary.md#r18>) · [BR40 r15](<maestro_direct_debit/27_11_2026(defects)_BR40_Maestro_Direct_Debit.md#r15>) · [BR41 r19](<maestro_direct_pinless_debit/27_11_2026(defects)_BR41_Maestro_Direct_PINless.md#r19>) · [BR42 r11](<bank_of_america_paypoint_debit/27_11_2026(defects)_BR42_Bank_of_America_PayPoint_Debit.md#r11>) · [BR43 r17](<bank_of_america_paypoint_pinless_debit/27_11_2026(defects)_BR43_Bank_of_America_PayPoint_PINless.md#r17>) · [BR44 r11](<wells_fargo_paypoint_debit/27_11_2026(defects)_BR44_Wells_Fargo_PayPoint_Debit.md#r11>) · [BR45 r17](<wells_fargo_paypoint_pinless_debit/27_11_2026(defects)_BR45_Wells_Fargo_PayPoint_PINless.md#r17>) · [BR46 r11](<bank_of_america_direct_debit/27_11_2026(defects)_BR46_Bank_of_America_Direct_Debit.md#r11>) · [BR47 r17](<bank_of_america_direct_pinless_debit/27_11_2026(defects)_BR47_Bank_of_America_Direct_PINless.md#r17>) · [BR48 r11](<connectpay_debit/27_11_2026(defects)_BR48_ConnectPay_Debit.md#r11>) · [BR49 r17](<connectpay_pinless_debit/27_11_2026(defects)_BR49_ConnectPay_PINless.md#r17>) · [BR50 r11](<wells_fargo_direct_debit/27_11_2026(defects)_BR50_Wells_Fargo_Direct_Debit.md#r11>) · [BR51 r17](<wells_fargo_direct_pinless_debit/27_11_2026(defects)_BR51_Wells_Fargo_Direct_PINless.md#r17>) · [BR52 r20](<paypoint_stored_value/27_11_2026(defects)_BR52_PayPoint_Stored_Value.md#r20>) · [BR53 r11](<paypoint_check/27_11_2026(defects)_BR53_PayPoint_Check.md#r11>) · [BR54 r14](<interlink_debit/27_11_2026(defects)_BR54_Interlink_Debit.md#r14>) · [BR55 r17](<interlink_pinless_debit/27_11_2026(defects)_BR55_Interlink_PINless.md#r17>) · [BR56 r20](<hrs_stored_value/27_11_2026(defects)_BR56_HRS_Stored_Value.md#r20>) · [BR57 r14](<walmart_mdex_ebt/27_11_2026(defects)_BR57_Walmart_MDEX_EBT.md#r14>) · [BR58 r14](<bank_of_america_deluxe_ebt/27_11_2026(defects)_BR58_Bank_of_America_Deluxe_EBT.md#r14>) · [BR59 r14](<transactive_ebt_texas_ebt/27_11_2026(defects)_BR59_Transactive_EBT_(Texas)_EBT.md#r14>) · [BR60 r20](<the_home_depot_gift_card_stored_value/27_11_2026(defects)_BR60_The_Home_Depot_Gift_Card_Stored_Value.md#r20>) · [BR61 r20](<first_data_standard_gift_card_stored_value/27_11_2026(defects)_BR61_First_Data_Standard_Gift_Card_Stored_Value.md#r20>) · [BR62 r18](<hsbc_paypoint_proprietary/27_11_2026(defects)_BR62_HSBC_PayPoint_Proprietary.md#r18>) · [BR63 r19](<wex_iso_fleet/27_11_2026(defects)_BR63_WEX_ISO_Fleet.md#r19>) · [BR64 r13](<shazam_debit/27_11_2026(defects)_BR64_Shazam_Debit.md#r13>) · [BR65 r17](<shazam_pinless_debit/27_11_2026(defects)_BR65_Shazam_PINless.md#r17>)

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)**

</td>
<td align="left" valign="top">

`I-12`

</td>
<td align="left" valign="top">

65: BR1, BR2, BR3, BR4, BR5, BR6, BR7, BR8, BR9, BR10, BR11, BR12, BR13, BR14, BR15, BR16, BR17, BR18, BR19, BR20, BR21, BR22, BR23, BR24, BR25, BR26, BR27, BR28, BR29, BR30, BR31, BR32, BR33, BR34, BR35, BR36, BR37, BR38, BR39, BR40, BR41, BR42, BR43, BR44, BR45, BR46, BR47, BR48, BR49, BR50, BR51, BR52, BR53, BR54, BR55, BR56, BR57, BR58, BR59, BR60, BR61, BR62, BR63, BR64, BR65

</td>
<td align="left" valign="top">

131

</td>
<td align="left" valign="top">

17,182

</td>
<td align="left" valign="top">

[BR1 r21](<american_express_credit/27_11_2026(defects)_BR01_American_Express_Credit.md#r21>) · [BR2 r22](<visa_credit/27_11_2026(defects)_BR02_Visa_Credit.md#r22>) · [BR3 r26](<mastercard_credit/27_11_2026(defects)_BR03_MasterCard_Credit.md#r26>) · [BR4 r29](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r29>) · [BR5 r23](<discover_network_credit/27_11_2026(defects)_BR05_Discover_Network_Credit.md#r23>) · [BR6 r21](<valero_fleet/27_11_2026(defects)_BR06_Valero_Fleet.md#r21>) · [BR7 r19](<valero_proprietary/27_11_2026(defects)_BR07_Valero_Proprietary.md#r19>) · [BR8 r16](<pulse_debit/27_11_2026(defects)_BR08_PULSE_Debit.md#r16>) · [BR9 r20](<pulse_pinless_debit/27_11_2026(defects)_BR09_PULSE_PINless.md#r20>) · [BR10 r19](<star_debit/27_11_2026(defects)_BR10_STAR_Debit.md#r19>) · [BR11 r19](<star_pinless_debit/27_11_2026(defects)_BR11_STAR_PINless.md#r19>) · [BR12 r13](<certegy_check/27_11_2026(defects)_BR12_Certegy_Check.md#r13>) · [BR13 r15](<eca_telecheck_service_check/27_11_2026(defects)_BR13_ECA_TeleCheck_Service_Check.md#r15>) · [BR14 r19](<moneris_canada_credit/27_11_2026(defects)_BR14_Moneris_(Canada)_Credit.md#r19>) · [BR15 r21](<buypass_fleet/27_11_2026(defects)_BR15_BUYPASS_Fleet.md#r21>) · [BR16 r20](<fleetcor2_fleet/27_11_2026(defects)_BR16_Fleetcor2_Fleet.md#r20>) · [BR17 r21](<incomm_stored_value/27_11_2026(defects)_BR17_InComm_Stored_Value.md#r21>) · [BR18 r22](<safeway_stored_value/27_11_2026(defects)_BR18_Safeway_Stored_Value.md#r22>) · [BR19 r19](<accel_debit/27_11_2026(defects)_BR19_Accel_Debit.md#r19>) · [BR20 r19](<accel_pinless_debit/27_11_2026(defects)_BR20_Accel_PINless.md#r19>) · [BR21 r20](<texaco_proprietary/27_11_2026(defects)_BR21_Texaco_Proprietary.md#r20>) · [BR22 r19](<fleetcor_fleet/27_11_2026(defects)_BR22_FleetCor_Fleet.md#r19>) · [BR23 r23](<netspend_stored_value/27_11_2026(defects)_BR23_NetSpend_Stored_Value.md#r23>) · [BR24 r23](<esi_loyalty_canada_stored_value/27_11_2026(defects)_BR24_ESI_Loyalty_(Canada)_Stored_Value.md#r23>) · [BR25 r23](<everywhere_gift_card_stored_value/27_11_2026(defects)_BR25_Everywhere_Gift_Card_Stored_Value.md#r23>) · [BR26 r16](<nyce_debit/27_11_2026(defects)_BR26_NYCE_Debit.md#r16>) · [BR27 r20](<nyce_pinless_debit/27_11_2026(defects)_BR27_NYCE_PINless.md#r20>) · [BR28 r21](<cardlock_bp_paypoint_fleet/27_11_2026(defects)_BR28_Cardlock_(BP_PayPoint)_Fleet.md#r21>) · [BR29 r21](<acormida_bp_paypoint_fleet/27_11_2026(defects)_BR29_Acormida_(BP_PayPoint)_Fleet.md#r21>) · [BR30 r20](<citi_proprietary/27_11_2026(defects)_BR30_Citi_Proprietary.md#r20>) · [BR31 r18](<comdata_fleet_fleet/27_11_2026(defects)_BR31_COMDATA_Fleet_Fleet.md#r18>) · [BR32 r20](<sun_oil_proprietary/27_11_2026(defects)_BR32_Sun_Oil_Proprietary.md#r20>) · [BR33 r20](<first_data_loyalty_solutions_loyalty/27_11_2026(defects)_BR33_First_Data_Loyalty_solutions_Loyalty.md#r20>) · [BR34 r20](<eca_telecheck_debit_proprietary/27_11_2026(defects)_BR34_ECA_TeleCheck_Debit_Proprietary.md#r20>) · [BR35 r20](<hsbc_direct_proprietary/27_11_2026(defects)_BR35_HSBC_Direct_Proprietary.md#r20>) · [BR36 r13](<a_toda_hora_banco_popular_debit/27_11_2026(defects)_BR36_A_Toda_Hora_Banco_Popular_Debit.md#r13>) · [BR37 r20](<a_toda_hora_banco_popular_pinless_debit/27_11_2026(defects)_BR37_A_Toda_Hora_Banco_Popular_PINless.md#r20>) · [BR38 r17](<a_toda_hora_banco_popular_ebt/27_11_2026(defects)_BR38_A_Toda_Hora_Banco_Popular_EBT.md#r17>) · [BR39 r20](<car_care_proprietary/27_11_2026(defects)_BR39_Car_Care_Proprietary.md#r20>) · [BR40 r18](<maestro_direct_debit/27_11_2026(defects)_BR40_Maestro_Direct_Debit.md#r18>) · [BR41 r22](<maestro_direct_pinless_debit/27_11_2026(defects)_BR41_Maestro_Direct_PINless.md#r22>) · [BR42 r13](<bank_of_america_paypoint_debit/27_11_2026(defects)_BR42_Bank_of_America_PayPoint_Debit.md#r13>) · [BR43 r20](<bank_of_america_paypoint_pinless_debit/27_11_2026(defects)_BR43_Bank_of_America_PayPoint_PINless.md#r20>) · [BR44 r13](<wells_fargo_paypoint_debit/27_11_2026(defects)_BR44_Wells_Fargo_PayPoint_Debit.md#r13>) · [BR45 r20](<wells_fargo_paypoint_pinless_debit/27_11_2026(defects)_BR45_Wells_Fargo_PayPoint_PINless.md#r20>) · [BR46 r13](<bank_of_america_direct_debit/27_11_2026(defects)_BR46_Bank_of_America_Direct_Debit.md#r13>) · [BR47 r20](<bank_of_america_direct_pinless_debit/27_11_2026(defects)_BR47_Bank_of_America_Direct_PINless.md#r20>) · [BR48 r13](<connectpay_debit/27_11_2026(defects)_BR48_ConnectPay_Debit.md#r13>) · [BR49 r20](<connectpay_pinless_debit/27_11_2026(defects)_BR49_ConnectPay_PINless.md#r20>) · [BR50 r13](<wells_fargo_direct_debit/27_11_2026(defects)_BR50_Wells_Fargo_Direct_Debit.md#r13>) · [BR51 r20](<wells_fargo_direct_pinless_debit/27_11_2026(defects)_BR51_Wells_Fargo_Direct_PINless.md#r20>) · [BR52 r23](<paypoint_stored_value/27_11_2026(defects)_BR52_PayPoint_Stored_Value.md#r23>) · [BR53 r14](<paypoint_check/27_11_2026(defects)_BR53_PayPoint_Check.md#r14>) · [BR54 r17](<interlink_debit/27_11_2026(defects)_BR54_Interlink_Debit.md#r17>) · [BR55 r20](<interlink_pinless_debit/27_11_2026(defects)_BR55_Interlink_PINless.md#r20>) · [BR56 r23](<hrs_stored_value/27_11_2026(defects)_BR56_HRS_Stored_Value.md#r23>) · [BR57 r17](<walmart_mdex_ebt/27_11_2026(defects)_BR57_Walmart_MDEX_EBT.md#r17>) · [BR58 r17](<bank_of_america_deluxe_ebt/27_11_2026(defects)_BR58_Bank_of_America_Deluxe_EBT.md#r17>) · [BR59 r17](<transactive_ebt_texas_ebt/27_11_2026(defects)_BR59_Transactive_EBT_(Texas)_EBT.md#r17>) · [BR60 r23](<the_home_depot_gift_card_stored_value/27_11_2026(defects)_BR60_The_Home_Depot_Gift_Card_Stored_Value.md#r23>) · [BR61 r23](<first_data_standard_gift_card_stored_value/27_11_2026(defects)_BR61_First_Data_Standard_Gift_Card_Stored_Value.md#r23>) · [BR62 r20](<hsbc_paypoint_proprietary/27_11_2026(defects)_BR62_HSBC_PayPoint_Proprietary.md#r20>) · [BR63 r21](<wex_iso_fleet/27_11_2026(defects)_BR63_WEX_ISO_Fleet.md#r21>) · [BR64 r16](<shazam_debit/27_11_2026(defects)_BR64_Shazam_Debit.md#r16>) · [BR65 r20](<shazam_pinless_debit/27_11_2026(defects)_BR65_Shazam_PINless.md#r20>)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**The test case accepts several response codes or leaves the expected code open**

</td>
<td align="left" valign="top">

`C-04`

</td>
<td align="left" valign="top">

65: BR1, BR2, BR3, BR4, BR5, BR6, BR7, BR8, BR9, BR10, BR11, BR12, BR13, BR14, BR15, BR16, BR17, BR18, BR19, BR20, BR21, BR22, BR23, BR24, BR25, BR26, BR27, BR28, BR29, BR30, BR31, BR32, BR33, BR34, BR35, BR36, BR37, BR38, BR39, BR40, BR41, BR42, BR43, BR44, BR45, BR46, BR47, BR48, BR49, BR50, BR51, BR52, BR53, BR54, BR55, BR56, BR57, BR58, BR59, BR60, BR61, BR62, BR63, BR64, BR65

</td>
<td align="left" valign="top">

65

</td>
<td align="left" valign="top">

8,494

</td>
<td align="left" valign="top">

[BR1 r8](<american_express_credit/27_11_2026(defects)_BR01_American_Express_Credit.md#r8>) · [BR2 r9](<visa_credit/27_11_2026(defects)_BR02_Visa_Credit.md#r9>) · [BR3 r12](<mastercard_credit/27_11_2026(defects)_BR03_MasterCard_Credit.md#r12>) · [BR4 r15](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r15>) · [BR5 r9](<discover_network_credit/27_11_2026(defects)_BR05_Discover_Network_Credit.md#r9>) · [BR6 r10](<valero_fleet/27_11_2026(defects)_BR06_Valero_Fleet.md#r10>) · [BR7 r9](<valero_proprietary/27_11_2026(defects)_BR07_Valero_Proprietary.md#r9>) · [BR8 r8](<pulse_debit/27_11_2026(defects)_BR08_PULSE_Debit.md#r8>) · [BR9 r9](<pulse_pinless_debit/27_11_2026(defects)_BR09_PULSE_PINless.md#r9>) · [BR10 r9](<star_debit/27_11_2026(defects)_BR10_STAR_Debit.md#r9>) · [BR11 r9](<star_pinless_debit/27_11_2026(defects)_BR11_STAR_PINless.md#r9>) · [BR12 r7](<certegy_check/27_11_2026(defects)_BR12_Certegy_Check.md#r7>) · [BR13 r10](<eca_telecheck_service_check/27_11_2026(defects)_BR13_ECA_TeleCheck_Service_Check.md#r10>) · [BR14 r10](<moneris_canada_credit/27_11_2026(defects)_BR14_Moneris_(Canada)_Credit.md#r10>) · [BR15 r10](<buypass_fleet/27_11_2026(defects)_BR15_BUYPASS_Fleet.md#r10>) · [BR16 r9](<fleetcor2_fleet/27_11_2026(defects)_BR16_Fleetcor2_Fleet.md#r9>) · [BR17 r11](<incomm_stored_value/27_11_2026(defects)_BR17_InComm_Stored_Value.md#r11>) · [BR18 r12](<safeway_stored_value/27_11_2026(defects)_BR18_Safeway_Stored_Value.md#r12>) · [BR19 r9](<accel_debit/27_11_2026(defects)_BR19_Accel_Debit.md#r9>) · [BR20 r9](<accel_pinless_debit/27_11_2026(defects)_BR20_Accel_PINless.md#r9>) · [BR21 r9](<texaco_proprietary/27_11_2026(defects)_BR21_Texaco_Proprietary.md#r9>) · [BR22 r9](<fleetcor_fleet/27_11_2026(defects)_BR22_FleetCor_Fleet.md#r9>) · [BR23 r12](<netspend_stored_value/27_11_2026(defects)_BR23_NetSpend_Stored_Value.md#r12>) · [BR24 r12](<esi_loyalty_canada_stored_value/27_11_2026(defects)_BR24_ESI_Loyalty_(Canada)_Stored_Value.md#r12>) · [BR25 r12](<everywhere_gift_card_stored_value/27_11_2026(defects)_BR25_Everywhere_Gift_Card_Stored_Value.md#r12>) · [BR26 r8](<nyce_debit/27_11_2026(defects)_BR26_NYCE_Debit.md#r8>) · [BR27 r9](<nyce_pinless_debit/27_11_2026(defects)_BR27_NYCE_PINless.md#r9>) · [BR28 r9](<cardlock_bp_paypoint_fleet/27_11_2026(defects)_BR28_Cardlock_(BP_PayPoint)_Fleet.md#r9>) · [BR29 r9](<acormida_bp_paypoint_fleet/27_11_2026(defects)_BR29_Acormida_(BP_PayPoint)_Fleet.md#r9>) · [BR30 r9](<citi_proprietary/27_11_2026(defects)_BR30_Citi_Proprietary.md#r9>) · [BR31 r8](<comdata_fleet_fleet/27_11_2026(defects)_BR31_COMDATA_Fleet_Fleet.md#r8>) · [BR32 r9](<sun_oil_proprietary/27_11_2026(defects)_BR32_Sun_Oil_Proprietary.md#r9>) · [BR33 r13](<first_data_loyalty_solutions_loyalty/27_11_2026(defects)_BR33_First_Data_Loyalty_solutions_Loyalty.md#r13>) · [BR34 r9](<eca_telecheck_debit_proprietary/27_11_2026(defects)_BR34_ECA_TeleCheck_Debit_Proprietary.md#r9>) · [BR35 r9](<hsbc_direct_proprietary/27_11_2026(defects)_BR35_HSBC_Direct_Proprietary.md#r9>) · [BR36 r7](<a_toda_hora_banco_popular_debit/27_11_2026(defects)_BR36_A_Toda_Hora_Banco_Popular_Debit.md#r7>) · [BR37 r9](<a_toda_hora_banco_popular_pinless_debit/27_11_2026(defects)_BR37_A_Toda_Hora_Banco_Popular_PINless.md#r9>) · [BR38 r8](<a_toda_hora_banco_popular_ebt/27_11_2026(defects)_BR38_A_Toda_Hora_Banco_Popular_EBT.md#r8>) · [BR39 r9](<car_care_proprietary/27_11_2026(defects)_BR39_Car_Care_Proprietary.md#r9>) · [BR40 r8](<maestro_direct_debit/27_11_2026(defects)_BR40_Maestro_Direct_Debit.md#r8>) · [BR41 r11](<maestro_direct_pinless_debit/27_11_2026(defects)_BR41_Maestro_Direct_PINless.md#r11>) · [BR42 r7](<bank_of_america_paypoint_debit/27_11_2026(defects)_BR42_Bank_of_America_PayPoint_Debit.md#r7>) · [BR43 r9](<bank_of_america_paypoint_pinless_debit/27_11_2026(defects)_BR43_Bank_of_America_PayPoint_PINless.md#r9>) · [BR44 r7](<wells_fargo_paypoint_debit/27_11_2026(defects)_BR44_Wells_Fargo_PayPoint_Debit.md#r7>) · [BR45 r9](<wells_fargo_paypoint_pinless_debit/27_11_2026(defects)_BR45_Wells_Fargo_PayPoint_PINless.md#r9>) · [BR46 r7](<bank_of_america_direct_debit/27_11_2026(defects)_BR46_Bank_of_America_Direct_Debit.md#r7>) · [BR47 r9](<bank_of_america_direct_pinless_debit/27_11_2026(defects)_BR47_Bank_of_America_Direct_PINless.md#r9>) · [BR48 r7](<connectpay_debit/27_11_2026(defects)_BR48_ConnectPay_Debit.md#r7>) · [BR49 r9](<connectpay_pinless_debit/27_11_2026(defects)_BR49_ConnectPay_PINless.md#r9>) · [BR50 r7](<wells_fargo_direct_debit/27_11_2026(defects)_BR50_Wells_Fargo_Direct_Debit.md#r7>) · [BR51 r9](<wells_fargo_direct_pinless_debit/27_11_2026(defects)_BR51_Wells_Fargo_Direct_PINless.md#r9>) · [BR52 r12](<paypoint_stored_value/27_11_2026(defects)_BR52_PayPoint_Stored_Value.md#r12>) · [BR53 r8](<paypoint_check/27_11_2026(defects)_BR53_PayPoint_Check.md#r8>) · [BR54 r8](<interlink_debit/27_11_2026(defects)_BR54_Interlink_Debit.md#r8>) · [BR55 r9](<interlink_pinless_debit/27_11_2026(defects)_BR55_Interlink_PINless.md#r9>) · [BR56 r12](<hrs_stored_value/27_11_2026(defects)_BR56_HRS_Stored_Value.md#r12>) · [BR57 r8](<walmart_mdex_ebt/27_11_2026(defects)_BR57_Walmart_MDEX_EBT.md#r8>) · [BR58 r8](<bank_of_america_deluxe_ebt/27_11_2026(defects)_BR58_Bank_of_America_Deluxe_EBT.md#r8>) · [BR59 r8](<transactive_ebt_texas_ebt/27_11_2026(defects)_BR59_Transactive_EBT_(Texas)_EBT.md#r8>) · [BR60 r12](<the_home_depot_gift_card_stored_value/27_11_2026(defects)_BR60_The_Home_Depot_Gift_Card_Stored_Value.md#r12>) · [BR61 r12](<first_data_standard_gift_card_stored_value/27_11_2026(defects)_BR61_First_Data_Standard_Gift_Card_Stored_Value.md#r12>) · [BR62 r9](<hsbc_paypoint_proprietary/27_11_2026(defects)_BR62_HSBC_PayPoint_Proprietary.md#r9>) · [BR63 r10](<wex_iso_fleet/27_11_2026(defects)_BR63_WEX_ISO_Fleet.md#r10>) · [BR64 r8](<shazam_debit/27_11_2026(defects)_BR64_Shazam_Debit.md#r8>) · [BR65 r9](<shazam_pinless_debit/27_11_2026(defects)_BR65_Shazam_PINless.md#r9>)

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**Totals Request device versions are generated placeholders**

</td>
<td align="left" valign="top">

`I-05`

</td>
<td align="left" valign="top">

65: BR1, BR2, BR3, BR4, BR5, BR6, BR7, BR8, BR9, BR10, BR11, BR12, BR13, BR14, BR15, BR16, BR17, BR18, BR19, BR20, BR21, BR22, BR23, BR24, BR25, BR26, BR27, BR28, BR29, BR30, BR31, BR32, BR33, BR34, BR35, BR36, BR37, BR38, BR39, BR40, BR41, BR42, BR43, BR44, BR45, BR46, BR47, BR48, BR49, BR50, BR51, BR52, BR53, BR54, BR55, BR56, BR57, BR58, BR59, BR60, BR61, BR62, BR63, BR64, BR65

</td>
<td align="left" valign="top">

0

</td>
<td align="left" valign="top">

2,783

</td>
<td align="left" valign="top">

[BR1 r20](<american_express_credit/27_11_2026(defects)_BR01_American_Express_Credit.md#r20>) · [BR2 r21](<visa_credit/27_11_2026(defects)_BR02_Visa_Credit.md#r21>) · [BR3 r25](<mastercard_credit/27_11_2026(defects)_BR03_MasterCard_Credit.md#r25>) · [BR4 r28](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r28>) · [BR5 r21](<discover_network_credit/27_11_2026(defects)_BR05_Discover_Network_Credit.md#r21>) · [BR6 r20](<valero_fleet/27_11_2026(defects)_BR06_Valero_Fleet.md#r20>) · [BR7 r18](<valero_proprietary/27_11_2026(defects)_BR07_Valero_Proprietary.md#r18>) · [BR8 r15](<pulse_debit/27_11_2026(defects)_BR08_PULSE_Debit.md#r15>) · [BR9 r19](<pulse_pinless_debit/27_11_2026(defects)_BR09_PULSE_PINless.md#r19>) · [BR10 r18](<star_debit/27_11_2026(defects)_BR10_STAR_Debit.md#r18>) · [BR11 r18](<star_pinless_debit/27_11_2026(defects)_BR11_STAR_PINless.md#r18>) · [BR12 r12](<certegy_check/27_11_2026(defects)_BR12_Certegy_Check.md#r12>) · [BR13 r14](<eca_telecheck_service_check/27_11_2026(defects)_BR13_ECA_TeleCheck_Service_Check.md#r14>) · [BR14 r18](<moneris_canada_credit/27_11_2026(defects)_BR14_Moneris_(Canada)_Credit.md#r18>) · [BR15 r20](<buypass_fleet/27_11_2026(defects)_BR15_BUYPASS_Fleet.md#r20>) · [BR16 r19](<fleetcor2_fleet/27_11_2026(defects)_BR16_Fleetcor2_Fleet.md#r19>) · [BR17 r20](<incomm_stored_value/27_11_2026(defects)_BR17_InComm_Stored_Value.md#r20>) · [BR18 r21](<safeway_stored_value/27_11_2026(defects)_BR18_Safeway_Stored_Value.md#r21>) · [BR19 r18](<accel_debit/27_11_2026(defects)_BR19_Accel_Debit.md#r18>) · [BR20 r18](<accel_pinless_debit/27_11_2026(defects)_BR20_Accel_PINless.md#r18>) · [BR21 r19](<texaco_proprietary/27_11_2026(defects)_BR21_Texaco_Proprietary.md#r19>) · [BR22 r18](<fleetcor_fleet/27_11_2026(defects)_BR22_FleetCor_Fleet.md#r18>) · [BR23 r22](<netspend_stored_value/27_11_2026(defects)_BR23_NetSpend_Stored_Value.md#r22>) · [BR24 r22](<esi_loyalty_canada_stored_value/27_11_2026(defects)_BR24_ESI_Loyalty_(Canada)_Stored_Value.md#r22>) · [BR25 r22](<everywhere_gift_card_stored_value/27_11_2026(defects)_BR25_Everywhere_Gift_Card_Stored_Value.md#r22>) · [BR26 r15](<nyce_debit/27_11_2026(defects)_BR26_NYCE_Debit.md#r15>) · [BR27 r19](<nyce_pinless_debit/27_11_2026(defects)_BR27_NYCE_PINless.md#r19>) · [BR28 r20](<cardlock_bp_paypoint_fleet/27_11_2026(defects)_BR28_Cardlock_(BP_PayPoint)_Fleet.md#r20>) · [BR29 r20](<acormida_bp_paypoint_fleet/27_11_2026(defects)_BR29_Acormida_(BP_PayPoint)_Fleet.md#r20>) · [BR30 r19](<citi_proprietary/27_11_2026(defects)_BR30_Citi_Proprietary.md#r19>) · [BR31 r17](<comdata_fleet_fleet/27_11_2026(defects)_BR31_COMDATA_Fleet_Fleet.md#r17>) · [BR32 r19](<sun_oil_proprietary/27_11_2026(defects)_BR32_Sun_Oil_Proprietary.md#r19>) · [BR33 r18](<first_data_loyalty_solutions_loyalty/27_11_2026(defects)_BR33_First_Data_Loyalty_solutions_Loyalty.md#r18>) · [BR34 r19](<eca_telecheck_debit_proprietary/27_11_2026(defects)_BR34_ECA_TeleCheck_Debit_Proprietary.md#r19>) · [BR35 r19](<hsbc_direct_proprietary/27_11_2026(defects)_BR35_HSBC_Direct_Proprietary.md#r19>) · [BR36 r12](<a_toda_hora_banco_popular_debit/27_11_2026(defects)_BR36_A_Toda_Hora_Banco_Popular_Debit.md#r12>) · [BR37 r19](<a_toda_hora_banco_popular_pinless_debit/27_11_2026(defects)_BR37_A_Toda_Hora_Banco_Popular_PINless.md#r19>) · [BR38 r16](<a_toda_hora_banco_popular_ebt/27_11_2026(defects)_BR38_A_Toda_Hora_Banco_Popular_EBT.md#r16>) · [BR39 r19](<car_care_proprietary/27_11_2026(defects)_BR39_Car_Care_Proprietary.md#r19>) · [BR40 r17](<maestro_direct_debit/27_11_2026(defects)_BR40_Maestro_Direct_Debit.md#r17>) · [BR41 r21](<maestro_direct_pinless_debit/27_11_2026(defects)_BR41_Maestro_Direct_PINless.md#r21>) · [BR42 r12](<bank_of_america_paypoint_debit/27_11_2026(defects)_BR42_Bank_of_America_PayPoint_Debit.md#r12>) · [BR43 r19](<bank_of_america_paypoint_pinless_debit/27_11_2026(defects)_BR43_Bank_of_America_PayPoint_PINless.md#r19>) · [BR44 r12](<wells_fargo_paypoint_debit/27_11_2026(defects)_BR44_Wells_Fargo_PayPoint_Debit.md#r12>) · [BR45 r19](<wells_fargo_paypoint_pinless_debit/27_11_2026(defects)_BR45_Wells_Fargo_PayPoint_PINless.md#r19>) · [BR46 r12](<bank_of_america_direct_debit/27_11_2026(defects)_BR46_Bank_of_America_Direct_Debit.md#r12>) · [BR47 r19](<bank_of_america_direct_pinless_debit/27_11_2026(defects)_BR47_Bank_of_America_Direct_PINless.md#r19>) · [BR48 r12](<connectpay_debit/27_11_2026(defects)_BR48_ConnectPay_Debit.md#r12>) · [BR49 r19](<connectpay_pinless_debit/27_11_2026(defects)_BR49_ConnectPay_PINless.md#r19>) · [BR50 r12](<wells_fargo_direct_debit/27_11_2026(defects)_BR50_Wells_Fargo_Direct_Debit.md#r12>) · [BR51 r19](<wells_fargo_direct_pinless_debit/27_11_2026(defects)_BR51_Wells_Fargo_Direct_PINless.md#r19>) · [BR52 r22](<paypoint_stored_value/27_11_2026(defects)_BR52_PayPoint_Stored_Value.md#r22>) · [BR53 r13](<paypoint_check/27_11_2026(defects)_BR53_PayPoint_Check.md#r13>) · [BR54 r16](<interlink_debit/27_11_2026(defects)_BR54_Interlink_Debit.md#r16>) · [BR55 r19](<interlink_pinless_debit/27_11_2026(defects)_BR55_Interlink_PINless.md#r19>) · [BR56 r22](<hrs_stored_value/27_11_2026(defects)_BR56_HRS_Stored_Value.md#r22>) · [BR57 r16](<walmart_mdex_ebt/27_11_2026(defects)_BR57_Walmart_MDEX_EBT.md#r16>) · [BR58 r16](<bank_of_america_deluxe_ebt/27_11_2026(defects)_BR58_Bank_of_America_Deluxe_EBT.md#r16>) · [BR59 r16](<transactive_ebt_texas_ebt/27_11_2026(defects)_BR59_Transactive_EBT_(Texas)_EBT.md#r16>) · [BR60 r22](<the_home_depot_gift_card_stored_value/27_11_2026(defects)_BR60_The_Home_Depot_Gift_Card_Stored_Value.md#r22>) · [BR61 r22](<first_data_standard_gift_card_stored_value/27_11_2026(defects)_BR61_First_Data_Standard_Gift_Card_Stored_Value.md#r22>) · [BR62 r19](<hsbc_paypoint_proprietary/27_11_2026(defects)_BR62_HSBC_PayPoint_Proprietary.md#r19>) · [BR63 r20](<wex_iso_fleet/27_11_2026(defects)_BR63_WEX_ISO_Fleet.md#r20>) · [BR64 r15](<shazam_debit/27_11_2026(defects)_BR64_Shazam_Debit.md#r15>) · [BR65 r19](<shazam_pinless_debit/27_11_2026(defects)_BR65_Shazam_PINless.md#r19>)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**The Incremental Authorization transaction number is still a client / simulator value**

</td>
<td align="left" valign="top">

-

</td>
<td align="left" valign="top">

62: BR1, BR2, BR3, BR4, BR5, BR6, BR7, BR8, BR9, BR10, BR11, BR14, BR15, BR16, BR17, BR18, BR19, BR20, BR21, BR22, BR23, BR24, BR25, BR26, BR27, BR28, BR29, BR30, BR31, BR32, BR33, BR34, BR35, BR36, BR37, BR38, BR39, BR40, BR41, BR42, BR43, BR44, BR45, BR46, BR47, BR48, BR49, BR50, BR51, BR52, BR54, BR55, BR56, BR57, BR58, BR59, BR60, BR61, BR62, BR63, BR64, BR65

</td>
<td align="left" valign="top">

62

</td>
<td align="left" valign="top">

62

</td>
<td align="left" valign="top">

[BR1 r11](<american_express_credit/27_11_2026(defects)_BR01_American_Express_Credit.md#r11>) · [BR2 r12](<visa_credit/27_11_2026(defects)_BR02_Visa_Credit.md#r12>) · [BR3 r15](<mastercard_credit/27_11_2026(defects)_BR03_MasterCard_Credit.md#r15>) · [BR4 r20](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r20>) · [BR5 r12](<discover_network_credit/27_11_2026(defects)_BR05_Discover_Network_Credit.md#r12>) · [BR6 r14](<valero_fleet/27_11_2026(defects)_BR06_Valero_Fleet.md#r14>) · [BR7 r12](<valero_proprietary/27_11_2026(defects)_BR07_Valero_Proprietary.md#r12>) · [BR8 r9](<pulse_debit/27_11_2026(defects)_BR08_PULSE_Debit.md#r9>) · [BR9 r13](<pulse_pinless_debit/27_11_2026(defects)_BR09_PULSE_PINless.md#r13>) · [BR10 r11](<star_debit/27_11_2026(defects)_BR10_STAR_Debit.md#r11>) · [BR11 r13](<star_pinless_debit/27_11_2026(defects)_BR11_STAR_PINless.md#r13>) · [BR14 r13](<moneris_canada_credit/27_11_2026(defects)_BR14_Moneris_(Canada)_Credit.md#r13>) · [BR15 r14](<buypass_fleet/27_11_2026(defects)_BR15_BUYPASS_Fleet.md#r14>) · [BR16 r13](<fleetcor2_fleet/27_11_2026(defects)_BR16_Fleetcor2_Fleet.md#r13>) · [BR17 r13](<incomm_stored_value/27_11_2026(defects)_BR17_InComm_Stored_Value.md#r13>) · [BR18 r14](<safeway_stored_value/27_11_2026(defects)_BR18_Safeway_Stored_Value.md#r14>) · [BR19 r11](<accel_debit/27_11_2026(defects)_BR19_Accel_Debit.md#r11>) · [BR20 r13](<accel_pinless_debit/27_11_2026(defects)_BR20_Accel_PINless.md#r13>) · [BR21 r12](<texaco_proprietary/27_11_2026(defects)_BR21_Texaco_Proprietary.md#r12>) · [BR22 r13](<fleetcor_fleet/27_11_2026(defects)_BR22_FleetCor_Fleet.md#r13>) · [BR23 r14](<netspend_stored_value/27_11_2026(defects)_BR23_NetSpend_Stored_Value.md#r14>) · [BR24 r14](<esi_loyalty_canada_stored_value/27_11_2026(defects)_BR24_ESI_Loyalty_(Canada)_Stored_Value.md#r14>) · [BR25 r14](<everywhere_gift_card_stored_value/27_11_2026(defects)_BR25_Everywhere_Gift_Card_Stored_Value.md#r14>) · [BR26 r9](<nyce_debit/27_11_2026(defects)_BR26_NYCE_Debit.md#r9>) · [BR27 r13](<nyce_pinless_debit/27_11_2026(defects)_BR27_NYCE_PINless.md#r13>) · [BR28 r13](<cardlock_bp_paypoint_fleet/27_11_2026(defects)_BR28_Cardlock_(BP_PayPoint)_Fleet.md#r13>) · [BR29 r13](<acormida_bp_paypoint_fleet/27_11_2026(defects)_BR29_Acormida_(BP_PayPoint)_Fleet.md#r13>) · [BR30 r12](<citi_proprietary/27_11_2026(defects)_BR30_Citi_Proprietary.md#r12>) · [BR31 r12](<comdata_fleet_fleet/27_11_2026(defects)_BR31_COMDATA_Fleet_Fleet.md#r12>) · [BR32 r12](<sun_oil_proprietary/27_11_2026(defects)_BR32_Sun_Oil_Proprietary.md#r12>) · [BR33 r14](<first_data_loyalty_solutions_loyalty/27_11_2026(defects)_BR33_First_Data_Loyalty_solutions_Loyalty.md#r14>) · [BR34 r12](<eca_telecheck_debit_proprietary/27_11_2026(defects)_BR34_ECA_TeleCheck_Debit_Proprietary.md#r12>) · [BR35 r12](<hsbc_direct_proprietary/27_11_2026(defects)_BR35_HSBC_Direct_Proprietary.md#r12>) · [BR36 r8](<a_toda_hora_banco_popular_debit/27_11_2026(defects)_BR36_A_Toda_Hora_Banco_Popular_Debit.md#r8>) · [BR37 r13](<a_toda_hora_banco_popular_pinless_debit/27_11_2026(defects)_BR37_A_Toda_Hora_Banco_Popular_PINless.md#r13>) · [BR38 r11](<a_toda_hora_banco_popular_ebt/27_11_2026(defects)_BR38_A_Toda_Hora_Banco_Popular_EBT.md#r11>) · [BR39 r12](<car_care_proprietary/27_11_2026(defects)_BR39_Car_Care_Proprietary.md#r12>) · [BR40 r10](<maestro_direct_debit/27_11_2026(defects)_BR40_Maestro_Direct_Debit.md#r10>) · [BR41 r15](<maestro_direct_pinless_debit/27_11_2026(defects)_BR41_Maestro_Direct_PINless.md#r15>) · [BR42 r8](<bank_of_america_paypoint_debit/27_11_2026(defects)_BR42_Bank_of_America_PayPoint_Debit.md#r8>) · [BR43 r13](<bank_of_america_paypoint_pinless_debit/27_11_2026(defects)_BR43_Bank_of_America_PayPoint_PINless.md#r13>) · [BR44 r8](<wells_fargo_paypoint_debit/27_11_2026(defects)_BR44_Wells_Fargo_PayPoint_Debit.md#r8>) · [BR45 r13](<wells_fargo_paypoint_pinless_debit/27_11_2026(defects)_BR45_Wells_Fargo_PayPoint_PINless.md#r13>) · [BR46 r8](<bank_of_america_direct_debit/27_11_2026(defects)_BR46_Bank_of_America_Direct_Debit.md#r8>) · [BR47 r13](<bank_of_america_direct_pinless_debit/27_11_2026(defects)_BR47_Bank_of_America_Direct_PINless.md#r13>) · [BR48 r8](<connectpay_debit/27_11_2026(defects)_BR48_ConnectPay_Debit.md#r8>) · [BR49 r13](<connectpay_pinless_debit/27_11_2026(defects)_BR49_ConnectPay_PINless.md#r13>) · [BR50 r8](<wells_fargo_direct_debit/27_11_2026(defects)_BR50_Wells_Fargo_Direct_Debit.md#r8>) · [BR51 r13](<wells_fargo_direct_pinless_debit/27_11_2026(defects)_BR51_Wells_Fargo_Direct_PINless.md#r13>) · [BR52 r14](<paypoint_stored_value/27_11_2026(defects)_BR52_PayPoint_Stored_Value.md#r14>) · [BR54 r9](<interlink_debit/27_11_2026(defects)_BR54_Interlink_Debit.md#r9>) · [BR55 r13](<interlink_pinless_debit/27_11_2026(defects)_BR55_Interlink_PINless.md#r13>) · [BR56 r14](<hrs_stored_value/27_11_2026(defects)_BR56_HRS_Stored_Value.md#r14>) · [BR57 r11](<walmart_mdex_ebt/27_11_2026(defects)_BR57_Walmart_MDEX_EBT.md#r11>) · [BR58 r11](<bank_of_america_deluxe_ebt/27_11_2026(defects)_BR58_Bank_of_America_Deluxe_EBT.md#r11>) · [BR59 r11](<transactive_ebt_texas_ebt/27_11_2026(defects)_BR59_Transactive_EBT_(Texas)_EBT.md#r11>) · [BR60 r14](<the_home_depot_gift_card_stored_value/27_11_2026(defects)_BR60_The_Home_Depot_Gift_Card_Stored_Value.md#r14>) · [BR61 r14](<first_data_standard_gift_card_stored_value/27_11_2026(defects)_BR61_First_Data_Standard_Gift_Card_Stored_Value.md#r14>) · [BR62 r12](<hsbc_paypoint_proprietary/27_11_2026(defects)_BR62_HSBC_PayPoint_Proprietary.md#r12>) · [BR63 r14](<wex_iso_fleet/27_11_2026(defects)_BR63_WEX_ISO_Fleet.md#r14>) · [BR64 r9](<shazam_debit/27_11_2026(defects)_BR64_Shazam_Debit.md#r9>) · [BR65 r13](<shazam_pinless_debit/27_11_2026(defects)_BR65_Shazam_PINless.md#r13>)

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**ATL105 does not define the sign of a negative totals amount after a return**

</td>
<td align="left" valign="top">

`S-06`

</td>
<td align="left" valign="top">

59: BR1, BR2, BR3, BR4, BR5, BR6, BR7, BR8, BR9, BR10, BR11, BR14, BR15, BR16, BR17, BR18, BR19, BR20, BR21, BR23, BR24, BR25, BR26, BR27, BR28, BR29, BR30, BR32, BR34, BR35, BR36, BR37, BR38, BR39, BR40, BR41, BR42, BR43, BR44, BR45, BR46, BR47, BR48, BR49, BR50, BR51, BR52, BR54, BR55, BR56, BR57, BR58, BR59, BR60, BR61, BR62, BR63, BR64, BR65

</td>
<td align="left" valign="top">

59

</td>
<td align="left" valign="top">

403

</td>
<td align="left" valign="top">

[BR1 r16](<american_express_credit/27_11_2026(defects)_BR01_American_Express_Credit.md#r16>) · [BR2 r17](<visa_credit/27_11_2026(defects)_BR02_Visa_Credit.md#r17>) · [BR3 r20](<mastercard_credit/27_11_2026(defects)_BR03_MasterCard_Credit.md#r20>) · [BR4 r25](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r25>) · [BR5 r17](<discover_network_credit/27_11_2026(defects)_BR05_Discover_Network_Credit.md#r17>) · [BR6 r18](<valero_fleet/27_11_2026(defects)_BR06_Valero_Fleet.md#r18>) · [BR7 r16](<valero_proprietary/27_11_2026(defects)_BR07_Valero_Proprietary.md#r16>) · [BR8 r12](<pulse_debit/27_11_2026(defects)_BR08_PULSE_Debit.md#r12>) · [BR9 r16](<pulse_pinless_debit/27_11_2026(defects)_BR09_PULSE_PINless.md#r16>) · [BR10 r15](<star_debit/27_11_2026(defects)_BR10_STAR_Debit.md#r15>) · [BR11 r15](<star_pinless_debit/27_11_2026(defects)_BR11_STAR_PINless.md#r15>) · [BR14 r16](<moneris_canada_credit/27_11_2026(defects)_BR14_Moneris_(Canada)_Credit.md#r16>) · [BR15 r18](<buypass_fleet/27_11_2026(defects)_BR15_BUYPASS_Fleet.md#r18>) · [BR16 r16](<fleetcor2_fleet/27_11_2026(defects)_BR16_Fleetcor2_Fleet.md#r16>) · [BR17 r17](<incomm_stored_value/27_11_2026(defects)_BR17_InComm_Stored_Value.md#r17>) · [BR18 r18](<safeway_stored_value/27_11_2026(defects)_BR18_Safeway_Stored_Value.md#r18>) · [BR19 r15](<accel_debit/27_11_2026(defects)_BR19_Accel_Debit.md#r15>) · [BR20 r15](<accel_pinless_debit/27_11_2026(defects)_BR20_Accel_PINless.md#r15>) · [BR21 r16](<texaco_proprietary/27_11_2026(defects)_BR21_Texaco_Proprietary.md#r16>) · [BR23 r18](<netspend_stored_value/27_11_2026(defects)_BR23_NetSpend_Stored_Value.md#r18>) · [BR24 r18](<esi_loyalty_canada_stored_value/27_11_2026(defects)_BR24_ESI_Loyalty_(Canada)_Stored_Value.md#r18>) · [BR25 r18](<everywhere_gift_card_stored_value/27_11_2026(defects)_BR25_Everywhere_Gift_Card_Stored_Value.md#r18>) · [BR26 r12](<nyce_debit/27_11_2026(defects)_BR26_NYCE_Debit.md#r12>) · [BR27 r16](<nyce_pinless_debit/27_11_2026(defects)_BR27_NYCE_PINless.md#r16>) · [BR28 r17](<cardlock_bp_paypoint_fleet/27_11_2026(defects)_BR28_Cardlock_(BP_PayPoint)_Fleet.md#r17>) · [BR29 r17](<acormida_bp_paypoint_fleet/27_11_2026(defects)_BR29_Acormida_(BP_PayPoint)_Fleet.md#r17>) · [BR30 r16](<citi_proprietary/27_11_2026(defects)_BR30_Citi_Proprietary.md#r16>) · [BR32 r16](<sun_oil_proprietary/27_11_2026(defects)_BR32_Sun_Oil_Proprietary.md#r16>) · [BR34 r16](<eca_telecheck_debit_proprietary/27_11_2026(defects)_BR34_ECA_TeleCheck_Debit_Proprietary.md#r16>) · [BR35 r16](<hsbc_direct_proprietary/27_11_2026(defects)_BR35_HSBC_Direct_Proprietary.md#r16>) · [BR36 r10](<a_toda_hora_banco_popular_debit/27_11_2026(defects)_BR36_A_Toda_Hora_Banco_Popular_Debit.md#r10>) · [BR37 r16](<a_toda_hora_banco_popular_pinless_debit/27_11_2026(defects)_BR37_A_Toda_Hora_Banco_Popular_PINless.md#r16>) · [BR38 r13](<a_toda_hora_banco_popular_ebt/27_11_2026(defects)_BR38_A_Toda_Hora_Banco_Popular_EBT.md#r13>) · [BR39 r16](<car_care_proprietary/27_11_2026(defects)_BR39_Car_Care_Proprietary.md#r16>) · [BR40 r13](<maestro_direct_debit/27_11_2026(defects)_BR40_Maestro_Direct_Debit.md#r13>) · [BR41 r18](<maestro_direct_pinless_debit/27_11_2026(defects)_BR41_Maestro_Direct_PINless.md#r18>) · [BR42 r10](<bank_of_america_paypoint_debit/27_11_2026(defects)_BR42_Bank_of_America_PayPoint_Debit.md#r10>) · [BR43 r16](<bank_of_america_paypoint_pinless_debit/27_11_2026(defects)_BR43_Bank_of_America_PayPoint_PINless.md#r16>) · [BR44 r10](<wells_fargo_paypoint_debit/27_11_2026(defects)_BR44_Wells_Fargo_PayPoint_Debit.md#r10>) · [BR45 r16](<wells_fargo_paypoint_pinless_debit/27_11_2026(defects)_BR45_Wells_Fargo_PayPoint_PINless.md#r16>) · [BR46 r10](<bank_of_america_direct_debit/27_11_2026(defects)_BR46_Bank_of_America_Direct_Debit.md#r10>) · [BR47 r16](<bank_of_america_direct_pinless_debit/27_11_2026(defects)_BR47_Bank_of_America_Direct_PINless.md#r16>) · [BR48 r10](<connectpay_debit/27_11_2026(defects)_BR48_ConnectPay_Debit.md#r10>) · [BR49 r16](<connectpay_pinless_debit/27_11_2026(defects)_BR49_ConnectPay_PINless.md#r16>) · [BR50 r10](<wells_fargo_direct_debit/27_11_2026(defects)_BR50_Wells_Fargo_Direct_Debit.md#r10>) · [BR51 r16](<wells_fargo_direct_pinless_debit/27_11_2026(defects)_BR51_Wells_Fargo_Direct_PINless.md#r16>) · [BR52 r18](<paypoint_stored_value/27_11_2026(defects)_BR52_PayPoint_Stored_Value.md#r18>) · [BR54 r12](<interlink_debit/27_11_2026(defects)_BR54_Interlink_Debit.md#r12>) · [BR55 r16](<interlink_pinless_debit/27_11_2026(defects)_BR55_Interlink_PINless.md#r16>) · [BR56 r18](<hrs_stored_value/27_11_2026(defects)_BR56_HRS_Stored_Value.md#r18>) · [BR57 r13](<walmart_mdex_ebt/27_11_2026(defects)_BR57_Walmart_MDEX_EBT.md#r13>) · [BR58 r13](<bank_of_america_deluxe_ebt/27_11_2026(defects)_BR58_Bank_of_America_Deluxe_EBT.md#r13>) · [BR59 r13](<transactive_ebt_texas_ebt/27_11_2026(defects)_BR59_Transactive_EBT_(Texas)_EBT.md#r13>) · [BR60 r18](<the_home_depot_gift_card_stored_value/27_11_2026(defects)_BR60_The_Home_Depot_Gift_Card_Stored_Value.md#r18>) · [BR61 r18](<first_data_standard_gift_card_stored_value/27_11_2026(defects)_BR61_First_Data_Standard_Gift_Card_Stored_Value.md#r18>) · [BR62 r16](<hsbc_paypoint_proprietary/27_11_2026(defects)_BR62_HSBC_PayPoint_Proprietary.md#r16>) · [BR63 r17](<wex_iso_fleet/27_11_2026(defects)_BR63_WEX_ISO_Fleet.md#r17>) · [BR64 r12](<shazam_debit/27_11_2026(defects)_BR64_Shazam_Debit.md#r12>) · [BR65 r16](<shazam_pinless_debit/27_11_2026(defects)_BR65_Shazam_PINless.md#r16>)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**Response tables that depend on a request flag cannot be checked from the request alone**

</td>
<td align="left" valign="top">

-

</td>
<td align="left" valign="top">

53: BR1, BR2, BR3, BR4, BR5, BR6, BR7, BR9, BR10, BR11, BR12, BR13, BR15, BR16, BR17, BR18, BR19, BR20, BR21, BR22, BR23, BR24, BR25, BR27, BR28, BR29, BR30, BR31, BR32, BR34, BR35, BR37, BR38, BR39, BR40, BR41, BR43, BR45, BR47, BR49, BR51, BR52, BR53, BR55, BR56, BR57, BR58, BR59, BR60, BR61, BR62, BR63, BR65

</td>
<td align="left" valign="top">

53

</td>
<td align="left" valign="top">

53

</td>
<td align="left" valign="top">

[BR1 r9](<american_express_credit/27_11_2026(defects)_BR01_American_Express_Credit.md#r9>) · [BR2 r10](<visa_credit/27_11_2026(defects)_BR02_Visa_Credit.md#r10>) · [BR3 r13](<mastercard_credit/27_11_2026(defects)_BR03_MasterCard_Credit.md#r13>) · [BR4 r17](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r17>) · [BR5 r11](<discover_network_credit/27_11_2026(defects)_BR05_Discover_Network_Credit.md#r11>) · [BR6 r12](<valero_fleet/27_11_2026(defects)_BR06_Valero_Fleet.md#r12>) · [BR7 r11](<valero_proprietary/27_11_2026(defects)_BR07_Valero_Proprietary.md#r11>) · [BR9 r12](<pulse_pinless_debit/27_11_2026(defects)_BR09_PULSE_PINless.md#r12>) · [BR10 r10](<star_debit/27_11_2026(defects)_BR10_STAR_Debit.md#r10>) · [BR11 r12](<star_pinless_debit/27_11_2026(defects)_BR11_STAR_PINless.md#r12>) · [BR12 r8](<certegy_check/27_11_2026(defects)_BR12_Certegy_Check.md#r8>) · [BR13 r9](<eca_telecheck_service_check/27_11_2026(defects)_BR13_ECA_TeleCheck_Service_Check.md#r9>) · [BR15 r12](<buypass_fleet/27_11_2026(defects)_BR15_BUYPASS_Fleet.md#r12>) · [BR16 r12](<fleetcor2_fleet/27_11_2026(defects)_BR16_Fleetcor2_Fleet.md#r12>) · [BR17 r12](<incomm_stored_value/27_11_2026(defects)_BR17_InComm_Stored_Value.md#r12>) · [BR18 r13](<safeway_stored_value/27_11_2026(defects)_BR18_Safeway_Stored_Value.md#r13>) · [BR19 r10](<accel_debit/27_11_2026(defects)_BR19_Accel_Debit.md#r10>) · [BR20 r12](<accel_pinless_debit/27_11_2026(defects)_BR20_Accel_PINless.md#r12>) · [BR21 r11](<texaco_proprietary/27_11_2026(defects)_BR21_Texaco_Proprietary.md#r11>) · [BR22 r12](<fleetcor_fleet/27_11_2026(defects)_BR22_FleetCor_Fleet.md#r12>) · [BR23 r13](<netspend_stored_value/27_11_2026(defects)_BR23_NetSpend_Stored_Value.md#r13>) · [BR24 r13](<esi_loyalty_canada_stored_value/27_11_2026(defects)_BR24_ESI_Loyalty_(Canada)_Stored_Value.md#r13>) · [BR25 r13](<everywhere_gift_card_stored_value/27_11_2026(defects)_BR25_Everywhere_Gift_Card_Stored_Value.md#r13>) · [BR27 r12](<nyce_pinless_debit/27_11_2026(defects)_BR27_NYCE_PINless.md#r12>) · [BR28 r11](<cardlock_bp_paypoint_fleet/27_11_2026(defects)_BR28_Cardlock_(BP_PayPoint)_Fleet.md#r11>) · [BR29 r11](<acormida_bp_paypoint_fleet/27_11_2026(defects)_BR29_Acormida_(BP_PayPoint)_Fleet.md#r11>) · [BR30 r11](<citi_proprietary/27_11_2026(defects)_BR30_Citi_Proprietary.md#r11>) · [BR31 r11](<comdata_fleet_fleet/27_11_2026(defects)_BR31_COMDATA_Fleet_Fleet.md#r11>) · [BR32 r11](<sun_oil_proprietary/27_11_2026(defects)_BR32_Sun_Oil_Proprietary.md#r11>) · [BR34 r11](<eca_telecheck_debit_proprietary/27_11_2026(defects)_BR34_ECA_TeleCheck_Debit_Proprietary.md#r11>) · [BR35 r11](<hsbc_direct_proprietary/27_11_2026(defects)_BR35_HSBC_Direct_Proprietary.md#r11>) · [BR37 r12](<a_toda_hora_banco_popular_pinless_debit/27_11_2026(defects)_BR37_A_Toda_Hora_Banco_Popular_PINless.md#r12>) · [BR38 r10](<a_toda_hora_banco_popular_ebt/27_11_2026(defects)_BR38_A_Toda_Hora_Banco_Popular_EBT.md#r10>) · [BR39 r11](<car_care_proprietary/27_11_2026(defects)_BR39_Car_Care_Proprietary.md#r11>) · [BR40 r9](<maestro_direct_debit/27_11_2026(defects)_BR40_Maestro_Direct_Debit.md#r9>) · [BR41 r14](<maestro_direct_pinless_debit/27_11_2026(defects)_BR41_Maestro_Direct_PINless.md#r14>) · [BR43 r12](<bank_of_america_paypoint_pinless_debit/27_11_2026(defects)_BR43_Bank_of_America_PayPoint_PINless.md#r12>) · [BR45 r12](<wells_fargo_paypoint_pinless_debit/27_11_2026(defects)_BR45_Wells_Fargo_PayPoint_PINless.md#r12>) · [BR47 r12](<bank_of_america_direct_pinless_debit/27_11_2026(defects)_BR47_Bank_of_America_Direct_PINless.md#r12>) · [BR49 r12](<connectpay_pinless_debit/27_11_2026(defects)_BR49_ConnectPay_PINless.md#r12>) · [BR51 r12](<wells_fargo_direct_pinless_debit/27_11_2026(defects)_BR51_Wells_Fargo_Direct_PINless.md#r12>) · [BR52 r13](<paypoint_stored_value/27_11_2026(defects)_BR52_PayPoint_Stored_Value.md#r13>) · [BR53 r7](<paypoint_check/27_11_2026(defects)_BR53_PayPoint_Check.md#r7>) · [BR55 r12](<interlink_pinless_debit/27_11_2026(defects)_BR55_Interlink_PINless.md#r12>) · [BR56 r13](<hrs_stored_value/27_11_2026(defects)_BR56_HRS_Stored_Value.md#r13>) · [BR57 r10](<walmart_mdex_ebt/27_11_2026(defects)_BR57_Walmart_MDEX_EBT.md#r10>) · [BR58 r10](<bank_of_america_deluxe_ebt/27_11_2026(defects)_BR58_Bank_of_America_Deluxe_EBT.md#r10>) · [BR59 r10](<transactive_ebt_texas_ebt/27_11_2026(defects)_BR59_Transactive_EBT_(Texas)_EBT.md#r10>) · [BR60 r13](<the_home_depot_gift_card_stored_value/27_11_2026(defects)_BR60_The_Home_Depot_Gift_Card_Stored_Value.md#r13>) · [BR61 r13](<first_data_standard_gift_card_stored_value/27_11_2026(defects)_BR61_First_Data_Standard_Gift_Card_Stored_Value.md#r13>) · [BR62 r11](<hsbc_paypoint_proprietary/27_11_2026(defects)_BR62_HSBC_PayPoint_Proprietary.md#r11>) · [BR63 r13](<wex_iso_fleet/27_11_2026(defects)_BR63_WEX_ISO_Fleet.md#r13>) · [BR65 r12](<shazam_pinless_debit/27_11_2026(defects)_BR65_Shazam_PINless.md#r12>)

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**The expiry format for stored credentials (entry mode 10) is not stated in ATL105**

</td>
<td align="left" valign="top">

`S-01`

</td>
<td align="left" valign="top">

51: BR1, BR2, BR3, BR4, BR5, BR6, BR7, BR9, BR10, BR11, BR12, BR15, BR16, BR17, BR18, BR19, BR20, BR21, BR22, BR23, BR24, BR25, BR27, BR28, BR29, BR30, BR31, BR32, BR34, BR35, BR37, BR38, BR39, BR41, BR43, BR45, BR47, BR49, BR51, BR52, BR53, BR55, BR56, BR57, BR58, BR59, BR60, BR61, BR62, BR63, BR65

</td>
<td align="left" valign="top">

51

</td>
<td align="left" valign="top">

2,498

</td>
<td align="left" valign="top">

[BR1 r12](<american_express_credit/27_11_2026(defects)_BR01_American_Express_Credit.md#r12>) · [BR2 r13](<visa_credit/27_11_2026(defects)_BR02_Visa_Credit.md#r13>) · [BR3 r16](<mastercard_credit/27_11_2026(defects)_BR03_MasterCard_Credit.md#r16>) · [BR4 r22](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r22>) · [BR5 r13](<discover_network_credit/27_11_2026(defects)_BR05_Discover_Network_Credit.md#r13>) · [BR6 r16](<valero_fleet/27_11_2026(defects)_BR06_Valero_Fleet.md#r16>) · [BR7 r13](<valero_proprietary/27_11_2026(defects)_BR07_Valero_Proprietary.md#r13>) · [BR9 r15](<pulse_pinless_debit/27_11_2026(defects)_BR09_PULSE_PINless.md#r15>) · [BR10 r12](<star_debit/27_11_2026(defects)_BR10_STAR_Debit.md#r12>) · [BR11 r14](<star_pinless_debit/27_11_2026(defects)_BR11_STAR_PINless.md#r14>) · [BR12 r9](<certegy_check/27_11_2026(defects)_BR12_Certegy_Check.md#r9>) · [BR15 r16](<buypass_fleet/27_11_2026(defects)_BR15_BUYPASS_Fleet.md#r16>) · [BR16 r14](<fleetcor2_fleet/27_11_2026(defects)_BR16_Fleetcor2_Fleet.md#r14>) · [BR17 r14](<incomm_stored_value/27_11_2026(defects)_BR17_InComm_Stored_Value.md#r14>) · [BR18 r15](<safeway_stored_value/27_11_2026(defects)_BR18_Safeway_Stored_Value.md#r15>) · [BR19 r12](<accel_debit/27_11_2026(defects)_BR19_Accel_Debit.md#r12>) · [BR20 r14](<accel_pinless_debit/27_11_2026(defects)_BR20_Accel_PINless.md#r14>) · [BR21 r13](<texaco_proprietary/27_11_2026(defects)_BR21_Texaco_Proprietary.md#r13>) · [BR22 r14](<fleetcor_fleet/27_11_2026(defects)_BR22_FleetCor_Fleet.md#r14>) · [BR23 r15](<netspend_stored_value/27_11_2026(defects)_BR23_NetSpend_Stored_Value.md#r15>) · [BR24 r15](<esi_loyalty_canada_stored_value/27_11_2026(defects)_BR24_ESI_Loyalty_(Canada)_Stored_Value.md#r15>) · [BR25 r15](<everywhere_gift_card_stored_value/27_11_2026(defects)_BR25_Everywhere_Gift_Card_Stored_Value.md#r15>) · [BR27 r15](<nyce_pinless_debit/27_11_2026(defects)_BR27_NYCE_PINless.md#r15>) · [BR28 r15](<cardlock_bp_paypoint_fleet/27_11_2026(defects)_BR28_Cardlock_(BP_PayPoint)_Fleet.md#r15>) · [BR29 r15](<acormida_bp_paypoint_fleet/27_11_2026(defects)_BR29_Acormida_(BP_PayPoint)_Fleet.md#r15>) · [BR30 r13](<citi_proprietary/27_11_2026(defects)_BR30_Citi_Proprietary.md#r13>) · [BR31 r13](<comdata_fleet_fleet/27_11_2026(defects)_BR31_COMDATA_Fleet_Fleet.md#r13>) · [BR32 r13](<sun_oil_proprietary/27_11_2026(defects)_BR32_Sun_Oil_Proprietary.md#r13>) · [BR34 r13](<eca_telecheck_debit_proprietary/27_11_2026(defects)_BR34_ECA_TeleCheck_Debit_Proprietary.md#r13>) · [BR35 r13](<hsbc_direct_proprietary/27_11_2026(defects)_BR35_HSBC_Direct_Proprietary.md#r13>) · [BR37 r15](<a_toda_hora_banco_popular_pinless_debit/27_11_2026(defects)_BR37_A_Toda_Hora_Banco_Popular_PINless.md#r15>) · [BR38 r12](<a_toda_hora_banco_popular_ebt/27_11_2026(defects)_BR38_A_Toda_Hora_Banco_Popular_EBT.md#r12>) · [BR39 r13](<car_care_proprietary/27_11_2026(defects)_BR39_Car_Care_Proprietary.md#r13>) · [BR41 r17](<maestro_direct_pinless_debit/27_11_2026(defects)_BR41_Maestro_Direct_PINless.md#r17>) · [BR43 r15](<bank_of_america_paypoint_pinless_debit/27_11_2026(defects)_BR43_Bank_of_America_PayPoint_PINless.md#r15>) · [BR45 r15](<wells_fargo_paypoint_pinless_debit/27_11_2026(defects)_BR45_Wells_Fargo_PayPoint_PINless.md#r15>) · [BR47 r15](<bank_of_america_direct_pinless_debit/27_11_2026(defects)_BR47_Bank_of_America_Direct_PINless.md#r15>) · [BR49 r15](<connectpay_pinless_debit/27_11_2026(defects)_BR49_ConnectPay_PINless.md#r15>) · [BR51 r15](<wells_fargo_direct_pinless_debit/27_11_2026(defects)_BR51_Wells_Fargo_Direct_PINless.md#r15>) · [BR52 r15](<paypoint_stored_value/27_11_2026(defects)_BR52_PayPoint_Stored_Value.md#r15>) · [BR53 r9](<paypoint_check/27_11_2026(defects)_BR53_PayPoint_Check.md#r9>) · [BR55 r15](<interlink_pinless_debit/27_11_2026(defects)_BR55_Interlink_PINless.md#r15>) · [BR56 r15](<hrs_stored_value/27_11_2026(defects)_BR56_HRS_Stored_Value.md#r15>) · [BR57 r12](<walmart_mdex_ebt/27_11_2026(defects)_BR57_Walmart_MDEX_EBT.md#r12>) · [BR58 r12](<bank_of_america_deluxe_ebt/27_11_2026(defects)_BR58_Bank_of_America_Deluxe_EBT.md#r12>) · [BR59 r12](<transactive_ebt_texas_ebt/27_11_2026(defects)_BR59_Transactive_EBT_(Texas)_EBT.md#r12>) · [BR60 r15](<the_home_depot_gift_card_stored_value/27_11_2026(defects)_BR60_The_Home_Depot_Gift_Card_Stored_Value.md#r15>) · [BR61 r15](<first_data_standard_gift_card_stored_value/27_11_2026(defects)_BR61_First_Data_Standard_Gift_Card_Stored_Value.md#r15>) · [BR62 r13](<hsbc_paypoint_proprietary/27_11_2026(defects)_BR62_HSBC_PayPoint_Proprietary.md#r13>) · [BR63 r15](<wex_iso_fleet/27_11_2026(defects)_BR63_WEX_ISO_Fleet.md#r15>) · [BR65 r15](<shazam_pinless_debit/27_11_2026(defects)_BR65_Shazam_PINless.md#r15>)

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**The AO bucket after an Authorization Only flow is not settled**

</td>
<td align="left" valign="top">

`S-02`

</td>
<td align="left" valign="top">

44: BR1, BR2, BR3, BR4, BR5, BR6, BR7, BR8, BR10, BR14, BR15, BR16, BR17, BR18, BR19, BR21, BR22, BR23, BR24, BR25, BR26, BR28, BR29, BR30, BR31, BR32, BR34, BR35, BR36, BR39, BR40, BR42, BR44, BR46, BR48, BR50, BR52, BR54, BR56, BR60, BR61, BR62, BR63, BR64

</td>
<td align="left" valign="top">

44

</td>
<td align="left" valign="top">

304

</td>
<td align="left" valign="top">

[BR1 r13](<american_express_credit/27_11_2026(defects)_BR01_American_Express_Credit.md#r13>) · [BR2 r14](<visa_credit/27_11_2026(defects)_BR02_Visa_Credit.md#r14>) · [BR3 r17](<mastercard_credit/27_11_2026(defects)_BR03_MasterCard_Credit.md#r17>) · [BR4 r23](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r23>) · [BR5 r14](<discover_network_credit/27_11_2026(defects)_BR05_Discover_Network_Credit.md#r14>) · [BR6 r17](<valero_fleet/27_11_2026(defects)_BR06_Valero_Fleet.md#r17>) · [BR7 r14](<valero_proprietary/27_11_2026(defects)_BR07_Valero_Proprietary.md#r14>) · [BR8 r10](<pulse_debit/27_11_2026(defects)_BR08_PULSE_Debit.md#r10>) · [BR10 r13](<star_debit/27_11_2026(defects)_BR10_STAR_Debit.md#r13>) · [BR14 r14](<moneris_canada_credit/27_11_2026(defects)_BR14_Moneris_(Canada)_Credit.md#r14>) · [BR15 r17](<buypass_fleet/27_11_2026(defects)_BR15_BUYPASS_Fleet.md#r17>) · [BR16 r15](<fleetcor2_fleet/27_11_2026(defects)_BR16_Fleetcor2_Fleet.md#r15>) · [BR17 r15](<incomm_stored_value/27_11_2026(defects)_BR17_InComm_Stored_Value.md#r15>) · [BR18 r16](<safeway_stored_value/27_11_2026(defects)_BR18_Safeway_Stored_Value.md#r16>) · [BR19 r13](<accel_debit/27_11_2026(defects)_BR19_Accel_Debit.md#r13>) · [BR21 r14](<texaco_proprietary/27_11_2026(defects)_BR21_Texaco_Proprietary.md#r14>) · [BR22 r15](<fleetcor_fleet/27_11_2026(defects)_BR22_FleetCor_Fleet.md#r15>) · [BR23 r16](<netspend_stored_value/27_11_2026(defects)_BR23_NetSpend_Stored_Value.md#r16>) · [BR24 r16](<esi_loyalty_canada_stored_value/27_11_2026(defects)_BR24_ESI_Loyalty_(Canada)_Stored_Value.md#r16>) · [BR25 r16](<everywhere_gift_card_stored_value/27_11_2026(defects)_BR25_Everywhere_Gift_Card_Stored_Value.md#r16>) · [BR26 r10](<nyce_debit/27_11_2026(defects)_BR26_NYCE_Debit.md#r10>) · [BR28 r16](<cardlock_bp_paypoint_fleet/27_11_2026(defects)_BR28_Cardlock_(BP_PayPoint)_Fleet.md#r16>) · [BR29 r16](<acormida_bp_paypoint_fleet/27_11_2026(defects)_BR29_Acormida_(BP_PayPoint)_Fleet.md#r16>) · [BR30 r14](<citi_proprietary/27_11_2026(defects)_BR30_Citi_Proprietary.md#r14>) · [BR31 r14](<comdata_fleet_fleet/27_11_2026(defects)_BR31_COMDATA_Fleet_Fleet.md#r14>) · [BR32 r14](<sun_oil_proprietary/27_11_2026(defects)_BR32_Sun_Oil_Proprietary.md#r14>) · [BR34 r14](<eca_telecheck_debit_proprietary/27_11_2026(defects)_BR34_ECA_TeleCheck_Debit_Proprietary.md#r14>) · [BR35 r14](<hsbc_direct_proprietary/27_11_2026(defects)_BR35_HSBC_Direct_Proprietary.md#r14>) · [BR36 r9](<a_toda_hora_banco_popular_debit/27_11_2026(defects)_BR36_A_Toda_Hora_Banco_Popular_Debit.md#r9>) · [BR39 r14](<car_care_proprietary/27_11_2026(defects)_BR39_Car_Care_Proprietary.md#r14>) · [BR40 r11](<maestro_direct_debit/27_11_2026(defects)_BR40_Maestro_Direct_Debit.md#r11>) · [BR42 r9](<bank_of_america_paypoint_debit/27_11_2026(defects)_BR42_Bank_of_America_PayPoint_Debit.md#r9>) · [BR44 r9](<wells_fargo_paypoint_debit/27_11_2026(defects)_BR44_Wells_Fargo_PayPoint_Debit.md#r9>) · [BR46 r9](<bank_of_america_direct_debit/27_11_2026(defects)_BR46_Bank_of_America_Direct_Debit.md#r9>) · [BR48 r9](<connectpay_debit/27_11_2026(defects)_BR48_ConnectPay_Debit.md#r9>) · [BR50 r9](<wells_fargo_direct_debit/27_11_2026(defects)_BR50_Wells_Fargo_Direct_Debit.md#r9>) · [BR52 r16](<paypoint_stored_value/27_11_2026(defects)_BR52_PayPoint_Stored_Value.md#r16>) · [BR54 r10](<interlink_debit/27_11_2026(defects)_BR54_Interlink_Debit.md#r10>) · [BR56 r16](<hrs_stored_value/27_11_2026(defects)_BR56_HRS_Stored_Value.md#r16>) · [BR60 r16](<the_home_depot_gift_card_stored_value/27_11_2026(defects)_BR60_The_Home_Depot_Gift_Card_Stored_Value.md#r16>) · [BR61 r16](<first_data_standard_gift_card_stored_value/27_11_2026(defects)_BR61_First_Data_Standard_Gift_Card_Stored_Value.md#r16>) · [BR62 r14](<hsbc_paypoint_proprietary/27_11_2026(defects)_BR62_HSBC_PayPoint_Proprietary.md#r14>) · [BR63 r16](<wex_iso_fleet/27_11_2026(defects)_BR63_WEX_ISO_Fleet.md#r16>) · [BR64 r10](<shazam_debit/27_11_2026(defects)_BR64_Shazam_Debit.md#r10>)

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**EMV chip data is generated, not captured from a card or simulator**

</td>
<td align="left" valign="top">

`I-04`

</td>
<td align="left" valign="top">

42: BR1, BR2, BR3, BR4, BR5, BR8, BR9, BR10, BR11, BR12, BR13, BR17, BR18, BR19, BR20, BR23, BR24, BR25, BR26, BR27, BR33, BR37, BR38, BR40, BR41, BR43, BR45, BR47, BR49, BR51, BR52, BR53, BR54, BR55, BR56, BR57, BR58, BR59, BR60, BR61, BR64, BR65

</td>
<td align="left" valign="top">

0

</td>
<td align="left" valign="top">

5,445

</td>
<td align="left" valign="top">

[BR1 r19](<american_express_credit/27_11_2026(defects)_BR01_American_Express_Credit.md#r19>) · [BR2 r20](<visa_credit/27_11_2026(defects)_BR02_Visa_Credit.md#r20>) · [BR3 r24](<mastercard_credit/27_11_2026(defects)_BR03_MasterCard_Credit.md#r24>) · [BR4 r27](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r27>) · [BR5 r20](<discover_network_credit/27_11_2026(defects)_BR05_Discover_Network_Credit.md#r20>) · [BR8 r14](<pulse_debit/27_11_2026(defects)_BR08_PULSE_Debit.md#r14>) · [BR9 r18](<pulse_pinless_debit/27_11_2026(defects)_BR09_PULSE_PINless.md#r18>) · [BR10 r17](<star_debit/27_11_2026(defects)_BR10_STAR_Debit.md#r17>) · [BR11 r17](<star_pinless_debit/27_11_2026(defects)_BR11_STAR_PINless.md#r17>) · [BR12 r11](<certegy_check/27_11_2026(defects)_BR12_Certegy_Check.md#r11>) · [BR13 r13](<eca_telecheck_service_check/27_11_2026(defects)_BR13_ECA_TeleCheck_Service_Check.md#r13>) · [BR17 r19](<incomm_stored_value/27_11_2026(defects)_BR17_InComm_Stored_Value.md#r19>) · [BR18 r20](<safeway_stored_value/27_11_2026(defects)_BR18_Safeway_Stored_Value.md#r20>) · [BR19 r17](<accel_debit/27_11_2026(defects)_BR19_Accel_Debit.md#r17>) · [BR20 r17](<accel_pinless_debit/27_11_2026(defects)_BR20_Accel_PINless.md#r17>) · [BR23 r21](<netspend_stored_value/27_11_2026(defects)_BR23_NetSpend_Stored_Value.md#r21>) · [BR24 r21](<esi_loyalty_canada_stored_value/27_11_2026(defects)_BR24_ESI_Loyalty_(Canada)_Stored_Value.md#r21>) · [BR25 r21](<everywhere_gift_card_stored_value/27_11_2026(defects)_BR25_Everywhere_Gift_Card_Stored_Value.md#r21>) · [BR26 r14](<nyce_debit/27_11_2026(defects)_BR26_NYCE_Debit.md#r14>) · [BR27 r18](<nyce_pinless_debit/27_11_2026(defects)_BR27_NYCE_PINless.md#r18>) · [BR33 r17](<first_data_loyalty_solutions_loyalty/27_11_2026(defects)_BR33_First_Data_Loyalty_solutions_Loyalty.md#r17>) · [BR37 r18](<a_toda_hora_banco_popular_pinless_debit/27_11_2026(defects)_BR37_A_Toda_Hora_Banco_Popular_PINless.md#r18>) · [BR38 r15](<a_toda_hora_banco_popular_ebt/27_11_2026(defects)_BR38_A_Toda_Hora_Banco_Popular_EBT.md#r15>) · [BR40 r16](<maestro_direct_debit/27_11_2026(defects)_BR40_Maestro_Direct_Debit.md#r16>) · [BR41 r20](<maestro_direct_pinless_debit/27_11_2026(defects)_BR41_Maestro_Direct_PINless.md#r20>) · [BR43 r18](<bank_of_america_paypoint_pinless_debit/27_11_2026(defects)_BR43_Bank_of_America_PayPoint_PINless.md#r18>) · [BR45 r18](<wells_fargo_paypoint_pinless_debit/27_11_2026(defects)_BR45_Wells_Fargo_PayPoint_PINless.md#r18>) · [BR47 r18](<bank_of_america_direct_pinless_debit/27_11_2026(defects)_BR47_Bank_of_America_Direct_PINless.md#r18>) · [BR49 r18](<connectpay_pinless_debit/27_11_2026(defects)_BR49_ConnectPay_PINless.md#r18>) · [BR51 r18](<wells_fargo_direct_pinless_debit/27_11_2026(defects)_BR51_Wells_Fargo_Direct_PINless.md#r18>) · [BR52 r21](<paypoint_stored_value/27_11_2026(defects)_BR52_PayPoint_Stored_Value.md#r21>) · [BR53 r12](<paypoint_check/27_11_2026(defects)_BR53_PayPoint_Check.md#r12>) · [BR54 r15](<interlink_debit/27_11_2026(defects)_BR54_Interlink_Debit.md#r15>) · [BR55 r18](<interlink_pinless_debit/27_11_2026(defects)_BR55_Interlink_PINless.md#r18>) · [BR56 r21](<hrs_stored_value/27_11_2026(defects)_BR56_HRS_Stored_Value.md#r21>) · [BR57 r15](<walmart_mdex_ebt/27_11_2026(defects)_BR57_Walmart_MDEX_EBT.md#r15>) · [BR58 r15](<bank_of_america_deluxe_ebt/27_11_2026(defects)_BR58_Bank_of_America_Deluxe_EBT.md#r15>) · [BR59 r15](<transactive_ebt_texas_ebt/27_11_2026(defects)_BR59_Transactive_EBT_(Texas)_EBT.md#r15>) · [BR60 r21](<the_home_depot_gift_card_stored_value/27_11_2026(defects)_BR60_The_Home_Depot_Gift_Card_Stored_Value.md#r21>) · [BR61 r21](<first_data_standard_gift_card_stored_value/27_11_2026(defects)_BR61_First_Data_Standard_Gift_Card_Stored_Value.md#r21>) · [BR64 r14](<shazam_debit/27_11_2026(defects)_BR64_Shazam_Debit.md#r14>) · [BR65 r18](<shazam_pinless_debit/27_11_2026(defects)_BR65_Shazam_PINless.md#r18>)

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**The follow-on expiry format is stated only for credit, debit and stored value cards**

</td>
<td align="left" valign="top">

`D-16`

</td>
<td align="left" valign="top">

34: BR4, BR6, BR7, BR9, BR11, BR15, BR16, BR20, BR21, BR22, BR27, BR28, BR29, BR30, BR31, BR32, BR34, BR35, BR37, BR38, BR39, BR41, BR43, BR45, BR47, BR49, BR51, BR55, BR57, BR58, BR59, BR62, BR63, BR65

</td>
<td align="left" valign="top">

34

</td>
<td align="left" valign="top">

2,186

</td>
<td align="left" valign="top">

[BR4 r16](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r16>) · [BR6 r11](<valero_fleet/27_11_2026(defects)_BR06_Valero_Fleet.md#r11>) · [BR7 r10](<valero_proprietary/27_11_2026(defects)_BR07_Valero_Proprietary.md#r10>) · [BR9 r10](<pulse_pinless_debit/27_11_2026(defects)_BR09_PULSE_PINless.md#r10>) · [BR11 r10](<star_pinless_debit/27_11_2026(defects)_BR11_STAR_PINless.md#r10>) · [BR15 r11](<buypass_fleet/27_11_2026(defects)_BR15_BUYPASS_Fleet.md#r11>) · [BR16 r10](<fleetcor2_fleet/27_11_2026(defects)_BR16_Fleetcor2_Fleet.md#r10>) · [BR20 r10](<accel_pinless_debit/27_11_2026(defects)_BR20_Accel_PINless.md#r10>) · [BR21 r10](<texaco_proprietary/27_11_2026(defects)_BR21_Texaco_Proprietary.md#r10>) · [BR22 r10](<fleetcor_fleet/27_11_2026(defects)_BR22_FleetCor_Fleet.md#r10>) · [BR27 r10](<nyce_pinless_debit/27_11_2026(defects)_BR27_NYCE_PINless.md#r10>) · [BR28 r10](<cardlock_bp_paypoint_fleet/27_11_2026(defects)_BR28_Cardlock_(BP_PayPoint)_Fleet.md#r10>) · [BR29 r10](<acormida_bp_paypoint_fleet/27_11_2026(defects)_BR29_Acormida_(BP_PayPoint)_Fleet.md#r10>) · [BR30 r10](<citi_proprietary/27_11_2026(defects)_BR30_Citi_Proprietary.md#r10>) · [BR31 r9](<comdata_fleet_fleet/27_11_2026(defects)_BR31_COMDATA_Fleet_Fleet.md#r9>) · [BR32 r10](<sun_oil_proprietary/27_11_2026(defects)_BR32_Sun_Oil_Proprietary.md#r10>) · [BR34 r10](<eca_telecheck_debit_proprietary/27_11_2026(defects)_BR34_ECA_TeleCheck_Debit_Proprietary.md#r10>) · [BR35 r10](<hsbc_direct_proprietary/27_11_2026(defects)_BR35_HSBC_Direct_Proprietary.md#r10>) · [BR37 r10](<a_toda_hora_banco_popular_pinless_debit/27_11_2026(defects)_BR37_A_Toda_Hora_Banco_Popular_PINless.md#r10>) · [BR38 r9](<a_toda_hora_banco_popular_ebt/27_11_2026(defects)_BR38_A_Toda_Hora_Banco_Popular_EBT.md#r9>) · [BR39 r10](<car_care_proprietary/27_11_2026(defects)_BR39_Car_Care_Proprietary.md#r10>) · [BR41 r12](<maestro_direct_pinless_debit/27_11_2026(defects)_BR41_Maestro_Direct_PINless.md#r12>) · [BR43 r10](<bank_of_america_paypoint_pinless_debit/27_11_2026(defects)_BR43_Bank_of_America_PayPoint_PINless.md#r10>) · [BR45 r10](<wells_fargo_paypoint_pinless_debit/27_11_2026(defects)_BR45_Wells_Fargo_PayPoint_PINless.md#r10>) · [BR47 r10](<bank_of_america_direct_pinless_debit/27_11_2026(defects)_BR47_Bank_of_America_Direct_PINless.md#r10>) · [BR49 r10](<connectpay_pinless_debit/27_11_2026(defects)_BR49_ConnectPay_PINless.md#r10>) · [BR51 r10](<wells_fargo_direct_pinless_debit/27_11_2026(defects)_BR51_Wells_Fargo_Direct_PINless.md#r10>) · [BR55 r10](<interlink_pinless_debit/27_11_2026(defects)_BR55_Interlink_PINless.md#r10>) · [BR57 r9](<walmart_mdex_ebt/27_11_2026(defects)_BR57_Walmart_MDEX_EBT.md#r9>) · [BR58 r9](<bank_of_america_deluxe_ebt/27_11_2026(defects)_BR58_Bank_of_America_Deluxe_EBT.md#r9>) · [BR59 r9](<transactive_ebt_texas_ebt/27_11_2026(defects)_BR59_Transactive_EBT_(Texas)_EBT.md#r9>) · [BR62 r10](<hsbc_paypoint_proprietary/27_11_2026(defects)_BR62_HSBC_PayPoint_Proprietary.md#r10>) · [BR63 r11](<wex_iso_fleet/27_11_2026(defects)_BR63_WEX_ISO_Fleet.md#r11>) · [BR65 r10](<shazam_pinless_debit/27_11_2026(defects)_BR65_Shazam_PINless.md#r10>)

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**The requests use another brand's card type**

</td>
<td align="left" valign="top">

`C-05`

</td>
<td align="left" valign="top">

22: BR13, BR16, BR21, BR22, BR23, BR24, BR25, BR28, BR29, BR30, BR31, BR32, BR34, BR35, BR39, BR52, BR53, BR56, BR60, BR61, BR62, BR63

</td>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

[BR13 r11](<eca_telecheck_service_check/27_11_2026(defects)_BR13_ECA_TeleCheck_Service_Check.md#r11>) · [BR16 r17](<fleetcor2_fleet/27_11_2026(defects)_BR16_Fleetcor2_Fleet.md#r17>) · [BR21 r17](<texaco_proprietary/27_11_2026(defects)_BR21_Texaco_Proprietary.md#r17>) · [BR22 r16](<fleetcor_fleet/27_11_2026(defects)_BR22_FleetCor_Fleet.md#r16>) · [BR23 r19](<netspend_stored_value/27_11_2026(defects)_BR23_NetSpend_Stored_Value.md#r19>) · [BR24 r19](<esi_loyalty_canada_stored_value/27_11_2026(defects)_BR24_ESI_Loyalty_(Canada)_Stored_Value.md#r19>) · [BR25 r19](<everywhere_gift_card_stored_value/27_11_2026(defects)_BR25_Everywhere_Gift_Card_Stored_Value.md#r19>) · [BR28 r18](<cardlock_bp_paypoint_fleet/27_11_2026(defects)_BR28_Cardlock_(BP_PayPoint)_Fleet.md#r18>) · [BR29 r18](<acormida_bp_paypoint_fleet/27_11_2026(defects)_BR29_Acormida_(BP_PayPoint)_Fleet.md#r18>) · [BR30 r17](<citi_proprietary/27_11_2026(defects)_BR30_Citi_Proprietary.md#r17>) · [BR31 r15](<comdata_fleet_fleet/27_11_2026(defects)_BR31_COMDATA_Fleet_Fleet.md#r15>) · [BR32 r17](<sun_oil_proprietary/27_11_2026(defects)_BR32_Sun_Oil_Proprietary.md#r17>) · [BR34 r17](<eca_telecheck_debit_proprietary/27_11_2026(defects)_BR34_ECA_TeleCheck_Debit_Proprietary.md#r17>) · [BR35 r17](<hsbc_direct_proprietary/27_11_2026(defects)_BR35_HSBC_Direct_Proprietary.md#r17>) · [BR39 r17](<car_care_proprietary/27_11_2026(defects)_BR39_Car_Care_Proprietary.md#r17>) · [BR52 r19](<paypoint_stored_value/27_11_2026(defects)_BR52_PayPoint_Stored_Value.md#r19>) · [BR53 r10](<paypoint_check/27_11_2026(defects)_BR53_PayPoint_Check.md#r10>) · [BR56 r19](<hrs_stored_value/27_11_2026(defects)_BR56_HRS_Stored_Value.md#r19>) · [BR60 r19](<the_home_depot_gift_card_stored_value/27_11_2026(defects)_BR60_The_Home_Depot_Gift_Card_Stored_Value.md#r19>) · [BR61 r19](<first_data_standard_gift_card_stored_value/27_11_2026(defects)_BR61_First_Data_Standard_Gift_Card_Stored_Value.md#r19>) · [BR62 r17](<hsbc_paypoint_proprietary/27_11_2026(defects)_BR62_HSBC_PayPoint_Proprietary.md#r17>) · [BR63 r18](<wex_iso_fleet/27_11_2026(defects)_BR63_WEX_ISO_Fleet.md#r18>)

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Chip data on an EMV completion: the requirement is to be confirmed**

</td>
<td align="left" valign="top">

`S-05`

</td>
<td align="left" valign="top">

21: BR1, BR2, BR3, BR4, BR5, BR8, BR10, BR17, BR18, BR19, BR23, BR24, BR25, BR26, BR40, BR52, BR54, BR56, BR60, BR61, BR64

</td>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

528

</td>
<td align="left" valign="top">

[BR1 r15](<american_express_credit/27_11_2026(defects)_BR01_American_Express_Credit.md#r15>) · [BR2 r16](<visa_credit/27_11_2026(defects)_BR02_Visa_Credit.md#r16>) · [BR3 r19](<mastercard_credit/27_11_2026(defects)_BR03_MasterCard_Credit.md#r19>) · [BR4 r24](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r24>) · [BR5 r16](<discover_network_credit/27_11_2026(defects)_BR05_Discover_Network_Credit.md#r16>) · [BR8 r11](<pulse_debit/27_11_2026(defects)_BR08_PULSE_Debit.md#r11>) · [BR10 r14](<star_debit/27_11_2026(defects)_BR10_STAR_Debit.md#r14>) · [BR17 r16](<incomm_stored_value/27_11_2026(defects)_BR17_InComm_Stored_Value.md#r16>) · [BR18 r17](<safeway_stored_value/27_11_2026(defects)_BR18_Safeway_Stored_Value.md#r17>) · [BR19 r14](<accel_debit/27_11_2026(defects)_BR19_Accel_Debit.md#r14>) · [BR23 r17](<netspend_stored_value/27_11_2026(defects)_BR23_NetSpend_Stored_Value.md#r17>) · [BR24 r17](<esi_loyalty_canada_stored_value/27_11_2026(defects)_BR24_ESI_Loyalty_(Canada)_Stored_Value.md#r17>) · [BR25 r17](<everywhere_gift_card_stored_value/27_11_2026(defects)_BR25_Everywhere_Gift_Card_Stored_Value.md#r17>) · [BR26 r11](<nyce_debit/27_11_2026(defects)_BR26_NYCE_Debit.md#r11>) · [BR40 r12](<maestro_direct_debit/27_11_2026(defects)_BR40_Maestro_Direct_Debit.md#r12>) · [BR52 r17](<paypoint_stored_value/27_11_2026(defects)_BR52_PayPoint_Stored_Value.md#r17>) · [BR54 r11](<interlink_debit/27_11_2026(defects)_BR54_Interlink_Debit.md#r11>) · [BR56 r17](<hrs_stored_value/27_11_2026(defects)_BR56_HRS_Stored_Value.md#r17>) · [BR60 r17](<the_home_depot_gift_card_stored_value/27_11_2026(defects)_BR60_The_Home_Depot_Gift_Card_Stored_Value.md#r17>) · [BR61 r17](<first_data_standard_gift_card_stored_value/27_11_2026(defects)_BR61_First_Data_Standard_Gift_Card_Stored_Value.md#r17>) · [BR64 r11](<shazam_debit/27_11_2026(defects)_BR64_Shazam_Debit.md#r11>)

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Chip-read requests carry only a 4-digit expiry, and the compendium does not define chip card data**

</td>
<td align="left" valign="top">

`D-13`

</td>
<td align="left" valign="top">

18: BR1, BR2, BR3, BR4, BR5, BR9, BR11, BR20, BR27, BR37, BR41, BR43, BR45, BR47, BR49, BR51, BR55, BR65

</td>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

735

</td>
<td align="left" valign="top">

[BR1 r10](<american_express_credit/27_11_2026(defects)_BR01_American_Express_Credit.md#r10>) · [BR2 r11](<visa_credit/27_11_2026(defects)_BR02_Visa_Credit.md#r11>) · [BR3 r14](<mastercard_credit/27_11_2026(defects)_BR03_MasterCard_Credit.md#r14>) · [BR4 r19](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r19>) · [BR5 r10](<discover_network_credit/27_11_2026(defects)_BR05_Discover_Network_Credit.md#r10>) · [BR9 r11](<pulse_pinless_debit/27_11_2026(defects)_BR09_PULSE_PINless.md#r11>) · [BR11 r11](<star_pinless_debit/27_11_2026(defects)_BR11_STAR_PINless.md#r11>) · [BR20 r11](<accel_pinless_debit/27_11_2026(defects)_BR20_Accel_PINless.md#r11>) · [BR27 r11](<nyce_pinless_debit/27_11_2026(defects)_BR27_NYCE_PINless.md#r11>) · [BR37 r11](<a_toda_hora_banco_popular_pinless_debit/27_11_2026(defects)_BR37_A_Toda_Hora_Banco_Popular_PINless.md#r11>) · [BR41 r13](<maestro_direct_pinless_debit/27_11_2026(defects)_BR41_Maestro_Direct_PINless.md#r13>) · [BR43 r11](<bank_of_america_paypoint_pinless_debit/27_11_2026(defects)_BR43_Bank_of_America_PayPoint_PINless.md#r11>) · [BR45 r11](<wells_fargo_paypoint_pinless_debit/27_11_2026(defects)_BR45_Wells_Fargo_PayPoint_PINless.md#r11>) · [BR47 r11](<bank_of_america_direct_pinless_debit/27_11_2026(defects)_BR47_Bank_of_America_Direct_PINless.md#r11>) · [BR49 r11](<connectpay_pinless_debit/27_11_2026(defects)_BR49_ConnectPay_PINless.md#r11>) · [BR51 r11](<wells_fargo_direct_pinless_debit/27_11_2026(defects)_BR51_Wells_Fargo_Direct_PINless.md#r11>) · [BR55 r11](<interlink_pinless_debit/27_11_2026(defects)_BR55_Interlink_PINless.md#r11>) · [BR65 r11](<shazam_pinless_debit/27_11_2026(defects)_BR65_Shazam_PINless.md#r11>)

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**A non-fuel product is sent without a measurement-code table, and the rule does not say it is required here**

</td>
<td align="left" valign="top">

-

</td>
<td align="left" valign="top">

16: BR4, BR6, BR9, BR15, BR27, BR28, BR29, BR37, BR41, BR43, BR45, BR47, BR49, BR51, BR55, BR65

</td>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

[BR4 r21](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r21>) · [BR6 r15](<valero_fleet/27_11_2026(defects)_BR06_Valero_Fleet.md#r15>) · [BR9 r14](<pulse_pinless_debit/27_11_2026(defects)_BR09_PULSE_PINless.md#r14>) · [BR15 r15](<buypass_fleet/27_11_2026(defects)_BR15_BUYPASS_Fleet.md#r15>) · [BR27 r14](<nyce_pinless_debit/27_11_2026(defects)_BR27_NYCE_PINless.md#r14>) · [BR28 r14](<cardlock_bp_paypoint_fleet/27_11_2026(defects)_BR28_Cardlock_(BP_PayPoint)_Fleet.md#r14>) · [BR29 r14](<acormida_bp_paypoint_fleet/27_11_2026(defects)_BR29_Acormida_(BP_PayPoint)_Fleet.md#r14>) · [BR37 r14](<a_toda_hora_banco_popular_pinless_debit/27_11_2026(defects)_BR37_A_Toda_Hora_Banco_Popular_PINless.md#r14>) · [BR41 r16](<maestro_direct_pinless_debit/27_11_2026(defects)_BR41_Maestro_Direct_PINless.md#r16>) · [BR43 r14](<bank_of_america_paypoint_pinless_debit/27_11_2026(defects)_BR43_Bank_of_America_PayPoint_PINless.md#r14>) · [BR45 r14](<wells_fargo_paypoint_pinless_debit/27_11_2026(defects)_BR45_Wells_Fargo_PayPoint_PINless.md#r14>) · [BR47 r14](<bank_of_america_direct_pinless_debit/27_11_2026(defects)_BR47_Bank_of_America_Direct_PINless.md#r14>) · [BR49 r14](<connectpay_pinless_debit/27_11_2026(defects)_BR49_ConnectPay_PINless.md#r14>) · [BR51 r14](<wells_fargo_direct_pinless_debit/27_11_2026(defects)_BR51_Wells_Fargo_Direct_PINless.md#r14>) · [BR55 r14](<interlink_pinless_debit/27_11_2026(defects)_BR55_Interlink_PINless.md#r14>) · [BR65 r14](<shazam_pinless_debit/27_11_2026(defects)_BR65_Shazam_PINless.md#r14>)

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**The Mail/Phone completion transaction type needs BUYPASS confirmation**

</td>
<td align="left" valign="top">

`S-05`

</td>
<td align="left" valign="top">

13: BR1, BR2, BR3, BR5, BR7, BR14, BR21, BR30, BR32, BR34, BR35, BR39, BR62

</td>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

125

</td>
<td align="left" valign="top">

[BR1 r14](<american_express_credit/27_11_2026(defects)_BR01_American_Express_Credit.md#r14>) · [BR2 r15](<visa_credit/27_11_2026(defects)_BR02_Visa_Credit.md#r15>) · [BR3 r18](<mastercard_credit/27_11_2026(defects)_BR03_MasterCard_Credit.md#r18>) · [BR5 r15](<discover_network_credit/27_11_2026(defects)_BR05_Discover_Network_Credit.md#r15>) · [BR7 r15](<valero_proprietary/27_11_2026(defects)_BR07_Valero_Proprietary.md#r15>) · [BR14 r15](<moneris_canada_credit/27_11_2026(defects)_BR14_Moneris_(Canada)_Credit.md#r15>) · [BR21 r15](<texaco_proprietary/27_11_2026(defects)_BR21_Texaco_Proprietary.md#r15>) · [BR30 r15](<citi_proprietary/27_11_2026(defects)_BR30_Citi_Proprietary.md#r15>) · [BR32 r15](<sun_oil_proprietary/27_11_2026(defects)_BR32_Sun_Oil_Proprietary.md#r15>) · [BR34 r15](<eca_telecheck_debit_proprietary/27_11_2026(defects)_BR34_ECA_TeleCheck_Debit_Proprietary.md#r15>) · [BR35 r15](<hsbc_direct_proprietary/27_11_2026(defects)_BR35_HSBC_Direct_Proprietary.md#r15>) · [BR39 r15](<car_care_proprietary/27_11_2026(defects)_BR39_Car_Care_Proprietary.md#r15>) · [BR62 r15](<hsbc_paypoint_proprietary/27_11_2026(defects)_BR62_HSBC_PayPoint_Proprietary.md#r15>)

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Fleet transaction support is defined outside ATL105**

</td>
<td align="left" valign="top">

`C-02`

</td>
<td align="left" valign="top">

9: BR4, BR6, BR15, BR16, BR22, BR28, BR29, BR31, BR63

</td>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

[BR4 r18](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r18>) · [BR6 r13](<valero_fleet/27_11_2026(defects)_BR06_Valero_Fleet.md#r13>) · [BR15 r13](<buypass_fleet/27_11_2026(defects)_BR15_BUYPASS_Fleet.md#r13>) · [BR16 r11](<fleetcor2_fleet/27_11_2026(defects)_BR16_Fleetcor2_Fleet.md#r11>) · [BR22 r11](<fleetcor_fleet/27_11_2026(defects)_BR22_FleetCor_Fleet.md#r11>) · [BR28 r12](<cardlock_bp_paypoint_fleet/27_11_2026(defects)_BR28_Cardlock_(BP_PayPoint)_Fleet.md#r12>) · [BR29 r12](<acormida_bp_paypoint_fleet/27_11_2026(defects)_BR29_Acormida_(BP_PayPoint)_Fleet.md#r12>) · [BR31 r10](<comdata_fleet_fleet/27_11_2026(defects)_BR31_COMDATA_Fleet_Fleet.md#r10>) · [BR63 r12](<wex_iso_fleet/27_11_2026(defects)_BR63_WEX_ISO_Fleet.md#r12>)

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**A partial approval needs a client test card with a balance below the amount**

</td>
<td align="left" valign="top">

`S-05`

</td>
<td align="left" valign="top">

5: BR1, BR2, BR3, BR5, BR14

</td>
<td align="left" valign="top">

1

</td>
<td align="left" valign="top">

194

</td>
<td align="left" valign="top">

[BR1 r17](<american_express_credit/27_11_2026(defects)_BR01_American_Express_Credit.md#r17>) · [BR2 r18](<visa_credit/27_11_2026(defects)_BR02_Visa_Credit.md#r18>) · [BR3 r22](<mastercard_credit/27_11_2026(defects)_BR03_MasterCard_Credit.md#r22>) · [BR5 r18](<discover_network_credit/27_11_2026(defects)_BR05_Discover_Network_Credit.md#r18>) · [BR14 r12](<moneris_canada_credit/27_11_2026(defects)_BR14_Moneris_(Canada)_Credit.md#r12>)

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**A magnetic-stripe negative test uses the partial-track entry mode**

</td>
<td align="left" valign="top">

`D-09`

</td>
<td align="left" valign="top">

2: BR3, BR14

</td>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

[BR3 r21](<mastercard_credit/27_11_2026(defects)_BR03_MasterCard_Credit.md#r21>) · [BR14 r11](<moneris_canada_credit/27_11_2026(defects)_BR14_Moneris_(Canada)_Credit.md#r11>)

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**A chip-read balance inquiry sends no card data in a negative test**

</td>
<td align="left" valign="top">

`D-09`

</td>
<td align="left" valign="top">

2: BR40, BR54

</td>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

[BR40 r14](<maestro_direct_debit/27_11_2026(defects)_BR40_Maestro_Direct_Debit.md#r14>) · [BR54 r13](<interlink_debit/27_11_2026(defects)_BR54_Interlink_Debit.md#r13>)

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**The Loyalty segment length depends on an unclear Field Separator rule**

</td>
<td align="left" valign="top">

`S-03`

</td>
<td align="left" valign="top">

1: BR33

</td>
<td align="left" valign="top">

1

</td>
<td align="left" valign="top">

147

</td>
<td align="left" valign="top">

[BR33 r15](<first_data_loyalty_solutions_loyalty/27_11_2026(defects)_BR33_First_Data_Loyalty_solutions_Loyalty.md#r15>)

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Network token data (Segment 153) is synthesized, and its indicator and length need confirmation**

</td>
<td align="left" valign="top">

`I-06`

</td>
<td align="left" valign="top">

1: BR33

</td>
<td align="left" valign="top">

0

</td>
<td align="left" valign="top">

106

</td>
<td align="left" valign="top">

[BR33 r19](<first_data_loyalty_solutions_loyalty/27_11_2026(defects)_BR33_First_Data_Loyalty_solutions_Loyalty.md#r19>)

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Claimed table not in the test data yet - the test case lists it as client data to supply**

</td>
<td align="left" valign="top">

`I-10`

</td>
<td align="left" valign="top">

1: BR5

</td>
<td align="left" valign="top">

0

</td>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

[BR5 r22](<discover_network_credit/27_11_2026(defects)_BR05_Discover_Network_Credit.md#r22>)

</td>
</tr>
</tbody>
</table>

## 5. Validator (framework) defects (no test-data change)

The AI review rejected the reviewed example; the other findings of the same rule were not reviewed one by one.

<table>
<thead>
<tr>
<th align="left" valign="top">#</th>
<th align="left" valign="top">Validator finding</th>
<th align="left" valign="top">Id</th>
<th align="left" valign="top">BRs</th>
<th align="left" valign="top">Reviewed TCs</th>
<th align="left" valign="top">TCs in the rows</th>
<th align="left" valign="top">Rows</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

1

</td>
<td align="left" valign="top">

**The 'different terminal' is an environment value, not a test-data defect**

</td>
<td align="left" valign="top">

`C-07`

</td>
<td align="left" valign="top">

65: BR1, BR2, BR3, BR4, BR5, BR6, BR7, BR8, BR9, BR10, BR11, BR12, BR13, BR14, BR15, BR16, BR17, BR18, BR19, BR20, BR21, BR22, BR23, BR24, BR25, BR26, BR27, BR28, BR29, BR30, BR31, BR32, BR33, BR34, BR35, BR36, BR37, BR38, BR39, BR40, BR41, BR42, BR43, BR44, BR45, BR46, BR47, BR48, BR49, BR50, BR51, BR52, BR53, BR54, BR55, BR56, BR57, BR58, BR59, BR60, BR61, BR62, BR63, BR64, BR65

</td>
<td align="left" valign="top">

65

</td>
<td align="left" valign="top">

1,624

</td>
<td align="left" valign="top">

[BR1 r27](<american_express_credit/27_11_2026(defects)_BR01_American_Express_Credit.md#r27>) · [BR2 r28](<visa_credit/27_11_2026(defects)_BR02_Visa_Credit.md#r28>) · [BR3 r29](<mastercard_credit/27_11_2026(defects)_BR03_MasterCard_Credit.md#r29>) · [BR4 r34](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r34>) · [BR5 r29](<discover_network_credit/27_11_2026(defects)_BR05_Discover_Network_Credit.md#r29>) · [BR6 r27](<valero_fleet/27_11_2026(defects)_BR06_Valero_Fleet.md#r27>) · [BR7 r25](<valero_proprietary/27_11_2026(defects)_BR07_Valero_Proprietary.md#r25>) · [BR8 r21](<pulse_debit/27_11_2026(defects)_BR08_PULSE_Debit.md#r21>) · [BR9 r24](<pulse_pinless_debit/27_11_2026(defects)_BR09_PULSE_PINless.md#r24>) · [BR10 r25](<star_debit/27_11_2026(defects)_BR10_STAR_Debit.md#r25>) · [BR11 r23](<star_pinless_debit/27_11_2026(defects)_BR11_STAR_PINless.md#r23>) · [BR12 r20](<certegy_check/27_11_2026(defects)_BR12_Certegy_Check.md#r20>) · [BR13 r23](<eca_telecheck_service_check/27_11_2026(defects)_BR13_ECA_TeleCheck_Service_Check.md#r23>) · [BR14 r23](<moneris_canada_credit/27_11_2026(defects)_BR14_Moneris_(Canada)_Credit.md#r23>) · [BR15 r27](<buypass_fleet/27_11_2026(defects)_BR15_BUYPASS_Fleet.md#r27>) · [BR16 r26](<fleetcor2_fleet/27_11_2026(defects)_BR16_Fleetcor2_Fleet.md#r26>) · [BR17 r27](<incomm_stored_value/27_11_2026(defects)_BR17_InComm_Stored_Value.md#r27>) · [BR18 r28](<safeway_stored_value/27_11_2026(defects)_BR18_Safeway_Stored_Value.md#r28>) · [BR19 r25](<accel_debit/27_11_2026(defects)_BR19_Accel_Debit.md#r25>) · [BR20 r23](<accel_pinless_debit/27_11_2026(defects)_BR20_Accel_PINless.md#r23>) · [BR21 r26](<texaco_proprietary/27_11_2026(defects)_BR21_Texaco_Proprietary.md#r26>) · [BR22 r25](<fleetcor_fleet/27_11_2026(defects)_BR22_FleetCor_Fleet.md#r25>) · [BR23 r29](<netspend_stored_value/27_11_2026(defects)_BR23_NetSpend_Stored_Value.md#r29>) · [BR24 r29](<esi_loyalty_canada_stored_value/27_11_2026(defects)_BR24_ESI_Loyalty_(Canada)_Stored_Value.md#r29>) · [BR25 r29](<everywhere_gift_card_stored_value/27_11_2026(defects)_BR25_Everywhere_Gift_Card_Stored_Value.md#r29>) · [BR26 r21](<nyce_debit/27_11_2026(defects)_BR26_NYCE_Debit.md#r21>) · [BR27 r24](<nyce_pinless_debit/27_11_2026(defects)_BR27_NYCE_PINless.md#r24>) · [BR28 r27](<cardlock_bp_paypoint_fleet/27_11_2026(defects)_BR28_Cardlock_(BP_PayPoint)_Fleet.md#r27>) · [BR29 r27](<acormida_bp_paypoint_fleet/27_11_2026(defects)_BR29_Acormida_(BP_PayPoint)_Fleet.md#r27>) · [BR30 r26](<citi_proprietary/27_11_2026(defects)_BR30_Citi_Proprietary.md#r26>) · [BR31 r24](<comdata_fleet_fleet/27_11_2026(defects)_BR31_COMDATA_Fleet_Fleet.md#r24>) · [BR32 r26](<sun_oil_proprietary/27_11_2026(defects)_BR32_Sun_Oil_Proprietary.md#r26>) · [BR33 r24](<first_data_loyalty_solutions_loyalty/27_11_2026(defects)_BR33_First_Data_Loyalty_solutions_Loyalty.md#r24>) · [BR34 r26](<eca_telecheck_debit_proprietary/27_11_2026(defects)_BR34_ECA_TeleCheck_Debit_Proprietary.md#r26>) · [BR35 r26](<hsbc_direct_proprietary/27_11_2026(defects)_BR35_HSBC_Direct_Proprietary.md#r26>) · [BR36 r18](<a_toda_hora_banco_popular_debit/27_11_2026(defects)_BR36_A_Toda_Hora_Banco_Popular_Debit.md#r18>) · [BR37 r24](<a_toda_hora_banco_popular_pinless_debit/27_11_2026(defects)_BR37_A_Toda_Hora_Banco_Popular_PINless.md#r24>) · [BR38 r24](<a_toda_hora_banco_popular_ebt/27_11_2026(defects)_BR38_A_Toda_Hora_Banco_Popular_EBT.md#r24>) · [BR39 r26](<car_care_proprietary/27_11_2026(defects)_BR39_Car_Care_Proprietary.md#r26>) · [BR40 r22](<maestro_direct_debit/27_11_2026(defects)_BR40_Maestro_Direct_Debit.md#r22>) · [BR41 r25](<maestro_direct_pinless_debit/27_11_2026(defects)_BR41_Maestro_Direct_PINless.md#r25>) · [BR42 r18](<bank_of_america_paypoint_debit/27_11_2026(defects)_BR42_Bank_of_America_PayPoint_Debit.md#r18>) · [BR43 r24](<bank_of_america_paypoint_pinless_debit/27_11_2026(defects)_BR43_Bank_of_America_PayPoint_PINless.md#r24>) · [BR44 r18](<wells_fargo_paypoint_debit/27_11_2026(defects)_BR44_Wells_Fargo_PayPoint_Debit.md#r18>) · [BR45 r24](<wells_fargo_paypoint_pinless_debit/27_11_2026(defects)_BR45_Wells_Fargo_PayPoint_PINless.md#r24>) · [BR46 r18](<bank_of_america_direct_debit/27_11_2026(defects)_BR46_Bank_of_America_Direct_Debit.md#r18>) · [BR47 r24](<bank_of_america_direct_pinless_debit/27_11_2026(defects)_BR47_Bank_of_America_Direct_PINless.md#r24>) · [BR48 r18](<connectpay_debit/27_11_2026(defects)_BR48_ConnectPay_Debit.md#r18>) · [BR49 r24](<connectpay_pinless_debit/27_11_2026(defects)_BR49_ConnectPay_PINless.md#r24>) · [BR50 r18](<wells_fargo_direct_debit/27_11_2026(defects)_BR50_Wells_Fargo_Direct_Debit.md#r18>) · [BR51 r24](<wells_fargo_direct_pinless_debit/27_11_2026(defects)_BR51_Wells_Fargo_Direct_PINless.md#r24>) · [BR52 r29](<paypoint_stored_value/27_11_2026(defects)_BR52_PayPoint_Stored_Value.md#r29>) · [BR53 r21](<paypoint_check/27_11_2026(defects)_BR53_PayPoint_Check.md#r21>) · [BR54 r21](<interlink_debit/27_11_2026(defects)_BR54_Interlink_Debit.md#r21>) · [BR55 r24](<interlink_pinless_debit/27_11_2026(defects)_BR55_Interlink_PINless.md#r24>) · [BR56 r29](<hrs_stored_value/27_11_2026(defects)_BR56_HRS_Stored_Value.md#r29>) · [BR57 r24](<walmart_mdex_ebt/27_11_2026(defects)_BR57_Walmart_MDEX_EBT.md#r24>) · [BR58 r24](<bank_of_america_deluxe_ebt/27_11_2026(defects)_BR58_Bank_of_America_Deluxe_EBT.md#r24>) · [BR59 r24](<transactive_ebt_texas_ebt/27_11_2026(defects)_BR59_Transactive_EBT_(Texas)_EBT.md#r24>) · [BR60 r29](<the_home_depot_gift_card_stored_value/27_11_2026(defects)_BR60_The_Home_Depot_Gift_Card_Stored_Value.md#r29>) · [BR61 r29](<first_data_standard_gift_card_stored_value/27_11_2026(defects)_BR61_First_Data_Standard_Gift_Card_Stored_Value.md#r29>) · [BR62 r26](<hsbc_paypoint_proprietary/27_11_2026(defects)_BR62_HSBC_PayPoint_Proprietary.md#r26>) · [BR63 r27](<wex_iso_fleet/27_11_2026(defects)_BR63_WEX_ISO_Fleet.md#r27>) · [BR64 r21](<shazam_debit/27_11_2026(defects)_BR64_Shazam_Debit.md#r21>) · [BR65 r24](<shazam_pinless_debit/27_11_2026(defects)_BR65_Shazam_PINless.md#r24>)

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**Validator rules written for MasterCard Credit, applied to a non-MasterCard BR**

</td>
<td align="left" valign="top">

-

</td>
<td align="left" valign="top">

64: BR1, BR2, BR4, BR5, BR6, BR7, BR8, BR9, BR10, BR11, BR12, BR13, BR14, BR15, BR16, BR17, BR18, BR19, BR20, BR21, BR22, BR23, BR24, BR25, BR26, BR27, BR28, BR29, BR30, BR31, BR32, BR33, BR34, BR35, BR36, BR37, BR38, BR39, BR40, BR41, BR42, BR43, BR44, BR45, BR46, BR47, BR48, BR49, BR50, BR51, BR52, BR53, BR54, BR55, BR56, BR57, BR58, BR59, BR60, BR61, BR62, BR63, BR64, BR65

</td>
<td align="left" valign="top">

0

</td>
<td align="left" valign="top">

19,887

</td>
<td align="left" valign="top">

[BR1 r23](<american_express_credit/27_11_2026(defects)_BR01_American_Express_Credit.md#r23>) · [BR2 r24](<visa_credit/27_11_2026(defects)_BR02_Visa_Credit.md#r24>) · [BR4 r31](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r31>) · [BR5 r25](<discover_network_credit/27_11_2026(defects)_BR05_Discover_Network_Credit.md#r25>) · [BR6 r23](<valero_fleet/27_11_2026(defects)_BR06_Valero_Fleet.md#r23>) · [BR7 r21](<valero_proprietary/27_11_2026(defects)_BR07_Valero_Proprietary.md#r21>) · [BR8 r18](<pulse_debit/27_11_2026(defects)_BR08_PULSE_Debit.md#r18>) · [BR9 r22](<pulse_pinless_debit/27_11_2026(defects)_BR09_PULSE_PINless.md#r22>) · [BR10 r21](<star_debit/27_11_2026(defects)_BR10_STAR_Debit.md#r21>) · [BR11 r21](<star_pinless_debit/27_11_2026(defects)_BR11_STAR_PINless.md#r21>) · [BR12 r15](<certegy_check/27_11_2026(defects)_BR12_Certegy_Check.md#r15>) · [BR13 r17](<eca_telecheck_service_check/27_11_2026(defects)_BR13_ECA_TeleCheck_Service_Check.md#r17>) · [BR14 r21](<moneris_canada_credit/27_11_2026(defects)_BR14_Moneris_(Canada)_Credit.md#r21>) · [BR15 r23](<buypass_fleet/27_11_2026(defects)_BR15_BUYPASS_Fleet.md#r23>) · [BR16 r22](<fleetcor2_fleet/27_11_2026(defects)_BR16_Fleetcor2_Fleet.md#r22>) · [BR17 r23](<incomm_stored_value/27_11_2026(defects)_BR17_InComm_Stored_Value.md#r23>) · [BR18 r24](<safeway_stored_value/27_11_2026(defects)_BR18_Safeway_Stored_Value.md#r24>) · [BR19 r21](<accel_debit/27_11_2026(defects)_BR19_Accel_Debit.md#r21>) · [BR20 r21](<accel_pinless_debit/27_11_2026(defects)_BR20_Accel_PINless.md#r21>) · [BR21 r22](<texaco_proprietary/27_11_2026(defects)_BR21_Texaco_Proprietary.md#r22>) · [BR22 r21](<fleetcor_fleet/27_11_2026(defects)_BR22_FleetCor_Fleet.md#r21>) · [BR23 r25](<netspend_stored_value/27_11_2026(defects)_BR23_NetSpend_Stored_Value.md#r25>) · [BR24 r25](<esi_loyalty_canada_stored_value/27_11_2026(defects)_BR24_ESI_Loyalty_(Canada)_Stored_Value.md#r25>) · [BR25 r25](<everywhere_gift_card_stored_value/27_11_2026(defects)_BR25_Everywhere_Gift_Card_Stored_Value.md#r25>) · [BR26 r18](<nyce_debit/27_11_2026(defects)_BR26_NYCE_Debit.md#r18>) · [BR27 r22](<nyce_pinless_debit/27_11_2026(defects)_BR27_NYCE_PINless.md#r22>) · [BR28 r23](<cardlock_bp_paypoint_fleet/27_11_2026(defects)_BR28_Cardlock_(BP_PayPoint)_Fleet.md#r23>) · [BR29 r23](<acormida_bp_paypoint_fleet/27_11_2026(defects)_BR29_Acormida_(BP_PayPoint)_Fleet.md#r23>) · [BR30 r22](<citi_proprietary/27_11_2026(defects)_BR30_Citi_Proprietary.md#r22>) · [BR31 r20](<comdata_fleet_fleet/27_11_2026(defects)_BR31_COMDATA_Fleet_Fleet.md#r20>) · [BR32 r22](<sun_oil_proprietary/27_11_2026(defects)_BR32_Sun_Oil_Proprietary.md#r22>) · [BR33 r22](<first_data_loyalty_solutions_loyalty/27_11_2026(defects)_BR33_First_Data_Loyalty_solutions_Loyalty.md#r22>) · [BR34 r22](<eca_telecheck_debit_proprietary/27_11_2026(defects)_BR34_ECA_TeleCheck_Debit_Proprietary.md#r22>) · [BR35 r22](<hsbc_direct_proprietary/27_11_2026(defects)_BR35_HSBC_Direct_Proprietary.md#r22>) · [BR36 r15](<a_toda_hora_banco_popular_debit/27_11_2026(defects)_BR36_A_Toda_Hora_Banco_Popular_Debit.md#r15>) · [BR37 r22](<a_toda_hora_banco_popular_pinless_debit/27_11_2026(defects)_BR37_A_Toda_Hora_Banco_Popular_PINless.md#r22>) · [BR38 r19](<a_toda_hora_banco_popular_ebt/27_11_2026(defects)_BR38_A_Toda_Hora_Banco_Popular_EBT.md#r19>) · [BR39 r22](<car_care_proprietary/27_11_2026(defects)_BR39_Car_Care_Proprietary.md#r22>) · [BR40 r20](<maestro_direct_debit/27_11_2026(defects)_BR40_Maestro_Direct_Debit.md#r20>) · [BR41 r24](<maestro_direct_pinless_debit/27_11_2026(defects)_BR41_Maestro_Direct_PINless.md#r24>) · [BR42 r15](<bank_of_america_paypoint_debit/27_11_2026(defects)_BR42_Bank_of_America_PayPoint_Debit.md#r15>) · [BR43 r22](<bank_of_america_paypoint_pinless_debit/27_11_2026(defects)_BR43_Bank_of_America_PayPoint_PINless.md#r22>) · [BR44 r15](<wells_fargo_paypoint_debit/27_11_2026(defects)_BR44_Wells_Fargo_PayPoint_Debit.md#r15>) · [BR45 r22](<wells_fargo_paypoint_pinless_debit/27_11_2026(defects)_BR45_Wells_Fargo_PayPoint_PINless.md#r22>) · [BR46 r15](<bank_of_america_direct_debit/27_11_2026(defects)_BR46_Bank_of_America_Direct_Debit.md#r15>) · [BR47 r22](<bank_of_america_direct_pinless_debit/27_11_2026(defects)_BR47_Bank_of_America_Direct_PINless.md#r22>) · [BR48 r15](<connectpay_debit/27_11_2026(defects)_BR48_ConnectPay_Debit.md#r15>) · [BR49 r22](<connectpay_pinless_debit/27_11_2026(defects)_BR49_ConnectPay_PINless.md#r22>) · [BR50 r15](<wells_fargo_direct_debit/27_11_2026(defects)_BR50_Wells_Fargo_Direct_Debit.md#r15>) · [BR51 r22](<wells_fargo_direct_pinless_debit/27_11_2026(defects)_BR51_Wells_Fargo_Direct_PINless.md#r22>) · [BR52 r25](<paypoint_stored_value/27_11_2026(defects)_BR52_PayPoint_Stored_Value.md#r25>) · [BR53 r16](<paypoint_check/27_11_2026(defects)_BR53_PayPoint_Check.md#r16>) · [BR54 r19](<interlink_debit/27_11_2026(defects)_BR54_Interlink_Debit.md#r19>) · [BR55 r22](<interlink_pinless_debit/27_11_2026(defects)_BR55_Interlink_PINless.md#r22>) · [BR56 r25](<hrs_stored_value/27_11_2026(defects)_BR56_HRS_Stored_Value.md#r25>) · [BR57 r19](<walmart_mdex_ebt/27_11_2026(defects)_BR57_Walmart_MDEX_EBT.md#r19>) · [BR58 r19](<bank_of_america_deluxe_ebt/27_11_2026(defects)_BR58_Bank_of_America_Deluxe_EBT.md#r19>) · [BR59 r19](<transactive_ebt_texas_ebt/27_11_2026(defects)_BR59_Transactive_EBT_(Texas)_EBT.md#r19>) · [BR60 r25](<the_home_depot_gift_card_stored_value/27_11_2026(defects)_BR60_The_Home_Depot_Gift_Card_Stored_Value.md#r25>) · [BR61 r25](<first_data_standard_gift_card_stored_value/27_11_2026(defects)_BR61_First_Data_Standard_Gift_Card_Stored_Value.md#r25>) · [BR62 r22](<hsbc_paypoint_proprietary/27_11_2026(defects)_BR62_HSBC_PayPoint_Proprietary.md#r22>) · [BR63 r23](<wex_iso_fleet/27_11_2026(defects)_BR63_WEX_ISO_Fleet.md#r23>) · [BR64 r18](<shazam_debit/27_11_2026(defects)_BR64_Shazam_Debit.md#r18>) · [BR65 r22](<shazam_pinless_debit/27_11_2026(defects)_BR65_Shazam_PINless.md#r22>)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**The totals card label matches this card family; the CC bucket does not apply**

</td>
<td align="left" valign="top">

`D-11`

</td>
<td align="left" valign="top">

51: BR1, BR2, BR3, BR4, BR5, BR6, BR7, BR8, BR10, BR12, BR13, BR14, BR15, BR16, BR17, BR18, BR19, BR21, BR22, BR23, BR24, BR25, BR26, BR28, BR29, BR30, BR31, BR32, BR34, BR35, BR36, BR38, BR39, BR40, BR42, BR44, BR46, BR48, BR50, BR52, BR53, BR54, BR56, BR57, BR58, BR59, BR60, BR61, BR62, BR63, BR64

</td>
<td align="left" valign="top">

51

</td>
<td align="left" valign="top">

1,286

</td>
<td align="left" valign="top">

[BR1 r26](<american_express_credit/27_11_2026(defects)_BR01_American_Express_Credit.md#r26>) · [BR2 r27](<visa_credit/27_11_2026(defects)_BR02_Visa_Credit.md#r27>) · [BR3 r28](<mastercard_credit/27_11_2026(defects)_BR03_MasterCard_Credit.md#r28>) · [BR4 r33](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r33>) · [BR5 r28](<discover_network_credit/27_11_2026(defects)_BR05_Discover_Network_Credit.md#r28>) · [BR6 r26](<valero_fleet/27_11_2026(defects)_BR06_Valero_Fleet.md#r26>) · [BR7 r24](<valero_proprietary/27_11_2026(defects)_BR07_Valero_Proprietary.md#r24>) · [BR8 r20](<pulse_debit/27_11_2026(defects)_BR08_PULSE_Debit.md#r20>) · [BR10 r23](<star_debit/27_11_2026(defects)_BR10_STAR_Debit.md#r23>) · [BR12 r18](<certegy_check/27_11_2026(defects)_BR12_Certegy_Check.md#r18>) · [BR13 r19](<eca_telecheck_service_check/27_11_2026(defects)_BR13_ECA_TeleCheck_Service_Check.md#r19>) · [BR14 r22](<moneris_canada_credit/27_11_2026(defects)_BR14_Moneris_(Canada)_Credit.md#r22>) · [BR15 r26](<buypass_fleet/27_11_2026(defects)_BR15_BUYPASS_Fleet.md#r26>) · [BR16 r25](<fleetcor2_fleet/27_11_2026(defects)_BR16_Fleetcor2_Fleet.md#r25>) · [BR17 r26](<incomm_stored_value/27_11_2026(defects)_BR17_InComm_Stored_Value.md#r26>) · [BR18 r27](<safeway_stored_value/27_11_2026(defects)_BR18_Safeway_Stored_Value.md#r27>) · [BR19 r23](<accel_debit/27_11_2026(defects)_BR19_Accel_Debit.md#r23>) · [BR21 r25](<texaco_proprietary/27_11_2026(defects)_BR21_Texaco_Proprietary.md#r25>) · [BR22 r24](<fleetcor_fleet/27_11_2026(defects)_BR22_FleetCor_Fleet.md#r24>) · [BR23 r28](<netspend_stored_value/27_11_2026(defects)_BR23_NetSpend_Stored_Value.md#r28>) · [BR24 r28](<esi_loyalty_canada_stored_value/27_11_2026(defects)_BR24_ESI_Loyalty_(Canada)_Stored_Value.md#r28>) · [BR25 r28](<everywhere_gift_card_stored_value/27_11_2026(defects)_BR25_Everywhere_Gift_Card_Stored_Value.md#r28>) · [BR26 r20](<nyce_debit/27_11_2026(defects)_BR26_NYCE_Debit.md#r20>) · [BR28 r26](<cardlock_bp_paypoint_fleet/27_11_2026(defects)_BR28_Cardlock_(BP_PayPoint)_Fleet.md#r26>) · [BR29 r26](<acormida_bp_paypoint_fleet/27_11_2026(defects)_BR29_Acormida_(BP_PayPoint)_Fleet.md#r26>) · [BR30 r25](<citi_proprietary/27_11_2026(defects)_BR30_Citi_Proprietary.md#r25>) · [BR31 r23](<comdata_fleet_fleet/27_11_2026(defects)_BR31_COMDATA_Fleet_Fleet.md#r23>) · [BR32 r25](<sun_oil_proprietary/27_11_2026(defects)_BR32_Sun_Oil_Proprietary.md#r25>) · [BR34 r25](<eca_telecheck_debit_proprietary/27_11_2026(defects)_BR34_ECA_TeleCheck_Debit_Proprietary.md#r25>) · [BR35 r25](<hsbc_direct_proprietary/27_11_2026(defects)_BR35_HSBC_Direct_Proprietary.md#r25>) · [BR36 r17](<a_toda_hora_banco_popular_debit/27_11_2026(defects)_BR36_A_Toda_Hora_Banco_Popular_Debit.md#r17>) · [BR38 r22](<a_toda_hora_banco_popular_ebt/27_11_2026(defects)_BR38_A_Toda_Hora_Banco_Popular_EBT.md#r22>) · [BR39 r25](<car_care_proprietary/27_11_2026(defects)_BR39_Car_Care_Proprietary.md#r25>) · [BR40 r21](<maestro_direct_debit/27_11_2026(defects)_BR40_Maestro_Direct_Debit.md#r21>) · [BR42 r17](<bank_of_america_paypoint_debit/27_11_2026(defects)_BR42_Bank_of_America_PayPoint_Debit.md#r17>) · [BR44 r17](<wells_fargo_paypoint_debit/27_11_2026(defects)_BR44_Wells_Fargo_PayPoint_Debit.md#r17>) · [BR46 r17](<bank_of_america_direct_debit/27_11_2026(defects)_BR46_Bank_of_America_Direct_Debit.md#r17>) · [BR48 r17](<connectpay_debit/27_11_2026(defects)_BR48_ConnectPay_Debit.md#r17>) · [BR50 r17](<wells_fargo_direct_debit/27_11_2026(defects)_BR50_Wells_Fargo_Direct_Debit.md#r17>) · [BR52 r28](<paypoint_stored_value/27_11_2026(defects)_BR52_PayPoint_Stored_Value.md#r28>) · [BR53 r19](<paypoint_check/27_11_2026(defects)_BR53_PayPoint_Check.md#r19>) · [BR54 r20](<interlink_debit/27_11_2026(defects)_BR54_Interlink_Debit.md#r20>) · [BR56 r28](<hrs_stored_value/27_11_2026(defects)_BR56_HRS_Stored_Value.md#r28>) · [BR57 r22](<walmart_mdex_ebt/27_11_2026(defects)_BR57_Walmart_MDEX_EBT.md#r22>) · [BR58 r22](<bank_of_america_deluxe_ebt/27_11_2026(defects)_BR58_Bank_of_America_Deluxe_EBT.md#r22>) · [BR59 r22](<transactive_ebt_texas_ebt/27_11_2026(defects)_BR59_Transactive_EBT_(Texas)_EBT.md#r22>) · [BR60 r28](<the_home_depot_gift_card_stored_value/27_11_2026(defects)_BR60_The_Home_Depot_Gift_Card_Stored_Value.md#r28>) · [BR61 r28](<first_data_standard_gift_card_stored_value/27_11_2026(defects)_BR61_First_Data_Standard_Gift_Card_Stored_Value.md#r28>) · [BR62 r25](<hsbc_paypoint_proprietary/27_11_2026(defects)_BR62_HSBC_PayPoint_Proprietary.md#r25>) · [BR63 r26](<wex_iso_fleet/27_11_2026(defects)_BR63_WEX_ISO_Fleet.md#r26>) · [BR64 r20](<shazam_debit/27_11_2026(defects)_BR64_Shazam_Debit.md#r20>)

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**The MasterCard MIT/CIT table is not required for this card brand**

</td>
<td align="left" valign="top">

`D-09`, `D-11`

</td>
<td align="left" valign="top">

48: BR1, BR2, BR5, BR6, BR7, BR9, BR10, BR11, BR12, BR15, BR16, BR17, BR18, BR19, BR20, BR21, BR22, BR23, BR24, BR25, BR27, BR28, BR29, BR30, BR31, BR32, BR34, BR35, BR37, BR38, BR39, BR43, BR45, BR47, BR49, BR51, BR52, BR53, BR55, BR56, BR57, BR58, BR59, BR60, BR61, BR62, BR63, BR65

</td>
<td align="left" valign="top">

94

</td>
<td align="left" valign="top">

2,331

</td>
<td align="left" valign="top">

[BR1 r25](<american_express_credit/27_11_2026(defects)_BR01_American_Express_Credit.md#r25>) · [BR2 r26](<visa_credit/27_11_2026(defects)_BR02_Visa_Credit.md#r26>) · [BR5 r27](<discover_network_credit/27_11_2026(defects)_BR05_Discover_Network_Credit.md#r27>) · [BR6 r25](<valero_fleet/27_11_2026(defects)_BR06_Valero_Fleet.md#r25>) · [BR7 r23](<valero_proprietary/27_11_2026(defects)_BR07_Valero_Proprietary.md#r23>) · [BR9 r23](<pulse_pinless_debit/27_11_2026(defects)_BR09_PULSE_PINless.md#r23>) · [BR10 r24](<star_debit/27_11_2026(defects)_BR10_STAR_Debit.md#r24>) · [BR11 r22](<star_pinless_debit/27_11_2026(defects)_BR11_STAR_PINless.md#r22>) · [BR12 r17](<certegy_check/27_11_2026(defects)_BR12_Certegy_Check.md#r17>) · [BR15 r25](<buypass_fleet/27_11_2026(defects)_BR15_BUYPASS_Fleet.md#r25>) · [BR16 r24](<fleetcor2_fleet/27_11_2026(defects)_BR16_Fleetcor2_Fleet.md#r24>) · [BR17 r25](<incomm_stored_value/27_11_2026(defects)_BR17_InComm_Stored_Value.md#r25>) · [BR18 r26](<safeway_stored_value/27_11_2026(defects)_BR18_Safeway_Stored_Value.md#r26>) · [BR19 r24](<accel_debit/27_11_2026(defects)_BR19_Accel_Debit.md#r24>) · [BR20 r22](<accel_pinless_debit/27_11_2026(defects)_BR20_Accel_PINless.md#r22>) · [BR21 r24](<texaco_proprietary/27_11_2026(defects)_BR21_Texaco_Proprietary.md#r24>) · [BR22 r23](<fleetcor_fleet/27_11_2026(defects)_BR22_FleetCor_Fleet.md#r23>) · [BR23 r27](<netspend_stored_value/27_11_2026(defects)_BR23_NetSpend_Stored_Value.md#r27>) · [BR24 r27](<esi_loyalty_canada_stored_value/27_11_2026(defects)_BR24_ESI_Loyalty_(Canada)_Stored_Value.md#r27>) · [BR25 r27](<everywhere_gift_card_stored_value/27_11_2026(defects)_BR25_Everywhere_Gift_Card_Stored_Value.md#r27>) · [BR27 r23](<nyce_pinless_debit/27_11_2026(defects)_BR27_NYCE_PINless.md#r23>) · [BR28 r25](<cardlock_bp_paypoint_fleet/27_11_2026(defects)_BR28_Cardlock_(BP_PayPoint)_Fleet.md#r25>) · [BR29 r25](<acormida_bp_paypoint_fleet/27_11_2026(defects)_BR29_Acormida_(BP_PayPoint)_Fleet.md#r25>) · [BR30 r24](<citi_proprietary/27_11_2026(defects)_BR30_Citi_Proprietary.md#r24>) · [BR31 r22](<comdata_fleet_fleet/27_11_2026(defects)_BR31_COMDATA_Fleet_Fleet.md#r22>) · [BR32 r24](<sun_oil_proprietary/27_11_2026(defects)_BR32_Sun_Oil_Proprietary.md#r24>) · [BR34 r24](<eca_telecheck_debit_proprietary/27_11_2026(defects)_BR34_ECA_TeleCheck_Debit_Proprietary.md#r24>) · [BR35 r24](<hsbc_direct_proprietary/27_11_2026(defects)_BR35_HSBC_Direct_Proprietary.md#r24>) · [BR37 r23](<a_toda_hora_banco_popular_pinless_debit/27_11_2026(defects)_BR37_A_Toda_Hora_Banco_Popular_PINless.md#r23>) · [BR38 r21](<a_toda_hora_banco_popular_ebt/27_11_2026(defects)_BR38_A_Toda_Hora_Banco_Popular_EBT.md#r21>) · [BR39 r24](<car_care_proprietary/27_11_2026(defects)_BR39_Car_Care_Proprietary.md#r24>) · [BR43 r23](<bank_of_america_paypoint_pinless_debit/27_11_2026(defects)_BR43_Bank_of_America_PayPoint_PINless.md#r23>) · [BR45 r23](<wells_fargo_paypoint_pinless_debit/27_11_2026(defects)_BR45_Wells_Fargo_PayPoint_PINless.md#r23>) · [BR47 r23](<bank_of_america_direct_pinless_debit/27_11_2026(defects)_BR47_Bank_of_America_Direct_PINless.md#r23>) · [BR49 r23](<connectpay_pinless_debit/27_11_2026(defects)_BR49_ConnectPay_PINless.md#r23>) · [BR51 r23](<wells_fargo_direct_pinless_debit/27_11_2026(defects)_BR51_Wells_Fargo_Direct_PINless.md#r23>) · [BR52 r27](<paypoint_stored_value/27_11_2026(defects)_BR52_PayPoint_Stored_Value.md#r27>) · [BR53 r18](<paypoint_check/27_11_2026(defects)_BR53_PayPoint_Check.md#r18>) · [BR55 r23](<interlink_pinless_debit/27_11_2026(defects)_BR55_Interlink_PINless.md#r23>) · [BR56 r27](<hrs_stored_value/27_11_2026(defects)_BR56_HRS_Stored_Value.md#r27>) · [BR57 r21](<walmart_mdex_ebt/27_11_2026(defects)_BR57_Walmart_MDEX_EBT.md#r21>) · [BR58 r21](<bank_of_america_deluxe_ebt/27_11_2026(defects)_BR58_Bank_of_America_Deluxe_EBT.md#r21>) · [BR59 r21](<transactive_ebt_texas_ebt/27_11_2026(defects)_BR59_Transactive_EBT_(Texas)_EBT.md#r21>) · [BR60 r27](<the_home_depot_gift_card_stored_value/27_11_2026(defects)_BR60_The_Home_Depot_Gift_Card_Stored_Value.md#r27>) · [BR61 r27](<first_data_standard_gift_card_stored_value/27_11_2026(defects)_BR61_First_Data_Standard_Gift_Card_Stored_Value.md#r27>) · [BR62 r24](<hsbc_paypoint_proprietary/27_11_2026(defects)_BR62_HSBC_PayPoint_Proprietary.md#r24>) · [BR63 r25](<wex_iso_fleet/27_11_2026(defects)_BR63_WEX_ISO_Fleet.md#r25>) · [BR65 r23](<shazam_pinless_debit/27_11_2026(defects)_BR65_Shazam_PINless.md#r23>)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**The card type belongs to this card family; 020 Credit is not required**

</td>
<td align="left" valign="top">

`D-09`, `D-11`

</td>
<td align="left" valign="top">

45: BR4, BR6, BR7, BR8, BR10, BR12, BR13, BR15, BR16, BR17, BR18, BR19, BR21, BR22, BR23, BR24, BR25, BR26, BR28, BR29, BR30, BR31, BR32, BR33, BR34, BR35, BR36, BR38, BR39, BR42, BR44, BR46, BR48, BR50, BR52, BR53, BR56, BR57, BR58, BR59, BR60, BR61, BR62, BR63, BR64

</td>
<td align="left" valign="top">

89

</td>
<td align="left" valign="top">

16,935

</td>
<td align="left" valign="top">

[BR4 r32](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r32>) · [BR6 r24](<valero_fleet/27_11_2026(defects)_BR06_Valero_Fleet.md#r24>) · [BR7 r22](<valero_proprietary/27_11_2026(defects)_BR07_Valero_Proprietary.md#r22>) · [BR8 r19](<pulse_debit/27_11_2026(defects)_BR08_PULSE_Debit.md#r19>) · [BR10 r22](<star_debit/27_11_2026(defects)_BR10_STAR_Debit.md#r22>) · [BR12 r16](<certegy_check/27_11_2026(defects)_BR12_Certegy_Check.md#r16>) · [BR13 r18](<eca_telecheck_service_check/27_11_2026(defects)_BR13_ECA_TeleCheck_Service_Check.md#r18>) · [BR15 r24](<buypass_fleet/27_11_2026(defects)_BR15_BUYPASS_Fleet.md#r24>) · [BR16 r23](<fleetcor2_fleet/27_11_2026(defects)_BR16_Fleetcor2_Fleet.md#r23>) · [BR17 r24](<incomm_stored_value/27_11_2026(defects)_BR17_InComm_Stored_Value.md#r24>) · [BR18 r25](<safeway_stored_value/27_11_2026(defects)_BR18_Safeway_Stored_Value.md#r25>) · [BR19 r22](<accel_debit/27_11_2026(defects)_BR19_Accel_Debit.md#r22>) · [BR21 r23](<texaco_proprietary/27_11_2026(defects)_BR21_Texaco_Proprietary.md#r23>) · [BR22 r22](<fleetcor_fleet/27_11_2026(defects)_BR22_FleetCor_Fleet.md#r22>) · [BR23 r26](<netspend_stored_value/27_11_2026(defects)_BR23_NetSpend_Stored_Value.md#r26>) · [BR24 r26](<esi_loyalty_canada_stored_value/27_11_2026(defects)_BR24_ESI_Loyalty_(Canada)_Stored_Value.md#r26>) · [BR25 r26](<everywhere_gift_card_stored_value/27_11_2026(defects)_BR25_Everywhere_Gift_Card_Stored_Value.md#r26>) · [BR26 r19](<nyce_debit/27_11_2026(defects)_BR26_NYCE_Debit.md#r19>) · [BR28 r24](<cardlock_bp_paypoint_fleet/27_11_2026(defects)_BR28_Cardlock_(BP_PayPoint)_Fleet.md#r24>) · [BR29 r24](<acormida_bp_paypoint_fleet/27_11_2026(defects)_BR29_Acormida_(BP_PayPoint)_Fleet.md#r24>) · [BR30 r23](<citi_proprietary/27_11_2026(defects)_BR30_Citi_Proprietary.md#r23>) · [BR31 r21](<comdata_fleet_fleet/27_11_2026(defects)_BR31_COMDATA_Fleet_Fleet.md#r21>) · [BR32 r23](<sun_oil_proprietary/27_11_2026(defects)_BR32_Sun_Oil_Proprietary.md#r23>) · [BR33 r23](<first_data_loyalty_solutions_loyalty/27_11_2026(defects)_BR33_First_Data_Loyalty_solutions_Loyalty.md#r23>) · [BR34 r23](<eca_telecheck_debit_proprietary/27_11_2026(defects)_BR34_ECA_TeleCheck_Debit_Proprietary.md#r23>) · [BR35 r23](<hsbc_direct_proprietary/27_11_2026(defects)_BR35_HSBC_Direct_Proprietary.md#r23>) · [BR36 r16](<a_toda_hora_banco_popular_debit/27_11_2026(defects)_BR36_A_Toda_Hora_Banco_Popular_Debit.md#r16>) · [BR38 r20](<a_toda_hora_banco_popular_ebt/27_11_2026(defects)_BR38_A_Toda_Hora_Banco_Popular_EBT.md#r20>) · [BR39 r23](<car_care_proprietary/27_11_2026(defects)_BR39_Car_Care_Proprietary.md#r23>) · [BR42 r16](<bank_of_america_paypoint_debit/27_11_2026(defects)_BR42_Bank_of_America_PayPoint_Debit.md#r16>) · [BR44 r16](<wells_fargo_paypoint_debit/27_11_2026(defects)_BR44_Wells_Fargo_PayPoint_Debit.md#r16>) · [BR46 r16](<bank_of_america_direct_debit/27_11_2026(defects)_BR46_Bank_of_America_Direct_Debit.md#r16>) · [BR48 r16](<connectpay_debit/27_11_2026(defects)_BR48_ConnectPay_Debit.md#r16>) · [BR50 r16](<wells_fargo_direct_debit/27_11_2026(defects)_BR50_Wells_Fargo_Direct_Debit.md#r16>) · [BR52 r26](<paypoint_stored_value/27_11_2026(defects)_BR52_PayPoint_Stored_Value.md#r26>) · [BR53 r17](<paypoint_check/27_11_2026(defects)_BR53_PayPoint_Check.md#r17>) · [BR56 r26](<hrs_stored_value/27_11_2026(defects)_BR56_HRS_Stored_Value.md#r26>) · [BR57 r20](<walmart_mdex_ebt/27_11_2026(defects)_BR57_Walmart_MDEX_EBT.md#r20>) · [BR58 r20](<bank_of_america_deluxe_ebt/27_11_2026(defects)_BR58_Bank_of_America_Deluxe_EBT.md#r20>) · [BR59 r20](<transactive_ebt_texas_ebt/27_11_2026(defects)_BR59_Transactive_EBT_(Texas)_EBT.md#r20>) · [BR60 r26](<the_home_depot_gift_card_stored_value/27_11_2026(defects)_BR60_The_Home_Depot_Gift_Card_Stored_Value.md#r26>) · [BR61 r26](<first_data_standard_gift_card_stored_value/27_11_2026(defects)_BR61_First_Data_Standard_Gift_Card_Stored_Value.md#r26>) · [BR62 r23](<hsbc_paypoint_proprietary/27_11_2026(defects)_BR62_HSBC_PayPoint_Proprietary.md#r23>) · [BR63 r24](<wex_iso_fleet/27_11_2026(defects)_BR63_WEX_ISO_Fleet.md#r24>) · [BR64 r19](<shazam_debit/27_11_2026(defects)_BR64_Shazam_Debit.md#r19>)

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**The 'not supported' premise of the negative test is grounded for this card family**

</td>
<td align="left" valign="top">

`C-02`

</td>
<td align="left" valign="top">

42: BR8, BR9, BR10, BR11, BR12, BR13, BR17, BR18, BR19, BR20, BR23, BR24, BR25, BR26, BR27, BR36, BR37, BR38, BR40, BR41, BR42, BR43, BR44, BR45, BR46, BR47, BR48, BR49, BR50, BR51, BR52, BR53, BR54, BR55, BR56, BR57, BR58, BR59, BR60, BR61, BR64, BR65

</td>
<td align="left" valign="top">

42

</td>
<td align="left" valign="top">

51

</td>
<td align="left" valign="top">

[BR8 r22](<pulse_debit/27_11_2026(defects)_BR08_PULSE_Debit.md#r22>) · [BR9 r25](<pulse_pinless_debit/27_11_2026(defects)_BR09_PULSE_PINless.md#r25>) · [BR10 r26](<star_debit/27_11_2026(defects)_BR10_STAR_Debit.md#r26>) · [BR11 r24](<star_pinless_debit/27_11_2026(defects)_BR11_STAR_PINless.md#r24>) · [BR12 r19](<certegy_check/27_11_2026(defects)_BR12_Certegy_Check.md#r19>) · [BR13 r22](<eca_telecheck_service_check/27_11_2026(defects)_BR13_ECA_TeleCheck_Service_Check.md#r22>) · [BR17 r28](<incomm_stored_value/27_11_2026(defects)_BR17_InComm_Stored_Value.md#r28>) · [BR18 r29](<safeway_stored_value/27_11_2026(defects)_BR18_Safeway_Stored_Value.md#r29>) · [BR19 r26](<accel_debit/27_11_2026(defects)_BR19_Accel_Debit.md#r26>) · [BR20 r24](<accel_pinless_debit/27_11_2026(defects)_BR20_Accel_PINless.md#r24>) · [BR23 r30](<netspend_stored_value/27_11_2026(defects)_BR23_NetSpend_Stored_Value.md#r30>) · [BR24 r30](<esi_loyalty_canada_stored_value/27_11_2026(defects)_BR24_ESI_Loyalty_(Canada)_Stored_Value.md#r30>) · [BR25 r30](<everywhere_gift_card_stored_value/27_11_2026(defects)_BR25_Everywhere_Gift_Card_Stored_Value.md#r30>) · [BR26 r22](<nyce_debit/27_11_2026(defects)_BR26_NYCE_Debit.md#r22>) · [BR27 r25](<nyce_pinless_debit/27_11_2026(defects)_BR27_NYCE_PINless.md#r25>) · [BR36 r19](<a_toda_hora_banco_popular_debit/27_11_2026(defects)_BR36_A_Toda_Hora_Banco_Popular_Debit.md#r19>) · [BR37 r25](<a_toda_hora_banco_popular_pinless_debit/27_11_2026(defects)_BR37_A_Toda_Hora_Banco_Popular_PINless.md#r25>) · [BR38 r23](<a_toda_hora_banco_popular_ebt/27_11_2026(defects)_BR38_A_Toda_Hora_Banco_Popular_EBT.md#r23>) · [BR40 r23](<maestro_direct_debit/27_11_2026(defects)_BR40_Maestro_Direct_Debit.md#r23>) · [BR41 r26](<maestro_direct_pinless_debit/27_11_2026(defects)_BR41_Maestro_Direct_PINless.md#r26>) · [BR42 r19](<bank_of_america_paypoint_debit/27_11_2026(defects)_BR42_Bank_of_America_PayPoint_Debit.md#r19>) · [BR43 r25](<bank_of_america_paypoint_pinless_debit/27_11_2026(defects)_BR43_Bank_of_America_PayPoint_PINless.md#r25>) · [BR44 r19](<wells_fargo_paypoint_debit/27_11_2026(defects)_BR44_Wells_Fargo_PayPoint_Debit.md#r19>) · [BR45 r25](<wells_fargo_paypoint_pinless_debit/27_11_2026(defects)_BR45_Wells_Fargo_PayPoint_PINless.md#r25>) · [BR46 r19](<bank_of_america_direct_debit/27_11_2026(defects)_BR46_Bank_of_America_Direct_Debit.md#r19>) · [BR47 r25](<bank_of_america_direct_pinless_debit/27_11_2026(defects)_BR47_Bank_of_America_Direct_PINless.md#r25>) · [BR48 r19](<connectpay_debit/27_11_2026(defects)_BR48_ConnectPay_Debit.md#r19>) · [BR49 r25](<connectpay_pinless_debit/27_11_2026(defects)_BR49_ConnectPay_PINless.md#r25>) · [BR50 r19](<wells_fargo_direct_debit/27_11_2026(defects)_BR50_Wells_Fargo_Direct_Debit.md#r19>) · [BR51 r25](<wells_fargo_direct_pinless_debit/27_11_2026(defects)_BR51_Wells_Fargo_Direct_PINless.md#r25>) · [BR52 r30](<paypoint_stored_value/27_11_2026(defects)_BR52_PayPoint_Stored_Value.md#r30>) · [BR53 r20](<paypoint_check/27_11_2026(defects)_BR53_PayPoint_Check.md#r20>) · [BR54 r22](<interlink_debit/27_11_2026(defects)_BR54_Interlink_Debit.md#r22>) · [BR55 r25](<interlink_pinless_debit/27_11_2026(defects)_BR55_Interlink_PINless.md#r25>) · [BR56 r30](<hrs_stored_value/27_11_2026(defects)_BR56_HRS_Stored_Value.md#r30>) · [BR57 r23](<walmart_mdex_ebt/27_11_2026(defects)_BR57_Walmart_MDEX_EBT.md#r23>) · [BR58 r23](<bank_of_america_deluxe_ebt/27_11_2026(defects)_BR58_Bank_of_America_Deluxe_EBT.md#r23>) · [BR59 r23](<transactive_ebt_texas_ebt/27_11_2026(defects)_BR59_Transactive_EBT_(Texas)_EBT.md#r23>) · [BR60 r30](<the_home_depot_gift_card_stored_value/27_11_2026(defects)_BR60_The_Home_Depot_Gift_Card_Stored_Value.md#r30>) · [BR61 r30](<first_data_standard_gift_card_stored_value/27_11_2026(defects)_BR61_First_Data_Standard_Gift_Card_Stored_Value.md#r30>) · [BR64 r22](<shazam_debit/27_11_2026(defects)_BR64_Shazam_Debit.md#r22>) · [BR65 r25](<shazam_pinless_debit/27_11_2026(defects)_BR65_Shazam_PINless.md#r25>)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**The account number fits its own card brand; the MasterCard range does not apply**

</td>
<td align="left" valign="top">

`D-09`, `D-11`

</td>
<td align="left" valign="top">

3: BR1, BR2, BR5

</td>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

2,468

</td>
<td align="left" valign="top">

[BR1 r24](<american_express_credit/27_11_2026(defects)_BR01_American_Express_Credit.md#r24>) · [BR2 r25](<visa_credit/27_11_2026(defects)_BR02_Visa_Credit.md#r25>) · [BR5 r26](<discover_network_credit/27_11_2026(defects)_BR05_Discover_Network_Credit.md#r26>)

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**The 'ready' status is not affected by the generated or deliberately malformed terminal**

</td>
<td align="left" valign="top">

`C-03`

</td>
<td align="left" valign="top">

3: BR1, BR4, BR5

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

[BR1 r28](<american_express_credit/27_11_2026(defects)_BR01_American_Express_Credit.md#r28>) · [BR4 r35](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r35>) · [BR5 r30](<discover_network_credit/27_11_2026(defects)_BR05_Discover_Network_Credit.md#r30>)

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**The CVV2 tests differ through their declared client values**

</td>
<td align="left" valign="top">

`C-08`

</td>
<td align="left" valign="top">

2: BR1, BR5

</td>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

[BR1 r29](<american_express_credit/27_11_2026(defects)_BR01_American_Express_Credit.md#r29>) · [BR5 r31](<discover_network_credit/27_11_2026(defects)_BR05_Discover_Network_Credit.md#r31>)

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**ECA/TeleCheck service requests use their own message type**

</td>
<td align="left" valign="top">

`D-09`

</td>
<td align="left" valign="top">

1: BR13

</td>
<td align="left" valign="top">

1

</td>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

[BR13 r20](<eca_telecheck_service_check/27_11_2026(defects)_BR13_ECA_TeleCheck_Service_Check.md#r20>)

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**A check-service purchase adds its amount to the totals**

</td>
<td align="left" valign="top">

`D-01`

</td>
<td align="left" valign="top">

1: BR13

</td>
<td align="left" valign="top">

1

</td>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

[BR13 r21](<eca_telecheck_service_check/27_11_2026(defects)_BR13_ECA_TeleCheck_Service_Check.md#r21>)

</td>
</tr>
</tbody>
</table>

## 6. Coverage gaps (the generator's own coverage report)

From `test_cases\coverage_report.json` of each BR folder.

<table>
<thead>
<tr>
<th align="left" valign="top">Gap</th>
<th align="left" valign="top">BRs</th>
<th align="left" valign="top">Detail (BRs)</th>
<th align="left" valign="top">Rows</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

**Spec codes expected but never used by a positive test case**

</td>
<td align="left" valign="top">

65

</td>
<td align="left" valign="top">

transaction types 4; POS entry modes 80, 86, 95: BR9, BR11, BR20, BR27, BR37, BR41, BR43, BR45, BR47, BR49, BR51, BR55, BR65<br>transaction types 4, 5; card types 079; POS entry modes 80, 86, 95: BR17, BR18, BR23, BR24, BR25, BR52, BR56, BR60, BR61<br>transaction types 4, 5; card types 051, 052, 055, 056, 057, 058, 061, 064, 072, 075, 077, 084, 085, 090; POS entry modes 80: BR7, BR21, BR30, BR32, BR34, BR35, BR39, BR62<br>transaction types 4, 5; card types 012, 013; POS entry modes 86, 95: BR8, BR10, BR19, BR26, BR40, BR54, BR64<br>transaction types 4, 5; card types 053, 059, 060, 070, 071, 080, 081, 083; POS entry modes 80: BR16, BR22, BR28, BR29, BR31, BR63<br>transaction types 4, 5; card types 012, 013: BR36, BR42, BR44, BR46, BR48, BR50<br>POS entry modes 80, 86, 95: BR1, BR2, BR3, BR4, BR5<br>transaction types 4; card types 074; POS entry modes 80, 86, 95: BR38, BR57, BR58, BR59<br>transaction types 4; card types 045, 046; POS entry modes 80, 86, 95: BR12, BR13, BR53<br>transaction types 4, 5; POS entry modes 80: BR6, BR15<br>POS entry modes 80: BR14<br>transaction types 4; POS entry modes 01, 02, 10, 79, 80, 82, 86, 90, 91, 95: BR33

</td>
<td align="left" valign="top">

[BR1 r5](<american_express_credit/27_11_2026(defects)_BR01_American_Express_Credit.md#r5>) · [BR2 r6](<visa_credit/27_11_2026(defects)_BR02_Visa_Credit.md#r6>) · [BR3 r9](<mastercard_credit/27_11_2026(defects)_BR03_MasterCard_Credit.md#r9>) · [BR4 r12](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r12>) · [BR5 r6](<discover_network_credit/27_11_2026(defects)_BR05_Discover_Network_Credit.md#r6>) · [BR6 r7](<valero_fleet/27_11_2026(defects)_BR06_Valero_Fleet.md#r7>) · [BR7 r6](<valero_proprietary/27_11_2026(defects)_BR07_Valero_Proprietary.md#r6>) · [BR8 r5](<pulse_debit/27_11_2026(defects)_BR08_PULSE_Debit.md#r5>) · [BR9 r6](<pulse_pinless_debit/27_11_2026(defects)_BR09_PULSE_PINless.md#r6>) · [BR10 r6](<star_debit/27_11_2026(defects)_BR10_STAR_Debit.md#r6>) · [BR11 r6](<star_pinless_debit/27_11_2026(defects)_BR11_STAR_PINless.md#r6>) · [BR12 r4](<certegy_check/27_11_2026(defects)_BR12_Certegy_Check.md#r4>) · [BR13 r6](<eca_telecheck_service_check/27_11_2026(defects)_BR13_ECA_TeleCheck_Service_Check.md#r6>) · [BR14 r7](<moneris_canada_credit/27_11_2026(defects)_BR14_Moneris_(Canada)_Credit.md#r7>) · [BR15 r7](<buypass_fleet/27_11_2026(defects)_BR15_BUYPASS_Fleet.md#r7>) · [BR16 r6](<fleetcor2_fleet/27_11_2026(defects)_BR16_Fleetcor2_Fleet.md#r6>) · [BR17 r8](<incomm_stored_value/27_11_2026(defects)_BR17_InComm_Stored_Value.md#r8>) · [BR18 r9](<safeway_stored_value/27_11_2026(defects)_BR18_Safeway_Stored_Value.md#r9>) · [BR19 r6](<accel_debit/27_11_2026(defects)_BR19_Accel_Debit.md#r6>) · [BR20 r6](<accel_pinless_debit/27_11_2026(defects)_BR20_Accel_PINless.md#r6>) · [BR21 r6](<texaco_proprietary/27_11_2026(defects)_BR21_Texaco_Proprietary.md#r6>) · [BR22 r6](<fleetcor_fleet/27_11_2026(defects)_BR22_FleetCor_Fleet.md#r6>) · [BR23 r9](<netspend_stored_value/27_11_2026(defects)_BR23_NetSpend_Stored_Value.md#r9>) · [BR24 r9](<esi_loyalty_canada_stored_value/27_11_2026(defects)_BR24_ESI_Loyalty_(Canada)_Stored_Value.md#r9>) · [BR25 r9](<everywhere_gift_card_stored_value/27_11_2026(defects)_BR25_Everywhere_Gift_Card_Stored_Value.md#r9>) · [BR26 r5](<nyce_debit/27_11_2026(defects)_BR26_NYCE_Debit.md#r5>) · [BR27 r6](<nyce_pinless_debit/27_11_2026(defects)_BR27_NYCE_PINless.md#r6>) · [BR28 r6](<cardlock_bp_paypoint_fleet/27_11_2026(defects)_BR28_Cardlock_(BP_PayPoint)_Fleet.md#r6>) · [BR29 r6](<acormida_bp_paypoint_fleet/27_11_2026(defects)_BR29_Acormida_(BP_PayPoint)_Fleet.md#r6>) · [BR30 r6](<citi_proprietary/27_11_2026(defects)_BR30_Citi_Proprietary.md#r6>) · [BR31 r5](<comdata_fleet_fleet/27_11_2026(defects)_BR31_COMDATA_Fleet_Fleet.md#r5>) · [BR32 r6](<sun_oil_proprietary/27_11_2026(defects)_BR32_Sun_Oil_Proprietary.md#r6>) · [BR33 r10](<first_data_loyalty_solutions_loyalty/27_11_2026(defects)_BR33_First_Data_Loyalty_solutions_Loyalty.md#r10>) · [BR34 r6](<eca_telecheck_debit_proprietary/27_11_2026(defects)_BR34_ECA_TeleCheck_Debit_Proprietary.md#r6>) · [BR35 r6](<hsbc_direct_proprietary/27_11_2026(defects)_BR35_HSBC_Direct_Proprietary.md#r6>) · [BR36 r4](<a_toda_hora_banco_popular_debit/27_11_2026(defects)_BR36_A_Toda_Hora_Banco_Popular_Debit.md#r4>) · [BR37 r6](<a_toda_hora_banco_popular_pinless_debit/27_11_2026(defects)_BR37_A_Toda_Hora_Banco_Popular_PINless.md#r6>) · [BR38 r5](<a_toda_hora_banco_popular_ebt/27_11_2026(defects)_BR38_A_Toda_Hora_Banco_Popular_EBT.md#r5>) · [BR39 r6](<car_care_proprietary/27_11_2026(defects)_BR39_Car_Care_Proprietary.md#r6>) · [BR40 r5](<maestro_direct_debit/27_11_2026(defects)_BR40_Maestro_Direct_Debit.md#r5>) · [BR41 r8](<maestro_direct_pinless_debit/27_11_2026(defects)_BR41_Maestro_Direct_PINless.md#r8>) · [BR42 r4](<bank_of_america_paypoint_debit/27_11_2026(defects)_BR42_Bank_of_America_PayPoint_Debit.md#r4>) · [BR43 r6](<bank_of_america_paypoint_pinless_debit/27_11_2026(defects)_BR43_Bank_of_America_PayPoint_PINless.md#r6>) · [BR44 r4](<wells_fargo_paypoint_debit/27_11_2026(defects)_BR44_Wells_Fargo_PayPoint_Debit.md#r4>) · [BR45 r6](<wells_fargo_paypoint_pinless_debit/27_11_2026(defects)_BR45_Wells_Fargo_PayPoint_PINless.md#r6>) · [BR46 r4](<bank_of_america_direct_debit/27_11_2026(defects)_BR46_Bank_of_America_Direct_Debit.md#r4>) · [BR47 r6](<bank_of_america_direct_pinless_debit/27_11_2026(defects)_BR47_Bank_of_America_Direct_PINless.md#r6>) · [BR48 r4](<connectpay_debit/27_11_2026(defects)_BR48_ConnectPay_Debit.md#r4>) · [BR49 r6](<connectpay_pinless_debit/27_11_2026(defects)_BR49_ConnectPay_PINless.md#r6>) · [BR50 r4](<wells_fargo_direct_debit/27_11_2026(defects)_BR50_Wells_Fargo_Direct_Debit.md#r4>) · [BR51 r6](<wells_fargo_direct_pinless_debit/27_11_2026(defects)_BR51_Wells_Fargo_Direct_PINless.md#r6>) · [BR52 r9](<paypoint_stored_value/27_11_2026(defects)_BR52_PayPoint_Stored_Value.md#r9>) · [BR53 r4](<paypoint_check/27_11_2026(defects)_BR53_PayPoint_Check.md#r4>) · [BR54 r5](<interlink_debit/27_11_2026(defects)_BR54_Interlink_Debit.md#r5>) · [BR55 r6](<interlink_pinless_debit/27_11_2026(defects)_BR55_Interlink_PINless.md#r6>) · [BR56 r9](<hrs_stored_value/27_11_2026(defects)_BR56_HRS_Stored_Value.md#r9>) · [BR57 r5](<walmart_mdex_ebt/27_11_2026(defects)_BR57_Walmart_MDEX_EBT.md#r5>) · [BR58 r5](<bank_of_america_deluxe_ebt/27_11_2026(defects)_BR58_Bank_of_America_Deluxe_EBT.md#r5>) · [BR59 r5](<transactive_ebt_texas_ebt/27_11_2026(defects)_BR59_Transactive_EBT_(Texas)_EBT.md#r5>) · [BR60 r9](<the_home_depot_gift_card_stored_value/27_11_2026(defects)_BR60_The_Home_Depot_Gift_Card_Stored_Value.md#r9>) · [BR61 r9](<first_data_standard_gift_card_stored_value/27_11_2026(defects)_BR61_First_Data_Standard_Gift_Card_Stored_Value.md#r9>) · [BR62 r6](<hsbc_paypoint_proprietary/27_11_2026(defects)_BR62_HSBC_PayPoint_Proprietary.md#r6>) · [BR63 r7](<wex_iso_fleet/27_11_2026(defects)_BR63_WEX_ISO_Fleet.md#r7>) · [BR64 r5](<shazam_debit/27_11_2026(defects)_BR64_Shazam_Debit.md#r5>) · [BR65 r6](<shazam_pinless_debit/27_11_2026(defects)_BR65_Shazam_PINless.md#r6>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**Planned scenarios with no test cases (deferred / skipped)**

</td>
<td align="left" valign="top">

65

</td>
<td align="left" valign="top">

42 of 86: BR9, BR11, BR20, BR27, BR37, BR41, BR43, BR45, BR47, BR49, BR51, BR55, BR65<br>40 of 98: BR7, BR21, BR30, BR32, BR34, BR35, BR39, BR62<br>159 of 263: BR18, BR23, BR24, BR25, BR52, BR56, BR60, BR61<br>45 of 93: BR6, BR15, BR16, BR28, BR29, BR63<br>48 of 88: BR36, BR42, BR44, BR46, BR48, BR50<br>72 of 132: BR8, BR26, BR40, BR54, BR64<br>63 of 115: BR38, BR57, BR58, BR59<br>21 of 50: BR12, BR13, BR53<br>96 of 182: BR1, BR5<br>96 of 196: BR2, BR3<br>72 of 133: BR10, BR19<br>113 of 201: BR4<br>64 of 120: BR14<br>174 of 284: BR17<br>30 of 67: BR22<br>45 of 88: BR31<br>36 of 71: BR33

</td>
<td align="left" valign="top">

[BR1 r6](<american_express_credit/27_11_2026(defects)_BR01_American_Express_Credit.md#r6>) · [BR2 r7](<visa_credit/27_11_2026(defects)_BR02_Visa_Credit.md#r7>) · [BR3 r10](<mastercard_credit/27_11_2026(defects)_BR03_MasterCard_Credit.md#r10>) · [BR4 r13](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r13>) · [BR5 r7](<discover_network_credit/27_11_2026(defects)_BR05_Discover_Network_Credit.md#r7>) · [BR6 r8](<valero_fleet/27_11_2026(defects)_BR06_Valero_Fleet.md#r8>) · [BR7 r7](<valero_proprietary/27_11_2026(defects)_BR07_Valero_Proprietary.md#r7>) · [BR8 r6](<pulse_debit/27_11_2026(defects)_BR08_PULSE_Debit.md#r6>) · [BR9 r7](<pulse_pinless_debit/27_11_2026(defects)_BR09_PULSE_PINless.md#r7>) · [BR10 r7](<star_debit/27_11_2026(defects)_BR10_STAR_Debit.md#r7>) · [BR11 r7](<star_pinless_debit/27_11_2026(defects)_BR11_STAR_PINless.md#r7>) · [BR12 r5](<certegy_check/27_11_2026(defects)_BR12_Certegy_Check.md#r5>) · [BR13 r7](<eca_telecheck_service_check/27_11_2026(defects)_BR13_ECA_TeleCheck_Service_Check.md#r7>) · [BR14 r8](<moneris_canada_credit/27_11_2026(defects)_BR14_Moneris_(Canada)_Credit.md#r8>) · [BR15 r8](<buypass_fleet/27_11_2026(defects)_BR15_BUYPASS_Fleet.md#r8>) · [BR16 r7](<fleetcor2_fleet/27_11_2026(defects)_BR16_Fleetcor2_Fleet.md#r7>) · [BR17 r9](<incomm_stored_value/27_11_2026(defects)_BR17_InComm_Stored_Value.md#r9>) · [BR18 r10](<safeway_stored_value/27_11_2026(defects)_BR18_Safeway_Stored_Value.md#r10>) · [BR19 r7](<accel_debit/27_11_2026(defects)_BR19_Accel_Debit.md#r7>) · [BR20 r7](<accel_pinless_debit/27_11_2026(defects)_BR20_Accel_PINless.md#r7>) · [BR21 r7](<texaco_proprietary/27_11_2026(defects)_BR21_Texaco_Proprietary.md#r7>) · [BR22 r7](<fleetcor_fleet/27_11_2026(defects)_BR22_FleetCor_Fleet.md#r7>) · [BR23 r10](<netspend_stored_value/27_11_2026(defects)_BR23_NetSpend_Stored_Value.md#r10>) · [BR24 r10](<esi_loyalty_canada_stored_value/27_11_2026(defects)_BR24_ESI_Loyalty_(Canada)_Stored_Value.md#r10>) · [BR25 r10](<everywhere_gift_card_stored_value/27_11_2026(defects)_BR25_Everywhere_Gift_Card_Stored_Value.md#r10>) · [BR26 r6](<nyce_debit/27_11_2026(defects)_BR26_NYCE_Debit.md#r6>) · [BR27 r7](<nyce_pinless_debit/27_11_2026(defects)_BR27_NYCE_PINless.md#r7>) · [BR28 r7](<cardlock_bp_paypoint_fleet/27_11_2026(defects)_BR28_Cardlock_(BP_PayPoint)_Fleet.md#r7>) · [BR29 r7](<acormida_bp_paypoint_fleet/27_11_2026(defects)_BR29_Acormida_(BP_PayPoint)_Fleet.md#r7>) · [BR30 r7](<citi_proprietary/27_11_2026(defects)_BR30_Citi_Proprietary.md#r7>) · [BR31 r6](<comdata_fleet_fleet/27_11_2026(defects)_BR31_COMDATA_Fleet_Fleet.md#r6>) · [BR32 r7](<sun_oil_proprietary/27_11_2026(defects)_BR32_Sun_Oil_Proprietary.md#r7>) · [BR33 r11](<first_data_loyalty_solutions_loyalty/27_11_2026(defects)_BR33_First_Data_Loyalty_solutions_Loyalty.md#r11>) · [BR34 r7](<eca_telecheck_debit_proprietary/27_11_2026(defects)_BR34_ECA_TeleCheck_Debit_Proprietary.md#r7>) · [BR35 r7](<hsbc_direct_proprietary/27_11_2026(defects)_BR35_HSBC_Direct_Proprietary.md#r7>) · [BR36 r5](<a_toda_hora_banco_popular_debit/27_11_2026(defects)_BR36_A_Toda_Hora_Banco_Popular_Debit.md#r5>) · [BR37 r7](<a_toda_hora_banco_popular_pinless_debit/27_11_2026(defects)_BR37_A_Toda_Hora_Banco_Popular_PINless.md#r7>) · [BR38 r6](<a_toda_hora_banco_popular_ebt/27_11_2026(defects)_BR38_A_Toda_Hora_Banco_Popular_EBT.md#r6>) · [BR39 r7](<car_care_proprietary/27_11_2026(defects)_BR39_Car_Care_Proprietary.md#r7>) · [BR40 r6](<maestro_direct_debit/27_11_2026(defects)_BR40_Maestro_Direct_Debit.md#r6>) · [BR41 r9](<maestro_direct_pinless_debit/27_11_2026(defects)_BR41_Maestro_Direct_PINless.md#r9>) · [BR42 r5](<bank_of_america_paypoint_debit/27_11_2026(defects)_BR42_Bank_of_America_PayPoint_Debit.md#r5>) · [BR43 r7](<bank_of_america_paypoint_pinless_debit/27_11_2026(defects)_BR43_Bank_of_America_PayPoint_PINless.md#r7>) · [BR44 r5](<wells_fargo_paypoint_debit/27_11_2026(defects)_BR44_Wells_Fargo_PayPoint_Debit.md#r5>) · [BR45 r7](<wells_fargo_paypoint_pinless_debit/27_11_2026(defects)_BR45_Wells_Fargo_PayPoint_PINless.md#r7>) · [BR46 r5](<bank_of_america_direct_debit/27_11_2026(defects)_BR46_Bank_of_America_Direct_Debit.md#r5>) · [BR47 r7](<bank_of_america_direct_pinless_debit/27_11_2026(defects)_BR47_Bank_of_America_Direct_PINless.md#r7>) · [BR48 r5](<connectpay_debit/27_11_2026(defects)_BR48_ConnectPay_Debit.md#r5>) · [BR49 r7](<connectpay_pinless_debit/27_11_2026(defects)_BR49_ConnectPay_PINless.md#r7>) · [BR50 r5](<wells_fargo_direct_debit/27_11_2026(defects)_BR50_Wells_Fargo_Direct_Debit.md#r5>) · [BR51 r7](<wells_fargo_direct_pinless_debit/27_11_2026(defects)_BR51_Wells_Fargo_Direct_PINless.md#r7>) · [BR52 r10](<paypoint_stored_value/27_11_2026(defects)_BR52_PayPoint_Stored_Value.md#r10>) · [BR53 r5](<paypoint_check/27_11_2026(defects)_BR53_PayPoint_Check.md#r5>) · [BR54 r6](<interlink_debit/27_11_2026(defects)_BR54_Interlink_Debit.md#r6>) · [BR55 r7](<interlink_pinless_debit/27_11_2026(defects)_BR55_Interlink_PINless.md#r7>) · [BR56 r10](<hrs_stored_value/27_11_2026(defects)_BR56_HRS_Stored_Value.md#r10>) · [BR57 r6](<walmart_mdex_ebt/27_11_2026(defects)_BR57_Walmart_MDEX_EBT.md#r6>) · [BR58 r6](<bank_of_america_deluxe_ebt/27_11_2026(defects)_BR58_Bank_of_America_Deluxe_EBT.md#r6>) · [BR59 r6](<transactive_ebt_texas_ebt/27_11_2026(defects)_BR59_Transactive_EBT_(Texas)_EBT.md#r6>) · [BR60 r10](<the_home_depot_gift_card_stored_value/27_11_2026(defects)_BR60_The_Home_Depot_Gift_Card_Stored_Value.md#r10>) · [BR61 r10](<first_data_standard_gift_card_stored_value/27_11_2026(defects)_BR61_First_Data_Standard_Gift_Card_Stored_Value.md#r10>) · [BR62 r7](<hsbc_paypoint_proprietary/27_11_2026(defects)_BR62_HSBC_PayPoint_Proprietary.md#r7>) · [BR63 r8](<wex_iso_fleet/27_11_2026(defects)_BR63_WEX_ISO_Fleet.md#r8>) · [BR64 r6](<shazam_debit/27_11_2026(defects)_BR64_Shazam_Debit.md#r6>) · [BR65 r7](<shazam_pinless_debit/27_11_2026(defects)_BR65_Shazam_PINless.md#r7>)

</td>
</tr>
<tr>
<td align="left" valign="top">

**Request rules without a dedicated test case**

</td>
<td align="left" valign="top">

65

</td>
<td align="left" valign="top">

0 of 367 rules: BR9, BR11, BR20, BR27, BR37, BR41, BR43, BR45, BR47, BR49, BR51, BR55, BR65<br>0 of 179 rules: BR7, BR21, BR30, BR32, BR34, BR35, BR39, BR62<br>0 of 451 rules: BR23, BR24, BR25, BR52, BR56, BR60<br>0 of 189 rules: BR36, BR42, BR44, BR46, BR48, BR50<br>0 of 417 rules: BR6, BR16, BR28, BR29, BR63<br>0 of 439 rules: BR38, BR57, BR58, BR59<br>0 of 402 rules: BR8, BR26<br>0 of 452 rules: BR18, BR61<br>0 of 497 rules: BR1<br>0 of 605 rules: BR2<br>0 of 576 rules: BR3<br>0 of 793 rules: BR4<br>0 of 548 rules: BR5<br>0 of 436 rules: BR10<br>0 of 356 rules: BR12<br>0 of 352 rules: BR13<br>0 of 240 rules: BR14<br>0 of 519 rules: BR15<br>0 of 463 rules: BR17<br>0 of 433 rules: BR19<br>0 of 422 rules: BR22<br>0 of 467 rules: BR31<br>0 of 363 rules: BR33<br>0 of 404 rules: BR40<br>0 of 351 rules: BR53<br>0 of 409 rules: BR54<br>0 of 401 rules: BR64

</td>
<td align="left" valign="top">

[BR1 r7](<american_express_credit/27_11_2026(defects)_BR01_American_Express_Credit.md#r7>) · [BR2 r8](<visa_credit/27_11_2026(defects)_BR02_Visa_Credit.md#r8>) · [BR3 r11](<mastercard_credit/27_11_2026(defects)_BR03_MasterCard_Credit.md#r11>) · [BR4 r14](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r14>) · [BR5 r8](<discover_network_credit/27_11_2026(defects)_BR05_Discover_Network_Credit.md#r8>) · [BR6 r9](<valero_fleet/27_11_2026(defects)_BR06_Valero_Fleet.md#r9>) · [BR7 r8](<valero_proprietary/27_11_2026(defects)_BR07_Valero_Proprietary.md#r8>) · [BR8 r7](<pulse_debit/27_11_2026(defects)_BR08_PULSE_Debit.md#r7>) · [BR9 r8](<pulse_pinless_debit/27_11_2026(defects)_BR09_PULSE_PINless.md#r8>) · [BR10 r8](<star_debit/27_11_2026(defects)_BR10_STAR_Debit.md#r8>) · [BR11 r8](<star_pinless_debit/27_11_2026(defects)_BR11_STAR_PINless.md#r8>) · [BR12 r6](<certegy_check/27_11_2026(defects)_BR12_Certegy_Check.md#r6>) · [BR13 r8](<eca_telecheck_service_check/27_11_2026(defects)_BR13_ECA_TeleCheck_Service_Check.md#r8>) · [BR14 r9](<moneris_canada_credit/27_11_2026(defects)_BR14_Moneris_(Canada)_Credit.md#r9>) · [BR15 r9](<buypass_fleet/27_11_2026(defects)_BR15_BUYPASS_Fleet.md#r9>) · [BR16 r8](<fleetcor2_fleet/27_11_2026(defects)_BR16_Fleetcor2_Fleet.md#r8>) · [BR17 r10](<incomm_stored_value/27_11_2026(defects)_BR17_InComm_Stored_Value.md#r10>) · [BR18 r11](<safeway_stored_value/27_11_2026(defects)_BR18_Safeway_Stored_Value.md#r11>) · [BR19 r8](<accel_debit/27_11_2026(defects)_BR19_Accel_Debit.md#r8>) · [BR20 r8](<accel_pinless_debit/27_11_2026(defects)_BR20_Accel_PINless.md#r8>) · [BR21 r8](<texaco_proprietary/27_11_2026(defects)_BR21_Texaco_Proprietary.md#r8>) · [BR22 r8](<fleetcor_fleet/27_11_2026(defects)_BR22_FleetCor_Fleet.md#r8>) · [BR23 r11](<netspend_stored_value/27_11_2026(defects)_BR23_NetSpend_Stored_Value.md#r11>) · [BR24 r11](<esi_loyalty_canada_stored_value/27_11_2026(defects)_BR24_ESI_Loyalty_(Canada)_Stored_Value.md#r11>) · [BR25 r11](<everywhere_gift_card_stored_value/27_11_2026(defects)_BR25_Everywhere_Gift_Card_Stored_Value.md#r11>) · [BR26 r7](<nyce_debit/27_11_2026(defects)_BR26_NYCE_Debit.md#r7>) · [BR27 r8](<nyce_pinless_debit/27_11_2026(defects)_BR27_NYCE_PINless.md#r8>) · [BR28 r8](<cardlock_bp_paypoint_fleet/27_11_2026(defects)_BR28_Cardlock_(BP_PayPoint)_Fleet.md#r8>) · [BR29 r8](<acormida_bp_paypoint_fleet/27_11_2026(defects)_BR29_Acormida_(BP_PayPoint)_Fleet.md#r8>) · [BR30 r8](<citi_proprietary/27_11_2026(defects)_BR30_Citi_Proprietary.md#r8>) · [BR31 r7](<comdata_fleet_fleet/27_11_2026(defects)_BR31_COMDATA_Fleet_Fleet.md#r7>) · [BR32 r8](<sun_oil_proprietary/27_11_2026(defects)_BR32_Sun_Oil_Proprietary.md#r8>) · [BR33 r12](<first_data_loyalty_solutions_loyalty/27_11_2026(defects)_BR33_First_Data_Loyalty_solutions_Loyalty.md#r12>) · [BR34 r8](<eca_telecheck_debit_proprietary/27_11_2026(defects)_BR34_ECA_TeleCheck_Debit_Proprietary.md#r8>) · [BR35 r8](<hsbc_direct_proprietary/27_11_2026(defects)_BR35_HSBC_Direct_Proprietary.md#r8>) · [BR36 r6](<a_toda_hora_banco_popular_debit/27_11_2026(defects)_BR36_A_Toda_Hora_Banco_Popular_Debit.md#r6>) · [BR37 r8](<a_toda_hora_banco_popular_pinless_debit/27_11_2026(defects)_BR37_A_Toda_Hora_Banco_Popular_PINless.md#r8>) · [BR38 r7](<a_toda_hora_banco_popular_ebt/27_11_2026(defects)_BR38_A_Toda_Hora_Banco_Popular_EBT.md#r7>) · [BR39 r8](<car_care_proprietary/27_11_2026(defects)_BR39_Car_Care_Proprietary.md#r8>) · [BR40 r7](<maestro_direct_debit/27_11_2026(defects)_BR40_Maestro_Direct_Debit.md#r7>) · [BR41 r10](<maestro_direct_pinless_debit/27_11_2026(defects)_BR41_Maestro_Direct_PINless.md#r10>) · [BR42 r6](<bank_of_america_paypoint_debit/27_11_2026(defects)_BR42_Bank_of_America_PayPoint_Debit.md#r6>) · [BR43 r8](<bank_of_america_paypoint_pinless_debit/27_11_2026(defects)_BR43_Bank_of_America_PayPoint_PINless.md#r8>) · [BR44 r6](<wells_fargo_paypoint_debit/27_11_2026(defects)_BR44_Wells_Fargo_PayPoint_Debit.md#r6>) · [BR45 r8](<wells_fargo_paypoint_pinless_debit/27_11_2026(defects)_BR45_Wells_Fargo_PayPoint_PINless.md#r8>) · [BR46 r6](<bank_of_america_direct_debit/27_11_2026(defects)_BR46_Bank_of_America_Direct_Debit.md#r6>) · [BR47 r8](<bank_of_america_direct_pinless_debit/27_11_2026(defects)_BR47_Bank_of_America_Direct_PINless.md#r8>) · [BR48 r6](<connectpay_debit/27_11_2026(defects)_BR48_ConnectPay_Debit.md#r6>) · [BR49 r8](<connectpay_pinless_debit/27_11_2026(defects)_BR49_ConnectPay_PINless.md#r8>) · [BR50 r6](<wells_fargo_direct_debit/27_11_2026(defects)_BR50_Wells_Fargo_Direct_Debit.md#r6>) · [BR51 r8](<wells_fargo_direct_pinless_debit/27_11_2026(defects)_BR51_Wells_Fargo_Direct_PINless.md#r8>) · [BR52 r11](<paypoint_stored_value/27_11_2026(defects)_BR52_PayPoint_Stored_Value.md#r11>) · [BR53 r6](<paypoint_check/27_11_2026(defects)_BR53_PayPoint_Check.md#r6>) · [BR54 r7](<interlink_debit/27_11_2026(defects)_BR54_Interlink_Debit.md#r7>) · [BR55 r8](<interlink_pinless_debit/27_11_2026(defects)_BR55_Interlink_PINless.md#r8>) · [BR56 r11](<hrs_stored_value/27_11_2026(defects)_BR56_HRS_Stored_Value.md#r11>) · [BR57 r7](<walmart_mdex_ebt/27_11_2026(defects)_BR57_Walmart_MDEX_EBT.md#r7>) · [BR58 r7](<bank_of_america_deluxe_ebt/27_11_2026(defects)_BR58_Bank_of_America_Deluxe_EBT.md#r7>) · [BR59 r7](<transactive_ebt_texas_ebt/27_11_2026(defects)_BR59_Transactive_EBT_(Texas)_EBT.md#r7>) · [BR60 r11](<the_home_depot_gift_card_stored_value/27_11_2026(defects)_BR60_The_Home_Depot_Gift_Card_Stored_Value.md#r11>) · [BR61 r11](<first_data_standard_gift_card_stored_value/27_11_2026(defects)_BR61_First_Data_Standard_Gift_Card_Stored_Value.md#r11>) · [BR62 r8](<hsbc_paypoint_proprietary/27_11_2026(defects)_BR62_HSBC_PayPoint_Proprietary.md#r8>) · [BR63 r9](<wex_iso_fleet/27_11_2026(defects)_BR63_WEX_ISO_Fleet.md#r9>) · [BR64 r7](<shazam_debit/27_11_2026(defects)_BR64_Shazam_Debit.md#r7>) · [BR65 r8](<shazam_pinless_debit/27_11_2026(defects)_BR65_Shazam_PINless.md#r8>)

</td>
</tr>
</tbody>
</table>

## 7. Execution readiness

From the `status` field of `test_cases.jsonl` and the scenario mapping of each BR.

<table>
<thead>
<tr>
<th align="left" valign="top">Status</th>
<th align="left" valign="top">TCs</th>
<th align="left" valign="top">BRs with any</th>
<th align="left" valign="top">BRs where every TC has it</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

`pending_sme`

</td>
<td align="left" valign="top">

20,630

</td>
<td align="left" valign="top">

65

</td>
<td align="left" valign="top">

51: BR6, BR7, BR9, BR11, BR12, BR13, BR15, BR16, BR17, BR18, BR20, BR21, BR22, BR23, BR24, BR25, BR27, BR28, BR29, BR30, BR31, BR32, BR34, BR35, BR36, BR37, BR38, BR39, BR41, BR42, BR43, BR44, BR45, BR46, BR47, BR48, BR49, BR50, BR51, BR52, BR53, BR55, BR56, BR57, BR58, BR59, BR60, BR61, BR62, BR63, BR65

</td>
</tr>
<tr>
<td align="left" valign="top">

`needs_client_input`

</td>
<td align="left" valign="top">

4,056

</td>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

0

</td>
</tr>
<tr>
<td align="left" valign="top">

`requires_review`

</td>
<td align="left" valign="top">

671

</td>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

0

</td>
</tr>
<tr>
<td align="left" valign="top">

`blocked_verification`

</td>
<td align="left" valign="top">

166

</td>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

0

</td>
</tr>
<tr>
<td align="left" valign="top">

`ready`

</td>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

0

</td>
</tr>
<tr>
<td align="left" valign="top">

**Total**

</td>
<td align="left" valign="top">

25,541

</td>
<td align="left" valign="top">

65

</td>
<td align="left" valign="top">



</td>
</tr>
</tbody>
</table>

- **Ready to run:** 18 TCs in 12 BRs - BR1: TC-012450, TC-012452, TC-012453; BR2: TC-013339; BR3: TC-009719; BR4: TC-013882, TC-013883, TC-013898; BR5: TC-013941, TC-011600, TC-011601; BR8: TC-015257; BR10: TC-016074; BR19: TC-019967; BR26: TC-023451; BR40: TC-029057; BR54: TC-033793; BR64: TC-038594.
- **Scenario mapping not confirmed:** in 52 BRs every scenario is `unconfirmed`; in 51 of them every TC is `pending_sme` (BR33: 87 `pending_sme`, 147 `blocked_verification`). The generator lists 1,813 open SME questions in `requirements_scenarios\open_pair_questions.json` across all BRs.
- **Readiness row of each BR sheet:** [BR1 r22](<american_express_credit/27_11_2026(defects)_BR01_American_Express_Credit.md#r22>) · [BR2 r23](<visa_credit/27_11_2026(defects)_BR02_Visa_Credit.md#r23>) · [BR3 r27](<mastercard_credit/27_11_2026(defects)_BR03_MasterCard_Credit.md#r27>) · [BR4 r30](<mastercard_fleet/27_11_2026(defects)_BR04_MasterCard_Fleet.md#r30>) · [BR5 r24](<discover_network_credit/27_11_2026(defects)_BR05_Discover_Network_Credit.md#r24>) · [BR6 r22](<valero_fleet/27_11_2026(defects)_BR06_Valero_Fleet.md#r22>) · [BR7 r20](<valero_proprietary/27_11_2026(defects)_BR07_Valero_Proprietary.md#r20>) · [BR8 r17](<pulse_debit/27_11_2026(defects)_BR08_PULSE_Debit.md#r17>) · [BR9 r21](<pulse_pinless_debit/27_11_2026(defects)_BR09_PULSE_PINless.md#r21>) · [BR10 r20](<star_debit/27_11_2026(defects)_BR10_STAR_Debit.md#r20>) · [BR11 r20](<star_pinless_debit/27_11_2026(defects)_BR11_STAR_PINless.md#r20>) · [BR12 r14](<certegy_check/27_11_2026(defects)_BR12_Certegy_Check.md#r14>) · [BR13 r16](<eca_telecheck_service_check/27_11_2026(defects)_BR13_ECA_TeleCheck_Service_Check.md#r16>) · [BR14 r20](<moneris_canada_credit/27_11_2026(defects)_BR14_Moneris_(Canada)_Credit.md#r20>) · [BR15 r22](<buypass_fleet/27_11_2026(defects)_BR15_BUYPASS_Fleet.md#r22>) · [BR16 r21](<fleetcor2_fleet/27_11_2026(defects)_BR16_Fleetcor2_Fleet.md#r21>) · [BR17 r22](<incomm_stored_value/27_11_2026(defects)_BR17_InComm_Stored_Value.md#r22>) · [BR18 r23](<safeway_stored_value/27_11_2026(defects)_BR18_Safeway_Stored_Value.md#r23>) · [BR19 r20](<accel_debit/27_11_2026(defects)_BR19_Accel_Debit.md#r20>) · [BR20 r20](<accel_pinless_debit/27_11_2026(defects)_BR20_Accel_PINless.md#r20>) · [BR21 r21](<texaco_proprietary/27_11_2026(defects)_BR21_Texaco_Proprietary.md#r21>) · [BR22 r20](<fleetcor_fleet/27_11_2026(defects)_BR22_FleetCor_Fleet.md#r20>) · [BR23 r24](<netspend_stored_value/27_11_2026(defects)_BR23_NetSpend_Stored_Value.md#r24>) · [BR24 r24](<esi_loyalty_canada_stored_value/27_11_2026(defects)_BR24_ESI_Loyalty_(Canada)_Stored_Value.md#r24>) · [BR25 r24](<everywhere_gift_card_stored_value/27_11_2026(defects)_BR25_Everywhere_Gift_Card_Stored_Value.md#r24>) · [BR26 r17](<nyce_debit/27_11_2026(defects)_BR26_NYCE_Debit.md#r17>) · [BR27 r21](<nyce_pinless_debit/27_11_2026(defects)_BR27_NYCE_PINless.md#r21>) · [BR28 r22](<cardlock_bp_paypoint_fleet/27_11_2026(defects)_BR28_Cardlock_(BP_PayPoint)_Fleet.md#r22>) · [BR29 r22](<acormida_bp_paypoint_fleet/27_11_2026(defects)_BR29_Acormida_(BP_PayPoint)_Fleet.md#r22>) · [BR30 r21](<citi_proprietary/27_11_2026(defects)_BR30_Citi_Proprietary.md#r21>) · [BR31 r19](<comdata_fleet_fleet/27_11_2026(defects)_BR31_COMDATA_Fleet_Fleet.md#r19>) · [BR32 r21](<sun_oil_proprietary/27_11_2026(defects)_BR32_Sun_Oil_Proprietary.md#r21>) · [BR33 r21](<first_data_loyalty_solutions_loyalty/27_11_2026(defects)_BR33_First_Data_Loyalty_solutions_Loyalty.md#r21>) · [BR34 r21](<eca_telecheck_debit_proprietary/27_11_2026(defects)_BR34_ECA_TeleCheck_Debit_Proprietary.md#r21>) · [BR35 r21](<hsbc_direct_proprietary/27_11_2026(defects)_BR35_HSBC_Direct_Proprietary.md#r21>) · [BR36 r14](<a_toda_hora_banco_popular_debit/27_11_2026(defects)_BR36_A_Toda_Hora_Banco_Popular_Debit.md#r14>) · [BR37 r21](<a_toda_hora_banco_popular_pinless_debit/27_11_2026(defects)_BR37_A_Toda_Hora_Banco_Popular_PINless.md#r21>) · [BR38 r18](<a_toda_hora_banco_popular_ebt/27_11_2026(defects)_BR38_A_Toda_Hora_Banco_Popular_EBT.md#r18>) · [BR39 r21](<car_care_proprietary/27_11_2026(defects)_BR39_Car_Care_Proprietary.md#r21>) · [BR40 r19](<maestro_direct_debit/27_11_2026(defects)_BR40_Maestro_Direct_Debit.md#r19>) · [BR41 r23](<maestro_direct_pinless_debit/27_11_2026(defects)_BR41_Maestro_Direct_PINless.md#r23>) · [BR42 r14](<bank_of_america_paypoint_debit/27_11_2026(defects)_BR42_Bank_of_America_PayPoint_Debit.md#r14>) · [BR43 r21](<bank_of_america_paypoint_pinless_debit/27_11_2026(defects)_BR43_Bank_of_America_PayPoint_PINless.md#r21>) · [BR44 r14](<wells_fargo_paypoint_debit/27_11_2026(defects)_BR44_Wells_Fargo_PayPoint_Debit.md#r14>) · [BR45 r21](<wells_fargo_paypoint_pinless_debit/27_11_2026(defects)_BR45_Wells_Fargo_PayPoint_PINless.md#r21>) · [BR46 r14](<bank_of_america_direct_debit/27_11_2026(defects)_BR46_Bank_of_America_Direct_Debit.md#r14>) · [BR47 r21](<bank_of_america_direct_pinless_debit/27_11_2026(defects)_BR47_Bank_of_America_Direct_PINless.md#r21>) · [BR48 r14](<connectpay_debit/27_11_2026(defects)_BR48_ConnectPay_Debit.md#r14>) · [BR49 r21](<connectpay_pinless_debit/27_11_2026(defects)_BR49_ConnectPay_PINless.md#r21>) · [BR50 r14](<wells_fargo_direct_debit/27_11_2026(defects)_BR50_Wells_Fargo_Direct_Debit.md#r14>) · [BR51 r21](<wells_fargo_direct_pinless_debit/27_11_2026(defects)_BR51_Wells_Fargo_Direct_PINless.md#r21>) · [BR52 r24](<paypoint_stored_value/27_11_2026(defects)_BR52_PayPoint_Stored_Value.md#r24>) · [BR53 r15](<paypoint_check/27_11_2026(defects)_BR53_PayPoint_Check.md#r15>) · [BR54 r18](<interlink_debit/27_11_2026(defects)_BR54_Interlink_Debit.md#r18>) · [BR55 r21](<interlink_pinless_debit/27_11_2026(defects)_BR55_Interlink_PINless.md#r21>) · [BR56 r24](<hrs_stored_value/27_11_2026(defects)_BR56_HRS_Stored_Value.md#r24>) · [BR57 r18](<walmart_mdex_ebt/27_11_2026(defects)_BR57_Walmart_MDEX_EBT.md#r18>) · [BR58 r18](<bank_of_america_deluxe_ebt/27_11_2026(defects)_BR58_Bank_of_America_Deluxe_EBT.md#r18>) · [BR59 r18](<transactive_ebt_texas_ebt/27_11_2026(defects)_BR59_Transactive_EBT_(Texas)_EBT.md#r18>) · [BR60 r24](<the_home_depot_gift_card_stored_value/27_11_2026(defects)_BR60_The_Home_Depot_Gift_Card_Stored_Value.md#r24>) · [BR61 r24](<first_data_standard_gift_card_stored_value/27_11_2026(defects)_BR61_First_Data_Standard_Gift_Card_Stored_Value.md#r24>) · [BR62 r21](<hsbc_paypoint_proprietary/27_11_2026(defects)_BR62_HSBC_PayPoint_Proprietary.md#r21>) · [BR63 r22](<wex_iso_fleet/27_11_2026(defects)_BR63_WEX_ISO_Fleet.md#r22>) · [BR64 r17](<shazam_debit/27_11_2026(defects)_BR64_Shazam_Debit.md#r17>) · [BR65 r21](<shazam_pinless_debit/27_11_2026(defects)_BR65_Shazam_PINless.md#r21>)

**Review scope:** a confirmed example does not confirm every other TC of its row; each BR sheet says which TCs were reviewed one by one. This summary and the BR sheets are readable views of the finalized reports; they do not change their verdicts.

